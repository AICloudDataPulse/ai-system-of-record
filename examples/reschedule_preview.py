"""Preview a follow-up date change using a temporary fictional workbook."""

import argparse
from contextlib import closing
from datetime import date, datetime

from openpyxl import load_workbook

from examples.followup_response import fictional_workbook
from networking.followups import get_contact_rows_and_columns, get_workbook_path, parse_followup_date


def preview_reschedule(path, name, proposed_date):
    name = name.strip()
    if not name:
        raise ValueError("Provide a contact name.")
    new_date = parse_followup_date(proposed_date)
    match = None
    with closing(load_workbook(path, read_only=True, data_only=True)) as workbook:
        rows, columns = get_contact_rows_and_columns(workbook)
        with closing(rows):
            for row in rows:
                candidate = row[columns["Name"]]
                if not isinstance(candidate, str) or candidate.strip().casefold() != name.casefold():
                    continue
                if match is not None:
                    raise ValueError("Multiple contacts match that name.")
                match = row

    if match is None:
        raise ValueError("No contact matches that name.")
    current = match[columns["Follow-up Due"]]
    if isinstance(current, datetime):
        current = current.date()
    if current is not None and not isinstance(current, date):
        raise ValueError("The contact's current due date is invalid.")
    return {
        "contact": match[columns["Name"]],
        "current": current,
        "proposed": new_date,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="full fictional contact name")
    parser.add_argument("--date", required=True, help="proposed date in YYYY-MM-DD format")
    args = parser.parse_args()
    try:
        with fictional_workbook():
            preview = preview_reschedule(get_workbook_path(), args.name, args.date)
    except ValueError as error:
        parser.exit(1, f"{error}\n")

    print(f"Contact: {preview['contact']}")
    print(f"Current due date: {preview['current'] or 'Unscheduled'}")
    print(f"Proposed due date: {preview['proposed']}")


if __name__ == "__main__":
    main()
