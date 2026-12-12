"""Create a persistent fictional workbook at NETWORKING_SANDBOX_WORKBOOK."""

import argparse
import os
from contextlib import closing
from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile

from openpyxl import load_workbook

from examples.followup_response import fictional_workbook

MARKER = "ai-system-of-record:fictional-sandbox:v1"


def sandbox_path():
    value = os.environ.get("NETWORKING_SANDBOX_WORKBOOK", "")
    path = Path(value)
    if not path.is_absolute() or path.suffix != ".xlsx":
        raise ValueError("Set NETWORKING_SANDBOX_WORKBOOK to an absolute .xlsx path.")
    if path.is_symlink():
        raise ValueError("The sandbox workbook cannot be a symbolic link.")

    personal = os.environ.get("NETWORKING_WORKBOOK")
    if personal and personal.strip():
        protected = Path(personal).resolve()
        for target in (path, path.with_suffix(".backup.xlsx"), path.with_suffix(".pending.xlsx")):
            if target.resolve() == protected or (
                target.exists() and protected.exists() and target.samefile(protected)
            ):
                raise ValueError("The sandbox must be separate from the personal workbook.")
    return path.resolve()


def validated_sandbox():
    path = sandbox_path()
    if not path.is_file():
        raise ValueError("Create the sandbox first with python -m examples.create_sandbox.")
    try:
        with closing(load_workbook(path, read_only=True)) as workbook:
            if workbook.properties.identifier != MARKER:
                raise ValueError("This workbook is not a fictional sandbox.")
    except (BadZipFile, KeyError) as error:
        raise ValueError("Cannot read the fictional sandbox.") from error
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        path = sandbox_path()
        with fictional_workbook() as source, closing(load_workbook(source)) as workbook:
            workbook.properties.identifier = MARKER
            data = BytesIO()
            workbook.save(data)
        with path.open("xb") as destination:
            destination.write(data.getvalue())
    except FileExistsError:
        parser.exit(1, "Sandbox path already exists. No files were replaced.\n")
    except OSError:
        parser.exit(1, "Cannot create the sandbox. Check the directory and permissions.\n")
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    print("Created a persistent fictional sandbox with Alex Example and Sam Sample.")


if __name__ == "__main__":
    main()
