import os
import unittest
from datetime import date
from unittest.mock import patch

from examples.followup_response import fictional_workbook
from networking.reschedule import apply_reschedule, preview_reschedule


class RescheduleTests(unittest.TestCase):
    def setUp(self):
        self.path = self.enterContext(fictional_workbook())
        self.original = self.path.read_bytes()
        self.backup = self.path.with_suffix(".backup.xlsx")

    def test_confirmed_update_uses_explicit_path_without_console_io(self):
        with (
            fictional_workbook() as configured,
            patch("builtins.input") as prompt,
            patch("builtins.print") as output,
        ):
            before = configured.read_bytes()
            preview = preview_reschedule(self.path, "Alex Example", "2026-12-01")
            saved = apply_reschedule(self.path, preview, confirmed=True)
            self.assertEqual(os.environ["NETWORKING_WORKBOOK"], str(configured))
            self.assertEqual(configured.read_bytes(), before)

        prompt.assert_not_called()
        output.assert_not_called()
        self.assertEqual(saved, date(2026, 12, 1))
        self.assertEqual(self.backup.read_bytes(), self.original)
        self.assertEqual(preview_reschedule(self.path, "Alex Example", "2026-12-01")["current"], saved)

    def test_requires_boolean_confirmation_before_workbook_access(self):
        preview = preview_reschedule(self.path, "Alex Example", "2026-12-01")
        with patch("networking.reschedule.load_workbook") as loader:
            for answer in (False, None, 1, "yes"):
                with self.subTest(answer=answer), self.assertRaisesRegex(ValueError, "confirmation"):
                    apply_reschedule(self.path, preview, confirmed=answer)
        loader.assert_not_called()
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.backup.exists())

    def test_unchanged_date_skips_writes_even_when_confirmed(self):
        preview = preview_reschedule(self.path, "Alex Example", "2026-11-14")
        saved = apply_reschedule(self.path, preview, confirmed=True)
        self.assertEqual(saved, preview["current"])
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.backup.exists())
        self.assertFalse(self.path.with_suffix(".pending.xlsx").exists())
