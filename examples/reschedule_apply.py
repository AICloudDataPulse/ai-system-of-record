"""Apply a confirmed date change to a temporary fictional workbook."""

import argparse
from contextlib import closing
from shutil import copyfileobj
from zipfile import BadZipFile

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

from examples.followup_response import fictional_workbook
from examples.reschedule_preview import locate_reschedule, preview_reschedule, print_preview


def create_backup(path):
    backup = path.with_suffix(".backup.xlsx")
    with path.open("rb") as source:
        try:
            destination = backup.open("xb")
        except FileExistsError as error:
            raise ValueError("A backup already exists. Reschedule cancelled.") from error
        try:
            with destination:
                copyfileobj(source, destination)
        except OSError:
            backup.unlink()
            raise
    return backup


def run_example(name, date_text):
    with fictional_workbook() as path:
        preview = preview_reschedule(path, name, date_text)
        print_preview(preview)
        if preview["current"] == preview["proposed"]:
            print(f"The follow-up is already due on {preview['current']}.")
            return

        try:
            answer = input("Type yes to apply this change to the temporary fictional workbook: ")
        except EOFError:
            answer = ""
        if answer != "yes":
            print("Cancelled.")
            return

        refreshed, row, column = locate_reschedule(path, name, date_text)
        if refreshed["current"] != preview["current"]:
            raise ValueError("The due date changed. Run the preview again.")

        backup = create_backup(path)
        staged = path.with_suffix(".pending.xlsx")
        with closing(load_workbook(path)) as workbook:
            workbook["Contacts"].cell(row, column).value = preview["proposed"]
            try:
                destination = staged.open("xb")
            except FileExistsError as error:
                raise ValueError("A staged workbook already exists. Reschedule cancelled.") from error
            with destination:
                workbook.save(destination)

        try:
            saved, _, _ = locate_reschedule(staged, name, date_text)
        except (BadZipFile, InvalidFileException) as error:
            raise ValueError(
                "The staged workbook could not be verified. Reschedule cancelled."
            ) from error
        if saved["current"] != preview["proposed"]:
            raise ValueError("The saved due date failed verification.")
        # This detects intervening edits but cannot lock out a writer during replacement.
        if backup.read_bytes() != path.read_bytes():
            raise ValueError("The workbook changed. Run the preview again.")
        staged.replace(path)
        print(f"Verified saved due date: {saved['current']}")
        print("The fictional workbook and its backup are temporary.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="full fictional contact name")
    parser.add_argument("--date", required=True, help="proposed date in YYYY-MM-DD format")
    args = parser.parse_args()
    try:
        run_example(args.name, args.date)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    except OSError:
        parser.exit(1, "Could not complete the temporary workbook operation.\n")


if __name__ == "__main__":
    main()
