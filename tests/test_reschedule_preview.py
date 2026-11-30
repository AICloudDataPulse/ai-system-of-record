import os
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from openpyxl import Workbook

from examples.reschedule_preview import preview_reschedule


class ReschedulePreviewTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "contacts.xlsx"
        workbook = Workbook()
        try:
            sheet = workbook.active
            sheet.title = "Contacts"
            sheet.append(["Company", "Follow-up Due", "Name", "Next Action"])
            sheet.append(["Example Co", date(2026, 11, 14), "Alex Example", None])
            sheet.append(["Example Co", None, "Sam Sample", None])
            sheet.append(["Other Co", date(2026, 11, 13), " sam sample ", None])
            sheet.append(["Other Co", None, "Taylor Test", None])
            sheet.append(["Other Co", date(2026, 11, 30), "Robin Example", None])
            sheet.append(["Example Co", "TBD", "Casey Example", None])
            workbook.save(self.path)
        finally:
            workbook.close()
        self.original = self.path.read_bytes()

    def tearDown(self):
        self.assertEqual(self.path.read_bytes(), self.original)

    def run_cli(self, name, *flags, workbook=None):
        env = os.environ.copy()
        env["NETWORKING_WORKBOOK"] = str(self.path if workbook is None else workbook)
        return subprocess.run(
            [sys.executable, "-m", "examples.reschedule_preview",
             "--name", name, "--date", "2026-12-01", *flags],
            env=env, capture_output=True, text=True,
        )

    def test_cli_reads_configured_contact(self):
        result = self.run_cli("Robin Example", "--configured-workbook")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "Contact: Robin Example", "Current due date: 2026-11-30", "Proposed due date: 2026-12-01",
        ])

    def test_cli_rejects_invalid_stored_due_date(self):
        result = self.run_cli("Casey Example", "--configured-workbook")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "The contact's current due date is invalid.\n")

    def test_cli_defaults_to_fictional_workbook(self):
        result = self.run_cli("Alex Example", workbook=self.path.with_name("missing.xlsx"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Current due date: 2026-11-14", result.stdout)

    def test_cli_reports_configured_workbook_errors(self):
        directory = self.path.with_name("directory.xlsx")
        directory.mkdir()
        for workbook, message in (
            ("", "NETWORKING_WORKBOOK is not set"),
            (self.path.with_name("missing.xlsx"), "Workbook file not found"),
            (directory, "Cannot access the workbook"),
            (self.path, "Multiple contacts match"),
        ):
            with self.subTest(message=message):
                result = self.run_cli("Sam Sample", "--configured-workbook", workbook=workbook)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertIn(message, result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_unique_contact(self):
        self.assertEqual(preview_reschedule(self.path, " alex EXAMPLE ", "2026-12-01"), {
            "contact": "Alex Example", "current": date(2026, 11, 14), "proposed": date(2026, 12, 1),
        })

    def test_unscheduled_contact(self):
        self.assertIsNone(preview_reschedule(self.path, "Taylor Test", "2026-12-01")["current"])

    def test_unmatched_or_ambiguous_contact(self):
        for name, message in (("Alex", "No contact"), ("Sam Sample", "Multiple contacts"), (" ", "Provide a contact")):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, message):
                preview_reschedule(self.path, name, "2026-12-01")

    def test_invalid_proposed_date(self):
        with self.assertRaises(ValueError):
            preview_reschedule(self.path, "Alex Example", "2026-02-30")
