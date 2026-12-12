"""Preview and apply follow-up changes to caller-selected workbooks."""

from contextlib import closing
from datetime import date, datetime
from shutil import copyfileobj
from zipfile import BadZipFile

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

from networking.followups import get_contact_rows_and_columns, parse_followup_date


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


def backup_path(path, number):
    """Keep the original filename for the first recovery point."""
    if type(number) is not int or number < 1:
        raise ValueError("Choose a positive backup number.")
    return path.with_suffix(".backup.xlsx" if number == 1 else f".backup-{number}.xlsx")


def _create_backup(path, number):
    backup = backup_path(path, number)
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


def apply_reschedule(path, preview, *, confirmed, backup_number=1):
    """Apply a confirmed preview and return the verified date.

    The caller owns workbook selection and user confirmation. Pass only an
    authorized fictional workbook path and the preview shown to the user.
    """
    if confirmed is not True:
        raise ValueError("Explicit confirmation is required.")

    name = preview["contact"]
    date_text = preview["proposed"].isoformat()
    refreshed, row, column = locate_reschedule(path, name, date_text)
    if refreshed["current"] != preview["current"]:
        raise ValueError("The due date changed. Run the preview again.")

    if refreshed["current"] == refreshed["proposed"]:
        return refreshed["current"]

    backup = _create_backup(path, backup_number)
    staged = path.with_suffix(".pending.xlsx")
    with closing(load_workbook(path)) as workbook:
        workbook["Contacts"].cell(row, column).value = refreshed["proposed"]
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
    if saved["current"] != refreshed["proposed"]:
        raise ValueError("The saved due date failed verification.")
    # This detects intervening edits but cannot lock out a writer during replacement.
    if backup.read_bytes() != path.read_bytes():
        raise ValueError("The workbook changed. Run the preview again.")
    staged.replace(path)
    return saved["current"]
