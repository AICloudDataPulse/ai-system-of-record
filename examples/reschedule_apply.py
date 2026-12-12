"""Apply a confirmed date change to a fictional workbook, temporary by default."""

import argparse
from contextlib import nullcontext

from examples.create_sandbox import validated_sandbox
from examples.followup_response import fictional_workbook
from examples.reschedule_preview import print_preview
from networking.reschedule import apply_reschedule, preview_reschedule


def run_example(name, date_text, *, sandbox=False):
    target = "persistent fictional sandbox" if sandbox else "temporary fictional workbook"
    with (nullcontext(validated_sandbox()) if sandbox else fictional_workbook()) as path:
        preview = preview_reschedule(path, name, date_text)
        print_preview(preview)
        if preview["current"] == preview["proposed"]:
            print(f"The follow-up is already due on {preview['current']}.")
            return

        try:
            answer = input(f"Type yes to apply this change to the {target}: ")
        except EOFError:
            answer = ""
        if answer != "yes":
            print("Cancelled.")
            return

        if sandbox and validated_sandbox() != path:
            raise ValueError("The sandbox path changed. Run the preview again.")
        saved_date = apply_reschedule(path, preview, confirmed=True)
        print(f"Verified saved due date: {saved_date}")
        if sandbox:
            print("The sandbox workbook and its backup are saved on disk.")
        else:
            print("The fictional workbook and its backup are temporary.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--name", required=True, help="full fictional contact name")
    parser.add_argument("--date", required=True, help="proposed date in YYYY-MM-DD format")
    parser.add_argument("--sandbox", action="store_true",
                        help="use the persistent fictional NETWORKING_SANDBOX_WORKBOOK")
    args = parser.parse_args()
    try:
        run_example(args.name, args.date, sandbox=args.sandbox)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    except OSError:
        if args.sandbox:
            parser.exit(1, "Could not complete the sandbox workbook operation.\n")
        parser.exit(1, "Could not complete the temporary workbook operation.\n")


if __name__ == "__main__":
    main()
