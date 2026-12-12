"""Apply a confirmed date change to a fictional workbook, temporary by default."""

import argparse
import re
from contextlib import nullcontext

from examples.create_sandbox import check_personal_paths, validated_sandbox
from examples.followup_response import fictional_workbook
from examples.reschedule_preview import print_preview
from networking.reschedule import apply_reschedule, backup_path, preview_reschedule


def next_backup_number(path):
    pattern = re.compile(re.escape(path.stem) + r"\.backup(?:-([0-9]+))?\.xlsx", re.IGNORECASE)
    highest = 0
    for entry in path.parent.iterdir():
        match = pattern.fullmatch(entry.name)
        if match:
            highest = max(highest, int(match[1] or 1))
    return highest + 1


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
        number = next_backup_number(path) if sandbox else 1
        if sandbox:
            check_personal_paths(backup_path(path, number))
        saved_date = apply_reschedule(path, preview, confirmed=True, backup_number=number)
        print(f"Verified saved due date: {saved_date}")
        if sandbox:
            print(f"Backup number: {number}")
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
