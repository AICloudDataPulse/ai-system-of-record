"""Recover a fictional sandbox backup into a new file without replacing the current workbook."""

import argparse
from io import BytesIO

from examples.create_sandbox import check_marker, check_personal_paths, sandbox_path
from networking.reschedule import backup_path


def restore_copy(number):
    path = sandbox_path()
    source = backup_path(path, number)
    restored = path.with_suffix(f".restored-{number}.xlsx")
    check_personal_paths(source, restored)
    if source.is_symlink() or not source.is_file():
        raise ValueError("Choose an existing sandbox backup file.")
    data = source.read_bytes()
    check_marker(BytesIO(data))

    destination = restored.open("xb")
    try:
        with destination:
            destination.write(data)
        if restored.read_bytes() != data:
            raise OSError("Recovery verification failed.")
    except OSError:
        restored.unlink()
        raise
    return restored


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--backup", type=int, required=True, help="positive backup number")
    args = parser.parse_args()
    try:
        restored = restore_copy(args.backup)
    except FileExistsError:
        parser.exit(1, "Recovery file already exists. No files were replaced.\n")
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    except OSError:
        parser.exit(1, "Could not recover the sandbox backup.\n")
    print(f"Verified recovery copy: {restored.name}")


if __name__ == "__main__":
    main()
