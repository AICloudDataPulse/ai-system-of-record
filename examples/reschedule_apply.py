"""Apply a confirmed date change to a temporary fictional workbook."""

import argparse

from examples.followup_response import fictional_workbook
from examples.reschedule_preview import print_preview
from networking.reschedule import apply_reschedule, preview_reschedule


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

        saved_date = apply_reschedule(path, preview, confirmed=True)
        print(f"Verified saved due date: {saved_date}")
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
