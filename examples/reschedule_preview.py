"""Preview a follow-up date change locally, using fictional contacts by default."""

import argparse
from contextlib import closing, nullcontext
from datetime import date, datetime
from zipfile import BadZipFile

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

from examples.followup_response import fictional_workbook
from networking.followups import get_contact_rows_and_columns, get_workbook_path, parse_followup_date


def locate_reschedule(path, name, proposed_date):
    """Return the validated preview and its one-based worksheet coordinates."""
    name = name.strip()
    if not name:
        raise ValueError("Provide a contact name.")
    new_date = parse_followup_date(proposed_date)
    match = None
    with closing(load_workbook(path, read_only=True, data_only=True)) as workbook:
        rows, columns = get_contact_rows_and_columns(workbook)
        with closing(rows):
            for row_number, row in enumerate(rows, start=2):
                candidate = row[columns["Name"]]
                if not isinstance(candidate, str) or candidate.strip().casefold() != name.casefold():
                    continue
                if match is not None:
                    raise ValueError("Multiple contacts match that name.")
                match = row
                matched_row = row_number

    if match is None:
        raise ValueError("No contact matches that name.")
    current = match[columns["Follow-up Due"]]
    if isinstance(current, datetime):
        current = current.date()
    if current is not None and not isinstance(current, date):
        raise ValueError("The contact's current due date is invalid.")
    preview = {
        "contact": match[columns["Name"]],
        "current": current,
        "proposed": new_date,
    }
    return preview, matched_row, columns["Follow-up Due"] + 1


def preview_reschedule(path, name, proposed_date):
    preview, _, _ = locate_reschedule(path, name, proposed_date)
    return preview


def print_preview(preview):
    print(f"Contact: {preview['contact']}")
    print(f"Current due date: {preview['current'] or 'Unscheduled'}")
    print(f"Proposed due date: {preview['proposed']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="full contact name")
    parser.add_argument("--date", required=True, help="proposed date in YYYY-MM-DD format")
    parser.add_argument("--configured-workbook", action="store_true",
                        help="read the local workbook selected by NETWORKING_WORKBOOK")
    args = parser.parse_args()
    try:
        with nullcontext() if args.configured_workbook else fictional_workbook():
            preview = preview_reschedule(get_workbook_path(), args.name, args.date)
    except FileNotFoundError:
        parser.exit(1, "Workbook file not found. Check the workbook path.\n")
    except PermissionError:
        parser.exit(1, "Permission denied while reading the workbook.\n")
    except OSError:
        parser.exit(1, "Cannot access the workbook. Check its path and permissions.\n")
    except (BadZipFile, InvalidFileException):
        parser.exit(1, "Cannot read the workbook. Use a valid Excel .xlsx file.\n")
    except ValueError as error:
        parser.exit(1, f"{error}\n")

    print_preview(preview)


if __name__ == "__main__":
    main()
