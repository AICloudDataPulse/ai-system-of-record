import io
import json
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from examples.followup_response import fictional_workbook
from examples.live_followups import request_call, run
from openpyxl import load_workbook


def completed_response(output):
    body = io.BytesIO(json.dumps({"status": "completed", "output": output}).encode())
    body.status = 200
    return body


class LiveExampleTests(unittest.TestCase):
    @patch("examples.live_followups.HTTPSConnection")
    def test_configured_workbook_matches_cli(self, connect):
        with fictional_workbook():
            path = Path(os.environ["NETWORKING_WORKBOOK"])
            original = path.read_bytes()
            for phrase, flags, mode in (("on", [], "exact"), ("through", ["--due-through"], "due_through")):
                with self.subTest(mode=mode):
                    cli = subprocess.check_output([
                        sys.executable, "-m", "networking.followups", "--date", "2026-11-14",
                        "--json", *flags,
                    ], text=True)
                    prompt = f"Who is due {phrase} November 14, 2026?"
                    connection = connect.return_value
                    connection.reset_mock()
                    connection.getresponse.return_value = completed_response([{
                        "type": "function_call", "name": "get_followups",
                        "arguments": json.dumps({"date": "2026-11-14", "include_earlier": bool(flags)}),
                    }])
                    stdout = io.StringIO()
                    with patch("networking.followups.load_workbook", wraps=load_workbook) as reader, redirect_stdout(stdout):
                        run("test-model", "test-key", prompt, configured_workbook=True)
                    reader.assert_called_once_with(path, read_only=True, data_only=True)
                    result = json.loads(stdout.getvalue())["result"]
                    self.assertEqual((result["query_date"], result["mode"]), ("2026-11-14", mode))
                    self.assertEqual({key: result[key] for key in ("contacts", "total")}, json.loads(cli))
                    connection.request.assert_called_once()
                    body = json.loads(connection.request.call_args.kwargs["body"])
                    self.assertEqual(body["input"], prompt)
                    for local_value in (str(path), "Alex Example", "Sam Sample"):
                        self.assertNotIn(local_value, json.dumps(body))
            self.assertEqual(path.read_bytes(), original)

    @patch("examples.live_followups.HTTPSConnection")
    def test_configured_workbook_requires_question_and_configuration(self, connect):
        with patch.dict(os.environ, {"NETWORKING_WORKBOOK": ""}):
            for question, message in ((None, "requires --question"), (" ", "nonblank"), ("Who is due?", "NETWORKING_WORKBOOK")):
                with self.subTest(question=question), self.assertRaisesRegex(ValueError, message):
                    run("test-model", "test-key", question, configured_workbook=True)
        connect.assert_not_called()

    @patch("examples.live_followups.HTTPSConnection")
    def test_two_prompts_dispatch_locally(self, connect):
        connection = connect.return_value
        connection.getresponse.side_effect = [
            completed_response([{
                "type": "function_call", "name": "get_followups",
                "arguments": json.dumps({"date": "2026-11-14", **fields}),
            }]) for fields in ({}, {"include_earlier": True})
        ]
        stdout = io.StringIO()
        with patch.dict(os.environ, {"NETWORKING_WORKBOOK": "private.xlsx"}), redirect_stdout(stdout):
            run("test-model", "test-key")
            self.assertEqual(os.environ["NETWORKING_WORKBOOK"], "private.xlsx")
        results = [json.loads(line)["result"] for line in stdout.getvalue().splitlines()]
        self.assertEqual([result["total"] for result in results], [1, 2])
        self.assertEqual(connection.request.call_count, 2)
        for request, phrase in zip(connection.request.call_args_list, ("on", "through")):
            self.assertEqual(request.args, ("POST", "/v1/responses"))
            body = json.loads(request.kwargs["body"])
            self.assertEqual(set(body), {"model", "input", "tools", "store", "parallel_tool_calls", "tool_choice"})
            self.assertEqual(body["input"], f"Who is due {phrase} November 14, 2026?")
            self.assertEqual(body["tool_choice"], "auto")
            self.assertEqual(body["tools"][0]["name"], "get_followups")
            for private in ("private.xlsx", "Alex Example", "Sam Sample", "test-key"):
                self.assertNotIn(private, json.dumps(body))

    @patch("examples.live_followups.HTTPSConnection")
    def test_custom_question_queries_fictional_workbook_once(self, connect):
        question = "Which follow-ups fall on November 13, 2026?"
        connection = connect.return_value
        connection.getresponse.return_value = completed_response([{
            "type": "function_call", "name": "get_followups",
            "arguments": '{"date":"2026-11-13"}',
        }])
        stdout = io.StringIO()
        with patch.dict(os.environ, {"NETWORKING_WORKBOOK": "private.xlsx"}), redirect_stdout(stdout):
            run("test-model", "test-key", question)
            self.assertEqual(os.environ["NETWORKING_WORKBOOK"], "private.xlsx")
        connection.request.assert_called_once()
        body = json.loads(connection.request.call_args.kwargs["body"])
        self.assertEqual(body["input"], question)
        output = json.loads(stdout.getvalue())
        self.assertEqual(output["prompt"], question)
        result = output["result"]
        self.assertEqual((result["query_date"], result["mode"], result["total"]),
                         ("2026-11-13", "exact", 1))
        self.assertEqual(result["contacts"][0]["name"], "Sam Sample")

    @patch("examples.live_followups.HTTPSConnection")
    @patch("networking.followups.load_workbook")
    def test_custom_question_rejects_invalid_tool_call_before_workbook_read(self, load_workbook, connect):
        cases = (
            ("unknown_tool", {"date": "2026-11-14"}, "UNKNOWN_TOOL"),
            ("get_followups", {"date": "2026-11-14", "workbook_path": "other.xlsx"}, "INVALID_INPUT"),
        )
        for name, arguments, code in cases:
            with self.subTest(code=code):
                connect.return_value.getresponse.return_value = completed_response([{
                    "type": "function_call", "name": name, "arguments": json.dumps(arguments),
                }])
                stdout = io.StringIO()
                with patch.dict(os.environ, {"NETWORKING_WORKBOOK": "original.xlsx"}), redirect_stdout(stdout):
                    with self.assertRaisesRegex(ValueError, code):
                        run("test-model", "test-key", "Who is due on November 14, 2026?")
                    self.assertEqual(os.environ["NETWORKING_WORKBOOK"], "original.xlsx")
                load_workbook.assert_not_called()
                self.assertEqual(stdout.getvalue(), "")

    @patch("examples.live_followups.HTTPSConnection")
    def test_blank_question_fails_before_request(self, connect):
        for question in ("", "  "):
            with self.subTest(question=question), self.assertRaisesRegex(ValueError, "nonblank"):
                run("test-model", "test-key", question)
        connect.assert_not_called()

    @patch("examples.live_followups.HTTPSConnection")
    @patch("networking.followups.load_workbook")
    def test_custom_question_without_lookup_gives_date_guidance(self, load_workbook, connect):
        for output in ([], [{"type": "message"}]):
            with self.subTest(output=output):
                connect.return_value.getresponse.return_value = completed_response(output)
                with self.assertRaises(ValueError) as error:
                    run("test-model", "test-key", "Who should I follow up with?")
                self.assertEqual(
                    str(error.exception),
                    "No lookup was requested. Try asking who is due on or through a specific date.",
                )
                load_workbook.assert_not_called()

    @patch("examples.live_followups.HTTPSConnection")
    def test_multiple_calls_are_rejected(self, connect):
        connect.return_value.getresponse.return_value = completed_response([{"type": "function_call"}] * 2)
        with self.assertRaisesRegex(ValueError, "exactly one"):
            request_call("test-model", "test-key", "prompt", {})

    @patch("examples.live_followups.request_call")
    def test_incorrect_interpretation_fails_acceptance(self, call):
        call.return_value = {
            "name": "get_followups",
            "arguments": '{"date":"2026-11-14","include_earlier":true}',
        }
        with self.assertRaisesRegex(ValueError, "did not match"):
            run("test-model", "test-key")
