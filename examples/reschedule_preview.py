"""Preview a follow-up date change locally, using fictional contacts by default."""

import argparse
from contextlib import nullcontext
from zipfile import BadZipFile

from openpyxl.utils.exceptions import InvalidFileException

from examples.followup_response import fictional_workbook
from networking.followups import get_workbook_path
from networking.reschedule import preview_reschedule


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
