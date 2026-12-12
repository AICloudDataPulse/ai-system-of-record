import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from examples.create_sandbox import sandbox_path, validated_sandbox
from examples.followup_response import fictional_workbook
from examples.reschedule_apply import run_example


class SandboxTests(unittest.TestCase):
    def setUp(self):
        self.personal = self.enterContext(fictional_workbook())
        self.original = self.personal.read_bytes()
        self.path = Path(self.enterContext(TemporaryDirectory())) / "sandbox.xlsx"
        self.backup = self.path.with_suffix(".backup.xlsx")
        self.enterContext(patch.dict(os.environ, {"NETWORKING_SANDBOX_WORKBOOK": str(self.path)}))

    def tearDown(self):
        self.assertEqual(self.personal.read_bytes(), self.original)

    def command(self, module, *args, answer="", status=0):
        result = subprocess.run(
            [sys.executable, "-m", f"examples.{module}", *args],
            input=answer, capture_output=True, text=True, timeout=20,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def apply(self, answer, *, date="2026-12-01", status=0):
        return self.command("reschedule_apply", "--sandbox", "--name", "Alex Example",
                            "--date", date, answer=answer, status=status)

    def test_confirmed_change_persists_across_processes_and_preserves_backup(self):
        self.command("create_sandbox")
        original = self.path.read_bytes()
        result = self.apply("yes\n")
        self.assertIn("Verified saved due date: 2026-12-01", result.stdout)
        self.assertEqual(self.backup.read_bytes(), original)
        saved = self.path.read_bytes()
        self.assertIn("already due on 2026-12-01", self.apply("").stdout)
        second = self.path.with_suffix(".backup-2.xlsx")
        self.assertFalse(second.exists())
        self.apply("no\n", date="2026-12-02")
        self.assertFalse(second.exists())
        result = self.apply("yes\n", date="2026-12-02")
        self.assertIn("Backup number: 2", result.stdout)
        self.assertEqual(second.read_bytes(), saved)
        self.assertEqual(self.backup.read_bytes(), original)
        latest = self.path.read_bytes()
        self.assertNotEqual(latest, saved)
        for number, expected in ((1, original), (2, saved)):
            self.command("restore_sandbox", "--backup", str(number))
            restored = self.path.with_suffix(f".restored-{number}.xlsx")
            self.assertEqual(restored.read_bytes(), expected)
        self.assertEqual(self.path.read_bytes(), latest)
        self.assertEqual(self.backup.read_bytes(), original)
        self.assertEqual(second.read_bytes(), saved)

    def test_creation_conflict_cancellation_and_default_mode_preserve_sandbox(self):
        self.command("create_sandbox")
        original = self.path.read_bytes()
        self.command("create_sandbox", status=1)
        self.assertIn("Cancelled.", self.apply("no\n").stdout)
        self.command("reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01",
                     answer="yes\n")
        self.assertEqual(self.path.read_bytes(), original)
        self.assertFalse(self.backup.exists())

    def test_invalid_configuration_and_missing_file_fail_closed(self):
        for value in ("", "  ", "relative.xlsx", str(self.path.with_suffix(".xlsm"))):
            with self.subTest(value=value), patch.dict(os.environ, {"NETWORKING_SANDBOX_WORKBOOK": value}):
                with self.assertRaises(ValueError):
                    sandbox_path()
        with self.assertRaises(ValueError):
            validated_sandbox()
        self.assertFalse(self.path.exists())

    def test_unmarked_workbook_rejected_before_prompt(self):
        self.path.write_bytes(self.original)
        result = self.apply("yes\n", status=1)
        self.assertEqual(result.stdout, "")
        self.assertIn("not a fictional sandbox", result.stderr)
        self.assertFalse(self.backup.exists())
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_personal_path_aliases_and_side_files_rejected(self):
        self.path.symlink_to(self.personal)
        with self.assertRaises(ValueError):
            sandbox_path()
        self.path.unlink()
        self.path.hardlink_to(self.personal)
        for target in (self.personal, self.path):
            with patch.dict(os.environ, {"NETWORKING_SANDBOX_WORKBOOK": str(target)}):
                with self.assertRaisesRegex(ValueError, "separate"):
                    sandbox_path()
        self.path.unlink()
        for target in (self.backup, self.path.with_suffix(".pending.xlsx")):
            with patch.dict(os.environ, {"NETWORKING_WORKBOOK": str(target)}):
                with self.assertRaisesRegex(ValueError, "separate"):
                    sandbox_path()

    def test_recheck_after_confirmation_rejects_swapped_workbook(self):
        self.command("create_sandbox")

        def swap(prompt):
            self.path.write_bytes(self.original)
            return "yes"

        with patch("builtins.input", side_effect=swap), patch("builtins.print"):
            with self.assertRaisesRegex(ValueError, "not a fictional sandbox"):
                run_example("Alex Example", "2026-12-01", sandbox=True)
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.backup.exists())

    def test_recovery_with_missing_current_workbook_never_overwrites_existing_copy(self):
        self.command("create_sandbox")
        original = self.path.read_bytes()
        self.path.rename(self.backup)
        self.command("restore_sandbox", "--backup", "1")
        recovered = self.path.with_suffix(".restored-1.xlsx")
        self.assertEqual(recovered.read_bytes(), original)
        recovered.write_bytes(b"keep this file")
        self.command("restore_sandbox", "--backup", "1", status=1)
        self.assertEqual(recovered.read_bytes(), b"keep this file")
        self.assertFalse(self.path.exists())
        self.assertEqual(self.backup.read_bytes(), original)

    def test_invalid_missing_corrupt_and_unmarked_backups_are_rejected(self):
        for number in ("0", "-1", "1"):
            self.command("restore_sandbox", "--backup", number, status=1)
        for data in (b"damaged", self.original):
            self.backup.write_bytes(data)
            self.command("restore_sandbox", "--backup", "1", status=1)
            self.assertEqual(self.backup.read_bytes(), data)
        self.assertEqual(list(self.path.parent.iterdir()), [self.backup])

    def test_personal_paths_are_protected_for_numbered_backups_and_recovery(self):
        self.command("create_sandbox")
        self.apply("yes\n")
        saved = self.path.read_bytes()
        second = self.path.with_suffix(".backup-2.xlsx")
        with patch.dict(os.environ, {"NETWORKING_WORKBOOK": str(second)}):
            self.apply("yes\n", date="2026-12-02", status=1)
        self.assertFalse(second.exists())
        recovered = self.path.with_suffix(".restored-1.xlsx")
        with patch.dict(os.environ, {"NETWORKING_WORKBOOK": str(recovered)}):
            self.command("restore_sandbox", "--backup", "1", status=1)
        self.assertFalse(recovered.exists())
        self.assertEqual(self.path.read_bytes(), saved)

    def test_backup_numbers_skip_gaps_and_never_overwrite_an_existing_file(self):
        self.command("create_sandbox")
        original = self.path.read_bytes()
        existing = self.path.with_suffix(".backup-3.xlsx")
        existing.write_bytes(b"earlier backup")
        result = self.apply("yes\n")
        self.assertIn("Backup number: 4", result.stdout)
        self.assertEqual(existing.read_bytes(), b"earlier backup")
        self.assertEqual(self.path.with_suffix(".backup-4.xlsx").read_bytes(), original)
        with patch.dict(os.environ, {"NETWORKING_SANDBOX_WORKBOOK": str(existing)}):
            with self.assertRaises(ValueError):
                sandbox_path()
