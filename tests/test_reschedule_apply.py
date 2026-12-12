import io
import unittest
from contextlib import closing, nullcontext, redirect_stderr, redirect_stdout
from datetime import datetime
from unittest.mock import patch

from openpyxl import load_workbook

from examples import reschedule_apply
from networking import reschedule
from examples.followup_response import fictional_workbook


class RescheduleApplyTests(unittest.TestCase):
    def setUp(self):
        self.path = self.enterContext(fictional_workbook())
        self.original = self.path.read_bytes()
        self.backup = self.path.with_suffix(".backup.xlsx")
        self.enterContext(patch.object(reschedule_apply, "fictional_workbook",
                                       return_value=nullcontext(self.path)))
        self.output = self.enterContext(redirect_stdout(io.StringIO()))

    def test_confirm_changes_only_selected_cell_and_preserves_backup(self):
        def confirm(prompt):
            self.assertIn("Current due date: 2026-11-13", self.output.getvalue())
            self.assertIn("Proposed due date: 2026-12-01", self.output.getvalue())
            self.assertFalse(self.backup.exists())
            return "yes"

        with patch("builtins.input", side_effect=confirm):
            reschedule_apply.run_example(" sam SAMPLE ", "2026-12-01")

        self.assertEqual(self.backup.read_bytes(), self.original)
        with closing(load_workbook(self.backup)) as original, closing(load_workbook(self.path)) as saved:
            expected = original["Contacts"]
            expected["D3"] = datetime(2026, 12, 1)
            self.assertEqual(list(saved["Contacts"].values), list(expected.values))

    def test_decline_or_eof_preserves_original(self):
        for answer in ("no", "y", "", EOFError()):
            with self.subTest(answer=answer), patch("builtins.input", side_effect=[answer]):
                reschedule_apply.run_example("Alex Example", "2026-12-01")
                self.assertEqual(self.path.read_bytes(), self.original)
                self.assertFalse(self.backup.exists())

    def test_invalid_request_stops_before_confirmation(self):
        with patch("builtins.input") as confirm, self.assertRaisesRegex(ValueError, "No contact"):
            reschedule_apply.run_example("Unknown", "2026-12-01")
        confirm.assert_not_called()
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.backup.exists())

    def test_backup_failure_stops_before_edit(self):
        with patch("builtins.input", return_value="yes"), \
             patch.object(reschedule, "copyfileobj", side_effect=OSError), \
             patch.object(reschedule, "load_workbook", wraps=load_workbook) as loader, self.assertRaises(OSError):
            reschedule_apply.run_example("Alex Example", "2026-12-01")
        self.assertTrue(loader.called)
        for call in loader.call_args_list:
            self.assertTrue(call.kwargs.get("read_only"))
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.backup.exists())

    def test_save_failure_preserves_original_and_backup(self):
        with patch("builtins.input", return_value="yes"), \
             patch("openpyxl.workbook.workbook.Workbook.save", side_effect=OSError), \
             self.assertRaises(OSError):
            reschedule_apply.run_example("Alex Example", "2026-12-01")
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertEqual(self.backup.read_bytes(), self.original)

    def test_staged_date_mismatch_stops_before_replacement(self):
        # Stage the original fixture so the real verifier reads the old date.
        with (
            patch("builtins.input", return_value="yes"),
            patch("openpyxl.workbook.workbook.Workbook.save",
                  side_effect=lambda stream: stream.write(self.original)),
            patch("pathlib.Path.replace", autospec=True) as replace,
            self.assertRaises(ValueError) as failure,
        ):
            reschedule_apply.run_example("Alex Example", "2026-12-01")

        self.assertEqual(str(failure.exception), "The saved due date failed verification.")
        replace.assert_not_called()
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertEqual(self.backup.read_bytes(), self.original)
        self.assertNotIn("Verified saved due date:", self.output.getvalue())

    def test_corrupt_staged_workbook_stops_before_replacement(self):
        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01"]
        with (
            patch("sys.argv", args),
            patch("builtins.input", return_value="yes"),
            patch("openpyxl.workbook.workbook.Workbook.save",
                  side_effect=lambda stream: stream.write(b"invalid workbook")),
            patch("pathlib.Path.replace", autospec=True) as replace,
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as failure,
        ):
            reschedule_apply.main()

        self.assertEqual(failure.exception.code, 1)
        self.assertEqual(errors.getvalue(),
                         "The staged workbook could not be verified. Reschedule cancelled.\n")
        replace.assert_not_called()
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertEqual(self.backup.read_bytes(), self.original)
        self.assertNotIn("Verified saved due date:", self.output.getvalue())

    def test_replacement_failure_reports_error_and_preserves_original_and_backup(self):
        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01"]
        with (
            patch("sys.argv", args),
            patch("builtins.input", return_value="yes"),
            patch("pathlib.Path.replace", autospec=True, side_effect=PermissionError) as replace,
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as failure,
        ):
            reschedule_apply.main()

        replace.assert_called_once_with(self.path.with_suffix(".pending.xlsx"), self.path)
        self.assertEqual(failure.exception.code, 1)
        self.assertEqual(errors.getvalue(), "Could not complete the temporary workbook operation.\n")
        self.assertNotIn("Verified saved due date:", self.output.getvalue())
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertEqual(self.backup.read_bytes(), self.original)

    def test_due_date_changed_during_confirmation_preserves_intervening_edit(self):
        def edit_then_confirm(prompt):
            with closing(load_workbook(self.path)) as workbook:
                workbook["Contacts"]["D2"] = datetime(2026, 11, 20)
                workbook.save(self.path)
            return "yes"

        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01"]
        with (
            patch("sys.argv", args),
            patch("builtins.input", side_effect=edit_then_confirm),
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as failure,
        ):
            reschedule_apply.main()

        self.assertEqual(failure.exception.code, 1)
        self.assertEqual(errors.getvalue(), "The due date changed. Run the preview again.\n")
        self.assertFalse(self.backup.exists())
        self.assertFalse(self.path.with_suffix(".pending.xlsx").exists())
        with closing(load_workbook(self.path)) as workbook:
            self.assertEqual(workbook["Contacts"]["D2"].value, datetime(2026, 11, 20))

    def test_reschedule_follows_contact_when_rows_swap_during_confirmation(self):
        def swap_rows_then_confirm(prompt):
            with closing(load_workbook(self.path)) as workbook:
                sheet = workbook["Contacts"]
                for alex_cell, sam_cell in zip(sheet[2], sheet[3]):
                    alex_cell.value, sam_cell.value = sam_cell.value, alex_cell.value
                workbook.save(self.path)
            return "yes"

        with patch("builtins.input", side_effect=swap_rows_then_confirm):
            reschedule_apply.run_example("Alex Example", "2026-12-01")

        with closing(load_workbook(self.path)) as workbook:
            rows = workbook["Contacts"].iter_rows(min_row=2, values_only=True)
            dates_by_name = {name: due for name, company, action, due in rows}
        self.assertEqual(dates_by_name["Alex Example"], datetime(2026, 12, 1))
        self.assertEqual(dates_by_name["Sam Sample"], datetime(2026, 11, 13))

    def test_same_date_shows_preview_without_prompting_or_writing(self):
        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-11-14"]
        with patch("sys.argv", args), patch("builtins.input") as confirm:
            reschedule_apply.main()

        confirm.assert_not_called()
        self.assertEqual(self.output.getvalue().splitlines(), [
            "Contact: Alex Example",
            "Current due date: 2026-11-14",
            "Proposed due date: 2026-11-14",
            "The follow-up is already due on 2026-11-14.",
        ])
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.backup.exists())
        self.assertFalse(self.path.with_suffix(".pending.xlsx").exists())

    def test_existing_backup_stops_reschedule_before_staging(self):
        previous_backup = b"previous recovery point"
        self.backup.write_bytes(previous_backup)
        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01"]
        with (
            patch("sys.argv", args),
            patch("builtins.input", return_value="yes"),
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as failure,
        ):
            reschedule_apply.main()

        self.assertEqual(failure.exception.code, 1)
        self.assertEqual(errors.getvalue(), "A backup already exists. Reschedule cancelled.\n")
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertEqual(self.backup.read_bytes(), previous_backup)
        self.assertFalse(self.path.with_suffix(".pending.xlsx").exists())

    def test_existing_staged_workbook_stops_reschedule_without_overwriting(self):
        staged = self.path.with_suffix(".pending.xlsx")
        previous = b"earlier pending update"
        staged.write_bytes(previous)
        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01"]
        with (
            patch("sys.argv", args),
            patch("builtins.input", return_value="yes"),
            patch("pathlib.Path.replace", autospec=True) as replace,
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as failure,
        ):
            reschedule_apply.main()

        self.assertEqual(failure.exception.code, 1)
        self.assertEqual(errors.getvalue(), "A staged workbook already exists. Reschedule cancelled.\n")
        replace.assert_not_called()
        self.assertEqual(staged.read_bytes(), previous)
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertEqual(self.backup.read_bytes(), self.original)
        self.assertNotIn("Verified saved due date:", self.output.getvalue())

    def test_edit_during_staged_verification_stops_replacement(self):
        locate = reschedule.locate_reschedule
        edited_bytes = None

        def locate_then_edit(path, name, date_text):
            nonlocal edited_bytes
            result = locate(path, name, date_text)
            if path == self.path.with_suffix(".pending.xlsx"):
                # Another user changes Sam's next action while Alex is being rescheduled.
                with closing(load_workbook(self.path)) as workbook:
                    workbook["Contacts"]["C3"] = "Send meeting notes"
                    workbook.save(self.path)
                edited_bytes = self.path.read_bytes()
            return result

        args = ["reschedule_apply", "--name", "Alex Example", "--date", "2026-12-01"]
        with (
            patch("sys.argv", args),
            patch("builtins.input", return_value="yes"),
            patch.object(reschedule, "locate_reschedule", side_effect=locate_then_edit),
            patch("pathlib.Path.replace", autospec=True) as replace,
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as failure,
        ):
            reschedule_apply.main()

        self.assertEqual(failure.exception.code, 1)
        self.assertEqual(errors.getvalue(), "The workbook changed. Run the preview again.\n")
        replace.assert_not_called()
        self.assertEqual(self.path.read_bytes(), edited_bytes)
        self.assertEqual(self.backup.read_bytes(), self.original)
        self.assertNotIn("Verified saved due date:", self.output.getvalue())
