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
            workbook.save(self.path)
        finally:
            workbook.close()
        self.original = self.path.read_bytes()

    def tearDown(self):
        self.assertEqual(self.path.read_bytes(), self.original)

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
