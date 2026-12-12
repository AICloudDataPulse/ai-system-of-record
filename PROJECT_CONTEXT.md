# AI System of Record — Project Context

**Repository:** `AICloudDataPulse/ai-system-of-record`  
**Stable branch:** `main`
**Current documentation branch:** `docs/milestone-45-status`
**Active feature development:** None. The next increment is open for agreement.
**Development environment:** macOS, VS Code, Python 3.12.3
**Status:** Milestones 1–45 completed and merged into `main`.
Milestone 45 added numbered sandbox backups and verified recovery copies.
Milestone 44 added opt-in persistent updates to a fictional sandbox workbook.
Milestone 43 moved preview and update logic into `networking/reschedule.py`.
Milestone 42 added a final check for workbook edits before replacement.
Milestone 41 protected existing staged workbooks during fictional rescheduling.
Milestone 40 added a controlled error when the staged workbook fails format validation.
Milestone 39 protected existing backups during fictional workbook rescheduling.
Milestone 38 added a successful early exit when the requested due date already matches the preview.
Milestone 37 verified that a confirmed reschedule follows the selected contact when worksheet rows move.
Milestone 36 added a due-date recheck after confirmation in the fictional rescheduling example.
Milestone 35 verified that a failed final replacement preserves the fictional workbook and its backup.
Milestone 34 verified that a staged due-date mismatch stops replacement of the fictional workbook.
Milestone 33 delivered the first confirmed write to a temporary fictional workbook and verified the saved date on macOS.
Milestone 32 verified that the configured-workbook preview rejects an invalid stored due date and preserves the workbook.
Milestone 31 extended the local rescheduling preview to the configured workbook and verified it on macOS.
Milestone 30 added a read-only rescheduling preview and verified its output on macOS.
Milestone 29 verified live exact-date and due-through lookups against the configured personal workbook on macOS.
Milestone 28 added date guidance when the model requests no lookup.
Milestone 27 verified that the live example rejects invalid tool calls before reading a workbook.
Milestone 26 added `--question` to the live example. The developer verified a
custom due-through question on macOS using the temporary fictional workbook.
Milestone 25 is the first verified live LLM tool call. On macOS, the developer
used `gpt-4.1-mini` to select and parameterize `get_followups` for two questions.
Python executed both read-only queries against a temporary fictional workbook.
Milestone 24 merged through PR #39. All 81 tests and the synthetic example passed.
Milestone 23 merged through PR #37. All 79 tests and the synthetic example passed.
Milestone 22 merged through PR #35. All 78 tests and the synthetic example passed.
Milestone 21 merged through PR #33 with successful post-merge CI.
The Milestone 19 status update merged through PR #30
(commit `e8a1cfb6b4358cf7d7de333ce26527cdd6c6f7d5`), with successful post-merge CI.
Milestone 20 merged through PR #31
(commit `763a80a1b9442473bfd9f03557bd07552c568823`).
GitHub-hosted validation succeeded on the PR and the merged commit in `main`,
including the 75-test suite and synthetic example.
The Milestone 18 status update merged through PR #28
(commit `97dd6de083ae61845bcda3cad39b440f9f2c2557`).
Milestone 19 merged through PR #29
(commit `a2d537937be3b867650cfd5809b4615462dc39ae`).
GitHub-hosted validation succeeded on the pull request and on the subsequent
push to `main`, including dependency installation, tests, and the synthetic example.
Milestone 18 merged through PR #27
(commit `34eb35c8e3b541f5705c1fe670767052b3de0867`).
The user ran the synthetic example locally on macOS and shared output matching
all four expected scenarios. A local run of the full 70-test suite remains
unconfirmed; the suite passed in the execution environment.
The Milestone 17 status update merged through PR #26
(commit `53d4276a921b206c3572d1461369117a174949b4`).
Milestone 17 merged through PR #25
(commit `3f86f791f487e9ca68eaf5377858758554b41dd5`).
The merged tree matches the version that passed all 70 tests with resource
warnings enabled and no warnings in the execution environment on November 14, 2026.
Local macOS validation and synchronization remain unconfirmed.
The Milestone 16 status update merged through PR #24
(commit `85e8e798455a602f59bb06c3955477f0ea725329`).
Milestone 16 merged through PR #23
(commit `ee7a351f057116d049e672a94e84d9acf920bd68`).
The merged tree matches the version that passed all 63 tests with resource
warnings enabled and no warnings. Local macOS validation and synchronization
remain unconfirmed.
The Milestone 15 status update merged through PR #22
(commit `30b0e92422b036a1578745035e27043310c738f9`).
Milestone 15 merged through PR #21 on November 14, 2026
(commit `93dd95ca395df4c9dfb604f59fc0b37b9824a4b6`).
The merged tree matches the version that passed all 57 tests with resource
warnings enabled and no warnings. Local macOS validation and synchronization
remain unconfirmed.
The Milestone 14 status update merged through PR #20
(commit `db6541ec4ea19e3d54846d9a7d47a9bf0b3e63a1`).
Milestone 14 merged through PR #19 on November 14, 2026
(commit `8d971e87cef452c88d93ad10476647babb600d5a`).
The merged tree matches the version that passed all 56 tests with resource
warnings enabled and no warnings. Local macOS validation and synchronization
remain unconfirmed.
The Milestone 13 status update merged through PR #18
(commit `01b555bdcb1de19d94e532bbe60124be4fb2d815`).
Milestone 13 merged through PR #17 on November 14, 2026
(commit `149a4d7ca323272a1422dcac6fcefdb22d2c3a54`).
The merged tree matches the version that passed all 54 tests with resource
warnings enabled and no warnings. Local macOS validation and synchronization
remain unconfirmed.
The Milestone 12 status update merged through PR #16
(commit `c257a8e3ac62e6f332251f48ba030da55d519f00`).
Milestone 12 merged through PR #15 on November 14, 2026
(commit `6e4f8fdebb5e6792abdfb684b0fd985e683b50ec`).
The merged tree matches the version that passed all 47 tests in the execution
environment. Local macOS validation and synchronization remain unconfirmed.
Milestone 11 merged through PR #14 on November 14, 2026
(commit `0cdee44d16ea27ef3729497699aa03d7e085cd61`).
The Milestone 10 status update merged through PR #13 on November 13, 2026
(commit `aa3a4a834dafee75eb19d9d928162f3fa9d4be2f`).
Milestone 10 merged through PR #12 on November 13, 2026.
All 37 automated tests passed in the execution environment before merge.
Local macOS validation and synchronization have not been separately confirmed.
The Milestone 9 status update was merged through PR #11 on November 12, 2026
(commit `4e13620bf295591c7a4cb46eeefc1af21dd5d593`).
Milestone 9 merged through PR #10 on November 12, 2026.
The Milestone 7 status update was merged through PR #7 on November 10, 2026.
The Milestone 8 status update was merged through PR #9 on November 11, 2026
(commit `18d26ad5bf8f2888e943fece8da859a435d17f7b`).

## 1. Project objective

Develop a secure, controlled integration between AI assistants and external systems of record.

The initial use case is a personal networking and career-management Excel workbook.

The project will progress incrementally from deterministic Python utilities toward AI-assisted workflows and potentially MCP-based integration.

## 2. Architecture decisions

- The local Excel workbook is the authoritative working statement of record.
- OneDrive is used for backup and recovery, not continuous synchronization.
- The workbook must never be committed to GitHub.
- Access to the configured personal workbook is read-only.
- The local write example uses a temporary fictional workbook by default or a persistent fictional sandbox with `--sandbox`. It validates the target and date, requires explicit confirmation, and rechecks the current due date before creating a backup. The command creates both the backup and staged files exclusively to preserve existing files.
- Immediately before replacement, the command compares the fictional workbook with its backup byte-for-byte. Another writer can still edit the file between the final read and replacement.
- Keep the implementation simple and avoid unnecessary infrastructure.
- Use synthetic data for public examples and tests.

## 3. Repository and configuration management

**GitHub account:** AICloudDataPulse  
**Repository:** `ai-system-of-record`

Branching strategy: GitHub Flow.

- `main`: stable, tested code
- `feature/*`: new functionality
- `fix/*`: bug fixes
- `docs/*`: documentation
- `chore/*`: maintenance

Use short-lived branches, meaningful commits, pull requests, and merge completed features into `main`.

The [Protect main ruleset](https://github.com/AICloudDataPulse/ai-system-of-record/rules/28298821) requires a pull request and the
GitHub Actions check `Tests and synthetic example`. Required approvals are set to zero
for the solo-maintainer workflow. The ruleset blocks force pushes and branch deletion.

SSH authentication is configured using a dedicated ACDP identity (`github-acdp`).

## 4. Current implementation

**Script:** `networking/followups.py`  
**Library:** `openpyxl`  
**Python environment:** `.venv`

The script:

1. Opens the local Excel workbook in read-only mode.
2. Validates the `Contacts` worksheet and its required first-row headers,
   then reads its records.
3. Accepts a date in `YYYY-MM-DD` format, through `--date` or the existing
   interactive prompt when the option is omitted.
4. Matches records using the `Follow-up Due` column: exact date by default,
   or on/before the entered date with `--due-through`.
5. Prints contact name, company, next action, and follow-up due date.
6. Reports the number of matching contacts.
7. With `--json --date YYYY-MM-DD`, prints a JSON object containing `contacts`
   and `total`, without a prompt or text summary. The three display fields
   are strings or null for blank cells; `followup_due` is a YYYY-MM-DD string. JSON mode collects matching records in memory.
   Omitting `--date` with `--json` is a usage error (status 2). Handled errors
   leave stdout empty and retain plain-text stderr messages and status 1.

The workbook currently contains four worksheets:

- Contacts
- Referals
- Applications
- Interviews

Query selection is isolated in `iter_followups(rows, columns, target_date,
include_earlier=False)` (the last argument is keyword-only). It yields
dictionaries with `name`, `company`, `next_action`, and `followup_due`.
Worksheet order and display cell values are preserved; the due value is a
native datetime.date, with datetime cells normalized to their calendar date. It uses validated rows/columns and a validated date,
performs no console I/O, and requires the caller to keep the workbook open
while consuming the iterator.

`query_followups(workbook_path, target_date, *, include_earlier=False)` owns
read-only loading, schema validation, collection of selected records, and
workbook closure. It returns a list with native display cell values and
calendar-date due values, raises exceptions,
and performs no prompting, configuration lookup, printing, or process exits.
The query requires a `datetime.date` excluding `datetime.datetime` and a
Boolean `include_earlier`. Invalid types raise TypeError before workbook
access, without coercion. CLI date-string parsing remains separate.
`ContactSchemaError` (a ValueError
subclass) identifies known worksheet/header problems without catching unrelated
ValueErrors as schema failures. `main()` retains configuration, input, error
reporting, and text/JSON formatting. Both formats now buffer matching records
and print only after the query has completed and the workbook is closed.

`get_followups(date_value, *, include_earlier=False)` is a small adapter in
the same module. It validates a YYYY-MM-DD string and Boolean flag before
configuration lookup, reads NETWORKING_WORKBOOK at call time, and delegates
to `query_followups()`. It accepts no workbook path, returns records
unchanged, and propagates exceptions without prompting, printing, or exiting.
Wrong argument types raise TypeError; invalid date strings or missing/empty
configuration raise ValueError. The CLI retains its existing flow.

`get_followups_response(date_value, *, include_earlier=False)` calls the
adapter and returns a JSON-compatible dictionary. Success contains ok=true,
normalized query_date, mode (exact/due_through), contacts, and total.
No matches is successful. Expected failure contains only ok=false and error
(code/message), using fixed messages without raw inputs, paths, or exceptions.
Codes distinguish invalid input, configuration, schema, format, missing file,
permission denial, and other file-access failures. See README.md for the
exact contract. Unexpected exceptions and formatting errors propagate.

WorkbookConfigurationError subclasses ValueError to distinguish missing/empty
configuration without catching unrelated ValueErrors. The adapter still
raises exceptions and returns native records. A shared private formatter
serves the wrapper and CLI; the existing CLI JSON contract is unchanged.

`handle_followup_request(request)` accepts a decoded dictionary requiring
`date` and allowing only optional `include_earlier` (default False). It rejects
invalid shapes with a safe INVALID_INPUT response and delegates field validation
and querying to `get_followups_response()`. It preserves requests and responses,
performs no JSON parsing or console I/O, and accepts no workbook path.
Unexpected exceptions propagate. See README.md for examples.

`handle_followup_json(request_text)` accepts a Python string containing one JSON
document. It rejects duplicate keys at any depth and nonstandard constants such
as `NaN`. Decoding failures and non-string inputs return a fixed `INVALID_INPUT`
response before workbook access. Successfully decoded values go to
`handle_followup_request()` for validation and querying. Unexpected handler
exceptions propagate.

[The `get_followups` tool definition](networking/get_followups.tool.json) describes
when an assistant should request the read-only lookup. Its input schema requires
`date` and allows one optional Boolean, `include_earlier`, which defaults to
`false`. Additional fields are disallowed. A host can call
`dispatch_tool_call(tool_name, arguments_json)` with the exact name `get_followups`
and serialized arguments. The dispatcher delegates to `handle_followup_json()`.
Other names return `UNKNOWN_TOOL` before argument parsing or workbook access.
The opt-in `examples/live_followups.py` sends the supplied `--question` text and tool definition
to the OpenAI Responses API in one request. By default, it uses a temporary fictional workbook and runs two fixed questions if `--question` is omitted. With `--configured-workbook`, it requires a single question and obtains the workbook path from `NETWORKING_WORKBOOK`. Python validates and executes the read-only tool call locally. The workbook path, rows, and results stay on the host. The deterministic CLI runs entirely locally.

Run `python -m examples.followup_response` to exercise the dictionary handler
with a temporary fictional workbook. The example prints a JSON response for
each of four requests: exact date, due through a date, no matches, and an
invalid date.

### Rescheduling

`networking/reschedule.py` provides `preview_reschedule(path, name, proposed_date)`
and `apply_reschedule(path, preview, *, confirmed, backup_number=1)`. The caller selects an
authorized workbook and obtains confirmation. The module reads no environment
configuration and performs no console I/O. Applying a change requires the
Boolean value `True`, rechecks the preview and returns the verified date.
An unchanged date skips the write.

`examples/reschedule_preview.py` supports read-only previews of the configured
workbook. `examples/reschedule_apply.py` uses a temporary fictional workbook by default.
It displays the preview and requires the user to enter `yes` before applying a change.

For a persistent test, set `NETWORKING_SANDBOX_WORKBOOK` to a new absolute
`.xlsx` path in a trusted local directory outside the repository. Run
`python -m examples.create_sandbox` once, then use `--sandbox` with
`python -m examples.reschedule_apply`. See [the README](README.md#keep-a-fictional-workbook-for-inspection-in-excel)
for the full macOS example. Leave `NETWORKING_WORKBOOK` unchanged.

The CLI checks the sandbox path and workbook marker before preview and after
confirmation. It rejects collisions with the personal workbook, including
aliases and the backup and staging paths. The marker helps prevent accidental
selection of unrelated workbooks. It provides no authentication or file locking.
Each persistent update saves the previous workbook. Backup 1 keeps the
`.backup.xlsx` filename. The CLI chooses one above the highest existing
backup number for later changes, such as `.backup-2.xlsx`. Exclusive creation
protects existing files. A failed update can leave a backup or pending file.
The CLI does not automatically prune backups.

Run `python -m examples.restore_sandbox --backup 2` to recover backup 2
into a separate `.restored-2.xlsx` file. Recovery checks the fictional marker
and compares the saved copy byte-for-byte with the selected backup. It works
even if the active sandbox is missing and refuses to overwrite an existing
recovery copy. To continue from a recovered version, inspect it first and
point `NETWORKING_SANDBOX_WORKBOOK` at the copy.

### Date validation and testing

- `parse_followup_date()` validates calendar dates and requires
  `YYYY-MM-DD` format, allowing surrounding whitespace.
- Invalid input produces a clear error and exits with status 1 before
  opening the workbook.
- Workbook configuration is read inside `main()`, allowing the parser
  to be imported without setting `NETWORKING_WORKBOOK`.
- Automated tests use Python's built-in `unittest` framework.
- Validation tests: `tests/test_followups.py`.
- Query tests: `tests/test_followup_queries.py`, using temporary synthetic
  workbooks and the real read-only workbook loader.
- Selection tests: `tests/test_followup_selection.py`, covering returned records
  independently of console formatting.
- JSON tests: `tests/test_followup_json.py`, covering the output contract,
  both modes, validation, errors, and workbook preservation.
- Workbook-query tests: `tests/test_workbook_query.py`, covering returned
  values, lifecycle, exception propagation, separation from CLI/configuration,
  and argument validation before workbook access.
- Adapter tests: `tests/test_followup_adapter.py`, covering configured queries,
  validation before configuration/access, errors, and workbook preservation.
- Tool definition test: `tests/test_followup_tool.py` checks the published tool
  name, required and optional arguments, types, date format, and default mode.
- Request tests: `tests/test_followup_request.py` covers both dictionary and JSON
  inputs, rejection before workbook access, and equivalent synthetic query results.
- Response tests: `tests/test_followup_response.py`, covering the response
  contract, safe errors, JSON conversion, native records, and unexpected errors.
- Schema tests: `tests/test_contact_schema.py`, covering both CLI modes and
  workbook closure after schema errors.
- File-format tests: `tests/test_workbook_formats.py`, covering unsupported
  extensions and invalid ZIP containers detected during workbook loading.

Run tests from the repository root with the project virtual
environment activated:

    python -m unittest discover -s tests -v

Dependencies must be installed in the virtual environment from
`requirements.txt`.

## 5. Verified milestones

**Milestone 1 — Completed**

Successfully opened the workbook and listed its worksheets.

**Milestone 2 — Completed**

Successfully queried contacts requiring follow-up on November 7, 2026.

Result: three matching contacts.

The workbook was not modified.

**Milestone 3 — Completed**

Removed the hardcoded workbook path and introduced the
NETWORKING_WORKBOOK environment variable.

Verified that the November 7, 2026 query still returns
the same three contacts.

The workbook remains read-only.

**First GitHub Flow cycle — Completed**

- Implemented and tested Milestones 1–3.
- Created and reviewed the first pull request.
- Squash-merged `feature/networking-followups` into `main`.
- Synchronized the local `main` branch with GitHub.
- Deleted the completed local feature branch.
- Created `feature/followup-validation` for Milestone 4.

**Milestone 4 — Completed and merged**

Implemented:
- Strict YYYY-MM-DD date validation with surrounding whitespace allowed.
- Clear error handling for invalid date input.
- Missing or empty NETWORKING_WORKBOOK configuration handling.
- Missing workbook, permission-denied, and other file-access error handling.
- Automated tests using Python's built-in unittest framework.

Verified locally:
- All 10 automated tests pass.
- Date tests cover valid dates, surrounding whitespace, leap-day
  handling, and eight invalid-input cases.
- Configuration tests cover missing, empty, whitespace-only,
  and configured workbook paths.
- File-access tests simulate missing files, permission failures,
  and other operating-system errors.
- Manual invalid-date and missing-configuration checks passed:
  clear errors without tracebacks and exit status 1.
- Manual missing-file check passed: clear error without a traceback
  and exit status 1.
- The normal November 7, 2026 query still returns three follow-ups.

Workbook access remains read-only. Tests do not require personal
workbook data.

Malformed workbook contents and worksheet-schema validation are
outside this milestone's scope.

Merged into `main` through PR #2 on November 8, 2026
(merge commit `9e08e26178070f7be3b387f8c4c79ec9846c249d`).

**Milestone 5 — Completed and merged**

Added four automated tests in `tests/test_followup_queries.py`:
- Matching contact details and total, including a date-time value with
  a non-midnight time.
- Exclusion of contacts due on other dates and contacts with blank dates.
- Zero matching contacts.
- Byte-for-byte workbook preservation after a successful query.

Tests generate synthetic Excel workbooks in `TemporaryDirectory` and
exercise `main()` with the real workbook loader. Input, configuration,
and console output are controlled within each test. Temporary files are
cleaned up automatically; no workbook fixtures or personal data are committed.

Verified on November 9, 2026 in the development execution environment:
- Python 3.12.14 and openpyxl 3.1.5.
- `python -m unittest discover -s tests -v`: all 14 tests passed.
- No production code or dependency changes.

Merged into `main` through [PR #3](https://github.com/AICloudDataPulse/ai-system-of-record/pull/3)
on November 9, 2026
(merge commit `9129e5f3c2e453a82cb57c0e44ce108233d0a2c6`).

Local validation also completed on macOS on November 9, 2026, as confirmed
by the developer's terminal output:
- Project `.venv` activated.
- Dependencies from `requirements.txt` satisfied:
  openpyxl 3.1.5 and et_xmlfile 2.0.0.
- `python -m unittest discover -s tests -v`: all 14 tests passed,
  ending with `OK`.

Validation used temporary synthetic workbooks; the personal workbook
was not required.

**Milestone 6 — Completed and merged**

Expanded `README.md` with environment setup, workbook configuration,
query/test commands, required worksheet headers, architecture, data protection,
current limitations, and the GitHub Flow review process.

Validation on November 9, 2026 in the execution environment:
- Reviewed the documentation against the current source and pinned dependencies.
- Activated the existing virtual environment and checked requirements installation.
- All 14 automated tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Ran the documented script entry point using a temporary synthetic workbook
  at a path containing spaces; output matched the README example and exit status was 0.
- Checked invalid-date and missing-configuration invocations: clear errors
  and exit status 1.
- No application code, tests, dependencies, or infrastructure changed.

The existing execution virtual environment uses installed runtime packages.
Fresh dependency downloads and a new macOS setup were not revalidated.
No personal workbook was accessed.

The preceding context-only update was merged through PR #4
(commit `281eac089e4e9fc9e10f7df7ed308739496a1391`).

Merged through [PR #5](https://github.com/AICloudDataPulse/ai-system-of-record/pull/5)
on November 9, 2026 (commit `c8ec6b40d97ad4521af7df9320fa69f90869f1ef`).
The developer's November 10 terminal output confirmed local `main` at this
commit with a clean working tree and the virtual environment active.

**Milestone 7 — Completed and merged**

Added the optional `--due-through` command-line flag. The existing interactive
date prompt remains; without the flag, exact-date behavior is unchanged.
With the flag, records due on or before the entered date are included.
Results retain worksheet order and the existing output fields and total.
Blank and non-date values are skipped. Date-times use their calendar date.
This query does not inspect completion status or infer today's date.

Validation on November 10, 2026 in the execution environment:
- The original 14-test baseline passed before changes.
- All 21 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Seven additional tests cover inclusive boundaries and earlier dates,
  later/blank/text exclusions, zero matches, workbook preservation, actual
  CLI invocations for both modes, invalid dates, and unknown CLI options.
- Tests use temporary synthetic workbooks; no personal data was accessed.
- Read-only loading, configuration, and pinned dependencies are unchanged.

The execution virtual environment uses installed runtime packages;
fresh dependency downloads were not revalidated.

The developer confirmed successful local testing and merge on November 10,
2026. Detailed local test output was not supplied for this increment; the
21-test execution-environment result above is independently recorded.

Merged into `main` through [PR #6](https://github.com/AICloudDataPulse/ai-system-of-record/pull/6)
on November 10, 2026
(merge commit `9616ae3e2b9aeea613a8ac0da564d5cb6651cc2c`).
GitHub confirmed that `main` points to this merge commit. Synchronization of
the developer's local `main` after this merge has not been confirmed.

**Milestone 8 — Completed and merged**

Added validation before scanning contact records:
- Require a worksheet named exactly `Contacts` and a nonblank first row.
- Require exactly one occurrence of each header: `Name`, `Company`,
  `Next Action`, and `Follow-up Due`.
- Report missing and duplicate required headers without printing workbook
  records or the configured path. Schema errors go to standard error and
  exit with status 1, without a traceback.
- Preserve exact header matching, arbitrary column order, ignored extra
  columns, both date-query modes, and read-only access.
- A valid header-only worksheet returns zero follow-ups successfully.
- Close the workbook on validation failure through the existing `finally` block.

Validation on November 11, 2026 in the execution environment:
- Original 21-test baseline passed before changes.
- All 30 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Nine new tests cover missing worksheet, empty worksheet, blank first row,
  each missing/duplicate required header, exact header spelling/spacing,
  header-only sheets, reordered/extra columns, and closure after schema errors.
- CLI cases exercise both query modes with temporary synthetic workbooks;
  error cases verify status 1, no traceback or query results, and unchanged
  workbook bytes. Valid reordered-column queries also preserve workbook bytes.
- No personal workbook was accessed; no dependencies or infrastructure changed.
- The execution virtual environment uses installed runtime packages;
  fresh dependency downloads were not revalidated.

Merged into `main` through [PR #8](https://github.com/AICloudDataPulse/ai-system-of-record/pull/8)
on November 11, 2026
(merge commit `be6452389a34e1efd2fac70673605c532d4046b2`).
The developer reported the merge, and GitHub confirmed PR #8 is merged
and `main` points to this commit at verification time.
Local macOS validation and synchronization of the developer's local `main`
have not been separately confirmed; the merge report alone is not test evidence.
Malformed workbook and unsupported-file-format handling remain out of scope.

**Milestone 9 — Completed and merged**

Added targeted handling around workbook loading for `InvalidFileException`
(unsupported extensions) and `BadZipFile` (invalid Excel ZIP containers).
Errors go to standard error with status 1, without raw exception details,
configured paths, tracebacks, or query results. Existing valid query behavior,
read-only loading, configuration, and dependencies are unchanged.

Validation on November 12, 2026 in the execution environment:
- Original 30-test baseline passed before changes.
- All 33 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Three new tests exercise both CLI modes with unsupported `.xls`, `.xlsb`,
  and `.csv` files; empty/text `.xlsx` files; and a truncated workbook ZIP.
- Cases verify status 1, exact error output, no path disclosure or results,
  and byte-for-byte file preservation.
- Tests use temporary synthetic files only; no personal workbook was accessed.
- The project virtual environment uses installed runtime packages;
  fresh dependency downloads were not revalidated.
- Local macOS validation has not been separately confirmed.

Merged into `main` through [PR #10](https://github.com/AICloudDataPulse/ai-system-of-record/pull/10)
on November 12, 2026
(merge commit `aa3b1e3d0b0e7a6001320465fc3a9fe6594e8803`).
The developer reported review and merge; GitHub confirmed the merge and
`main` at this commit. The merged tree matches the version that passed all
33 tests. Local macOS validation and synchronization of the developer's
local `main` have not been separately confirmed.

Deeper corruption within a valid ZIP archive and failures during row iteration
remain outside this increment. No broad exception handler was introduced.

**Milestone 10 — Completed and merged**

Added optional `--date YYYY-MM-DD` to both exact-date and `--due-through` queries.
Omitting the option retains the interactive prompt. Both paths reuse
`parse_followup_date()`. An explicit empty/invalid date exits with status 1
before configuration lookup or workbook access; a missing argument value exits
with argparse usage status 2. Output fields, ordering, and read-only access remain
unchanged. No dependencies or infrastructure were added.

Validation on November 13, 2026 in the execution environment:
- Original 33-test baseline passed before changes.
- All 37 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Four additional tests cover explicit dates in both modes, identical results
  without prompting, surrounding whitespace, leap days, invalid/empty dates,
  missing option values, validation before workbook access, and unchanged bytes.
- Existing interactive CLI and workbook error tests continue to pass.
- Synthetic temporary workbooks only; no personal workbook accessed.
- The project virtual environment uses installed runtime packages; pinned
  requirements were satisfied, but fresh dependency downloads were not tested.
- Local macOS validation has not been separately confirmed.

Merged into `main` through [PR #12](https://github.com/AICloudDataPulse/ai-system-of-record/pull/12)
on November 13, 2026
(merge commit `ed6646920d4375c559dd173ddc2af19ac50d2e48`).
The developer reported review and merge; GitHub confirmed PR #12 is merged
and `main` points to this commit at verification time. The merged tree
(`0a8f4ae1f89151464aac65c3292fc1cc904cec8b`) matches the tested version.
Local macOS validation and synchronization of the developer's local `main`
have not been separately confirmed.

**Milestone 11 — Completed and merged**

Extracted follow-up selection into `iter_followups()` in the existing module.
The CLI consumes its records while retaining input, configuration, workbook
ownership, error reporting, output formatting, and totals. Exact-date and
due-through matching, date-time normalization, skipped non-date cells, and
worksheet ordering remain unchanged. No dependencies or infrastructure added.

Validation on November 14, 2026 in the execution environment:
- Original 37-test baseline passed before changes.
- All 41 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Four new selection tests cover projected records, no console I/O, both modes,
  inclusive boundaries, worksheet order, blank/text/numeric date exclusions,
  empty inputs/results, reordered columns, and exclusion of extra fields.
- Existing CLI, error-handling, schema, and byte-preservation tests passed.
- Synthetic data only; no personal workbook accessed.
- Installed runtime packages satisfy pinned requirements (including et_xmlfile
  2.0.0); fresh dependency downloads were not revalidated.
- Local macOS validation and synchronization have not been confirmed.

Merged through [PR #14](https://github.com/AICloudDataPulse/ai-system-of-record/pull/14)
on November 14, 2026 (commit `0cdee44d16ea27ef3729497699aa03d7e085cd61`).
The developer reported review and merge; GitHub confirmed the merge. The merged
tree (`f7942503b4c6efaf73950d7fefd4f7b35395f272`) matches the tested version.
Local macOS validation and synchronization remain unconfirmed.

**Milestone 12 — Completed and merged**

Added optional `--json` requiring explicit `--date`. Both date-query modes
reuse `iter_followups()`. Successful stdout contains only one JSON object:
`contacts` is an array of name/company/next_action objects and `total` is
its count. Blank display cells become null and other display values become
strings. Zero matches returns an empty array and total 0. Existing text-mode
behavior and read-only access remain unchanged. Only the standard-library
json module is added; dependencies and infrastructure are unchanged.

Validation on November 14, 2026 in the execution environment:
- Original 41-test baseline passed before changes.
- All 47 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Six JSON tests cover both modes, order/count, Unicode/quotes/backslashes/
  newlines, nulls, other display cell types, empty results, required explicit
  date before input/configuration/access, invalid dates, configuration/file/
  schema errors, empty stdout on handled failures, and unchanged workbook bytes.
- Existing text CLI and query/schema/file tests continue to pass.
- Synthetic data only; no personal workbook accessed.
- Installed runtime packages satisfy pinned requirements; fresh dependency
  downloads and local macOS validation were not revalidated.
- JSON mode buffers matching records. Deeper corruption and row-iteration
  failures remain outside the existing friendly error handling.

Merged through [PR #15](https://github.com/AICloudDataPulse/ai-system-of-record/pull/15)
on November 14, 2026 (commit `6e4f8fdebb5e6792abdfb684b0fd985e683b50ec`).
The developer reported review and merge; GitHub confirmed PR #15 is merged
and `main` points to this commit at verification time. The merged tree
(`bce45a2ec959c50c2b8b309283bd2063f34e2302`) matches the tested version.
Local macOS validation and synchronization have not been separately confirmed.

**Milestone 13 — Completed and merged**

Added `query_followups()` in the existing module to own the read-only workbook
lifecycle and return selected contact dictionaries. `main()` calls it and
retains configuration, input, error reporting, and output formatting. Added
`ContactSchemaError` to distinguish known schema failures from unexpected
ValueErrors. No dependencies or infrastructure added.

Validation on November 14, 2026 in the execution environment:
- Original 47-test baseline passed before changes.
- All 54 tests passed with Python 3.12.14 and openpyxl 3.1.5.
- Seven new tests cover both modes, native returned values and order, read-only
  loading, empty/header-only results, closure on success/schema/iteration
  failures, unchanged bytes, file-error propagation, no console/configuration
  interaction, explicit row-stream cleanup before workbook closure, and
  unexpected ValueErrors remaining unhandled by the CLI.
- Existing text/JSON CLI, schema, and file-error tests passed.
- A resource warning during initial validation led to explicit row-iterator
  closure on schema errors and in query cleanup. The final full-suite run
  with ResourceWarning enabled passed without warnings.
- Synthetic data only; no personal workbook accessed.
- Installed runtime packages satisfy pinned requirements; fresh downloads
  and local macOS validation were not performed.

Both CLI formats now collect matches before printing, so memory use grows
with matching records and failures produce no partial contact output.
The CLI's specific schema/file/format handlers now surround the complete
query. Other corruption/iteration exceptions remain unhandled; no broad
exception catch was added.

Merged through [PR #17](https://github.com/AICloudDataPulse/ai-system-of-record/pull/17)
on November 14, 2026 (commit `149a4d7ca323272a1422dcac6fcefdb22d2c3a54`).
The developer reported review and merge; GitHub confirmed PR #17 is merged
and `main` points to this commit at verification time. The merged tree
(`44031adffe8f4e3ec93fbac0fb98607bd3ba6ac9`) matches the tested version.
Local macOS validation and synchronization have not been separately confirmed.

**Milestone 14 — Completed and merged**

Added explicit type checks at the start of `query_followups()`:
- `target_date` must be a datetime.date and must not be a datetime.datetime.
- `include_earlier` must be a bool.
- Invalid arguments raise clear TypeErrors before load_workbook is called.
- No coercion, date-string parsing, or workbook-path policy changes.
- Valid query behavior, CLI formats, and read-only access are preserved.
- No dependencies or infrastructure added.

Validation on November 14, 2026 in the execution environment:
- Original 54-test baseline passed before changes.
- All 56 tests passed with ResourceWarning enabled and no warnings, using
  Python 3.12.14 and openpyxl 3.1.5.
- Two new tests cover strings, None, numeric/Boolean/container date inputs,
  naive and timezone-aware datetimes, and non-Boolean flags including 0/1,
  floats, strings, None, and containers.
- Invalid-input cases assert TypeError messages, no workbook-loader call,
  and empty stdout/stderr. Date rejection is exercised in both query modes.
- Existing valid-date/Boolean queries and text/JSON CLI tests passed.
- Synthetic data only; no personal workbook accessed.
- Fresh dependency downloads and local macOS validation were not performed.

Merged through [PR #19](https://github.com/AICloudDataPulse/ai-system-of-record/pull/19)
on November 14, 2026 (commit `8d971e87cef452c88d93ad10476647babb600d5a`).
The developer reported review and merge; GitHub confirmed PR #19 is merged
and `main` points to this commit at verification time. The merged tree
(`00bfb08108ae555ead055dbdba8d77d883a8a889`) matches the tested version.
Local macOS validation and synchronization have not been separately confirmed.

**Milestone 15 — Completed and merged**

Added `followup_due` to records from `iter_followups()` and
`query_followups()`. The Python value is a native date; Excel date-times
are normalized to their calendar date using the existing matching logic.
Text output adds `Follow-up Due: YYYY-MM-DD` after Next Action, and JSON
adds a `followup_due` ISO-date string. The three existing fields, filtering,
ordering, totals, and read-only access retain their behavior.

This is an additive output-contract change: consumers requiring exact
dictionary/JSON keys or text line counts must account for the new field/line.
No dependencies, configuration changes, or infrastructure added.

Validation on November 14, 2026 in the execution environment:
- Original 56-test baseline passed before changes.
- All 57 tests passed with ResourceWarning enabled and no warnings, using
  Python 3.12.14 and openpyxl 3.1.5.
- Updated selection/query expectations verify actual due values and native
  date types in both modes, including earlier dates and date-time cells.
- Added a focused date/date-time normalization test covering leap day in
  both modes.
- Text expectations assert the extra line, including due-through results
  spanning dates. JSON expectations assert ISO-date strings for both modes
  using a non-midnight Excel date-time.
- Existing empty-result, error-handling, resource-cleanup, and workbook
  byte-preservation tests passed.
- Synthetic data only; no personal workbook accessed.
- Fresh dependency downloads and local macOS validation were not performed.

Merged through [PR #21](https://github.com/AICloudDataPulse/ai-system-of-record/pull/21)
on November 14, 2026 (commit `93dd95ca395df4c9dfb604f59fc0b37b9824a4b6`).
The developer reported review and merge; GitHub confirmed PR #21 is merged
and `main` points to this commit at verification time. The merged tree
(`e3658a424cd2678815b38887d57675f31586b2ed`) matches the tested version.
Local macOS validation and synchronization have not been separately confirmed.

**Milestone 16 — Completed and merged**

Added `get_followups()` to compose existing date parsing, workbook
configuration, and read-only querying. Inputs are a date string and Boolean
flag, with no workbook-path argument. Validate types and parse the date before
reading configuration or opening a workbook. Return native query records
unchanged and let exceptions propagate. No CLI changes, response envelope,
error codes, AI/MCP connection, new dependencies, or infrastructure.

Validation on November 14, 2026 in the execution environment:
- Original 57-test baseline passed before changes.
- All 63 tests passed with ResourceWarning enabled and no warnings, using
  Python 3.12.14 and openpyxl 3.1.5.
- Six new adapter tests cover both modes, whitespace, valid leap day/empty
  results, native returned values, no prompting/output, and unchanged bytes.
- Invalid date types/strings and non-Boolean flags fail before configuration,
  query delegation, or workbook access.
- Missing/empty/whitespace-only configuration raises ValueError without
  querying. File/format/schema/unexpected query exceptions propagate unchanged.
- Existing CLI, query, lifecycle, and validation tests passed.
- Synthetic data only; no personal workbook accessed.
- Fresh dependency downloads and local macOS validation were not performed.

Merged through [PR #23](https://github.com/AICloudDataPulse/ai-system-of-record/pull/23)
(commit `ee7a351f057116d049e672a94e84d9acf920bd68`).
The developer reported review and merge; GitHub confirmed PR #23 is merged
and `main` points to this commit at verification time. The merged tree
(`8c737dfb6f205177ccd141f099a1bbc5bf1b285f`) matches the tested version.
Local macOS validation and synchronization have not been separately confirmed.

**Milestone 17 — Completed and merged**

Added `get_followups_response()` with normalized success metadata and
defined safe error responses. The wrapper validates inputs locally before
calling `get_followups()`. Narrow exception handling distinguishes expected
failures; unexpected TypeError/ValueError/KeyError/RuntimeError still propagate.
WorkbookConfigurationError is a ValueError subclass, preserving existing
ValueError-based handling. Extracted shared JSON contact formatting without
changing the CLI format or mutating native records.

Validation on November 14, 2026 in the execution environment:
- Original 63-test baseline passed before changes.
- All 70 tests passed with ResourceWarning enabled and no warnings, using
  Python 3.12.14 and openpyxl 3.1.5.
- Seven new tests cover exact/due-through/empty results, normalized dates,
  full response shapes, JSON round-trips, Unicode/newlines/nulls/numeric
  display values, and equality with existing CLI JSON contact data.
- Invalid inputs fail before configuration or access. Missing configuration,
  real missing/invalid/schema workbooks, and simulated permission/access
  errors produce safe codes/messages without path or exception disclosure.
- Unexpected adapter/formatting errors propagate. Native records remain
  unchanged and synthetic workbook bytes are preserved.
- Existing CLI, adapter, query, lifecycle, and validation tests passed.
- No personal workbook accessed; no dependencies or infrastructure added.
- Fresh dependency downloads and local macOS validation were not performed.

Merge confirmed on GitHub after user review:
- [PR #25](https://github.com/AICloudDataPulse/ai-system-of-record/pull/25).
- Merge commit: `3f86f791f487e9ca68eaf5377858758554b41dd5`.
- Merged tree: `844b6c2a32cb37b88b8867b2a3cb4977011b2504`, matching the tested implementation.
- User-reported review and merge do not establish local macOS test or synchronization results.

**Milestone 18 — Completed and merged**

Added `examples/followup_response.py`, runnable from the repository root with
`python -m examples.followup_response`. It creates a temporary workbook with
fictional contacts and prints named JSON responses for exact-date, due-through,
empty-result, and invalid-date scenarios. Fixed dates make results repeatable.

The example restores the prior NETWORKING_WORKBOOK value, including empty or
absent configuration, and removes its temporary directory on success or a
Python exception. Queries use the existing response wrapper and leave the
synthetic workbook unchanged. Only fixture creation writes a workbook.
The README documents the command and expected outcomes. Application behavior,
dependencies, and infrastructure are unchanged.

Validation in the execution environment:
- Existing 70-test baseline passed before changes.
- The example ran successfully with all four expected responses.
- Focused checks verified JSON output, unchanged fixture bytes, configuration
  restoration for absent/empty/set values, and cleanup on both success and an
  injected unexpected exception. Unexpected errors propagate without partial output.
- All 70 existing tests passed after the change with ResourceWarning enabled
  and no warnings.
- No personal workbook was accessed.

Merge and local validation:

- [PR #27](https://github.com/AICloudDataPulse/ai-system-of-record/pull/27) is merged.
- Merge commit: `34eb35c8e3b541f5705c1fe670767052b3de0867`.
- Merged tree: `e89a3bf5f84d3ceb3f7736008f2e91981d3096ea`, matching the tested implementation.
- The user ran `python -m examples.followup_response` locally on macOS after
  reporting review and merge. Shared output confirms exact-date total 1,
  due-through total 2, empty-result total 0, and INVALID_INPUT for the invalid date.
- The local output confirms the example results. It does not independently
  verify cleanup, configuration restoration, or a local run of the full test
  suite; those checks passed in the execution environment.

**Milestone 19 — Completed and merged**

Added `.github/workflows/python-validation.yml` for pull requests targeting
`main` and pushes to `main`. One Ubuntu 24.04 job sets up Python 3.12,
installs existing pinned requirements, runs the full unittest suite, and
runs the synthetic response example. Resource warnings are visible in logs.
The example is a smoke check; the tests assert the response contract.

The workflow uses contents: read, disables persistent checkout credentials,
pins actions to full commit SHAs, and has a ten-minute timeout. No custom
secrets, personal workbook data, deployment, or branch-protection changes
are included. README.md documents the check and its limits.

The user agreed to this narrowly scoped CI addition. The previous restriction
on additional infrastructure now permits this GitHub-hosted validation workflow;
MCP, agents, deployment, and other infrastructure remain outside this increment.

Validation:
- The 70-test baseline passed before changes with resource warnings enabled.
- Workflow commands and YAML structure were checked in the execution environment.
- All 70 tests and the synthetic example passed in the execution environment.
- GitHub action release tags were resolved to commits and their action metadata
  reviewed before pinning.
- [PR validation run](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/43663527962)
  completed successfully for feature commit `44fe87dc09ddd6e7eb79dc60fecae5ff544215d7`.
- The user reviewed and merged [PR #29](https://github.com/AICloudDataPulse/ai-system-of-record/pull/29).
  GitHub confirmed merge commit `a2d537937be3b867650cfd5809b4615462dc39ae`.
- [Push-to-main validation run](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/43663879601)
  completed successfully for that merge commit.
- Hosted validation covered dependency installation, the unittest suite, and
  the synthetic example. Local macOS execution of the full suite remains
  unconfirmed; hosted results are recorded separately.

**Milestone 20 — Completed and merged**

Added `handle_followup_request(request)` in networking/followups.py.
The handler accepts a dictionary with required date and optional include_earlier.
Missing date, unknown fields, and non-dictionaries return a fixed INVALID_INPUT
response. Existing response-wrapper validation rejects invalid field types and
dates before configuration lookup or workbook access. No coercion is introduced.

The existing response format, error behavior, CLI, workbook configuration, and
read-only query remain unchanged. Requests are not mutated and unexpected
exceptions propagate. No JSON parser, dependencies, AI provider, transport,
or additional infrastructure are added.

Validation:
- The original 70-test baseline passed with resource warnings enabled.
- Five new tests passed, covering shape/field validation, default and explicit
  modes, delegation, unchanged inputs, real synthetic workbook results and
  preservation, no console I/O, configuration failure, and unexpected errors.
- All 75 tests passed with resource warnings enabled and no warnings in the
  execution environment. The existing synthetic example also ran successfully.
- [PR validation run](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/43665556127)
  completed successfully for feature commit `e913f5d68e57372cd2da2068632c7e5cd460cdab`.
- The user reviewed and merged [PR #31](https://github.com/AICloudDataPulse/ai-system-of-record/pull/31).
  GitHub confirmed merge commit `763a80a1b9442473bfd9f03557bd07552c568823`.
- [Post-merge validation run](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/43665652652)
  completed successfully for that merge commit, including the 75-test suite
  and synthetic example.
- No personal workbook accessed. Local macOS validation of this increment
  remains unconfirmed.

**Milestone 21 — Completed and merged**

The synthetic example now passes request dictionaries to `handle_followup_request()`.
The exact-date request supplies only `date`. The due-through request also sets
`include_earlier` to `True`. The README describes both forms.

All 75 tests passed before and after the change with resource warnings enabled.
The parsed JSON matched the baseline for all four scenarios, including the
contact records and the invalid-date error. The exact-date, due-through, and
empty queries returned 1, 2, and 0 contacts respectively. The invalid date
returned `INVALID_INPUT`.

- The preceding Milestone 20 status update merged through [PR #32](https://github.com/AICloudDataPulse/ai-system-of-record/pull/32), and its [post-merge CI run](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/43666169132) passed.
- The developer reviewed and merged [PR #33](https://github.com/AICloudDataPulse/ai-system-of-record/pull/33) at commit `14e0356aa2b7d6d11d609744e3805b32778821b9`.
- Both the [PR validation run](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44209174357) and the [post-merge run on main](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44209333503) passed the test suite and ran the example.

**Milestone 22 — Completed and merged**

Added `handle_followup_json()` and a README example for callers with serialized
requests. Workbook selection still comes from `NETWORKING_WORKBOOK`.

The 75-test baseline passed before implementation. All 78 tests passed with
resource warnings enabled after the change. The synthetic workbook tests
compared the two request interfaces for exact-date, due-through, and empty
results. Additional cases covered malformed JSON, duplicate keys, errors before
workbook access, and propagation of unexpected handler errors. The existing
four-scenario dictionary example also passed.

[PR #35](https://github.com/AICloudDataPulse/ai-system-of-record/pull/35) merged into
`main` at `663c94183af0afda87b878728ea6f3caba661fde`.
Both [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44211447562)
and [post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44211809437) passed.

**Milestone 23 — Completed and merged**

Added a provider-neutral tool description and input schema for `get_followups`.
The README shows how “on” a date maps to an exact match and “through” a date
includes earlier follow-ups. Workbook access and validation use the existing
Python handlers. The shell pipe proposal was deferred pending a caller that needs it.

The 78-test baseline passed before the change. All 79 tests passed afterward
with resource warnings enabled, and the synthetic example produced the four
expected responses. [PR #37](https://github.com/AICloudDataPulse/ai-system-of-record/pull/37)
merged into `main` at `6a8408c40e3c7c032004379821f5d4f2712dfbda`.
Both [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44213115167)
and [post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44214176674) passed.

**Milestone 24 — Completed and merged**

Implemented local dispatch of a simulated `get_followups` tool call in
`networking/followups.py`. The README shows how to pass the name and serialized
arguments. The caller receives the existing JSON handler’s response, including
`INVALID_INPUT` for invalid arguments. Unknown tool names receive a fixed error.

The 79-test baseline passed before the change. All 81 tests passed afterward
with resource warnings enabled. Synthetic workbook tests exercised exact-date,
due-through, and empty results through the dispatcher and checked workbook
preservation. Focused tests covered invalid arguments and rejection of unknown
names before delegation. The four-scenario synthetic example also passed.

[PR #39](https://github.com/AICloudDataPulse/ai-system-of-record/pull/39) merged into
`main` at `ff6fc65f96510371b0e27b5999feb706839572dc`.
Both [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44215453330)
and [post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44215676881) passed.

**Milestone 25 — First live LLM tool call, verified on macOS**

The developer ran `python -m examples.live_followups --model gpt-4.1-mini`
on their Mac with a locally configured `OPENAI_API_KEY`. Each question went
to the OpenAI Responses API with automatic tool selection. The model selected
`get_followups` for both questions. The dispatcher validated the arguments
through the existing handler and queried the temporary fictional workbook.
The terminal output confirmed the following results.

| Live prompt | Query date | Returned mode | Contacts returned |
| --- | --- | --- | --- |
| Who is due on November 14, 2026? | 2026-11-14 | `exact` | Alex Example (1) |
| Who is due through November 14, 2026? | 2026-11-14 | `due_through` | Alex Example and Sam Sample (2) |

Sam’s November 13 due date explains the extra contact in the second query.
The example printed both results locally. The live API requests used the
developer’s API project independently of the ChatGPT conversation.

**Automated validation.** All 84 tests passed in the development environment.
The API tests use simulated responses. GitHub Actions ran the suite and the
offline synthetic example on [PR #41](https://github.com/AICloudDataPulse/ai-system-of-record/pull/41)
and after its merge at `683cc04acbcaecbb7b55d7813d5744344e176a93`.
[PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44218983440)
and [post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/44219157909) both passed.
The two live results above come from the developer’s separate macOS run.

**Milestone 26 — Custom follow-up question verified on macOS**

[PR #43](https://github.com/AICloudDataPulse/ai-system-of-record/pull/43) added the optional `--question`
argument and merged into `main` at `6338b2b`.

**Automated validation.** All 86 offline tests and the synthetic example
passed in [post-merge CI](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/45891058585).
The new tests exercised a custom question through local dispatch using a
simulated API response and checked that a blank question fails before any request.

**Live validation.** On macOS, the developer asked `gpt-4.1-mini`,
“Who was due by November 14, 2026, including earlier dates?” The resulting
read-only query used `due_through` with a cutoff of `2026-11-14`. Python
returned Alex Example (due November 14) and Sam Sample (due November 13)
from the fictional workbook, for a total of two contacts.

**Milestone 27 — Rejected tool calls in the custom-question example**

[PR #45](https://github.com/AICloudDataPulse/ai-system-of-record/pull/45) added one offline test with two simulated model responses.
An unknown tool produces `UNKNOWN_TOOL`. A `get_followups` call with an extra
`workbook_path` argument produces `INVALID_INPUT`. In both cases the test exercises
the real dispatcher and verifies that the workbook reader is never called, stdout
is empty, and the original `NETWORKING_WORKBOOK` value is restored.

All 87 tests passed in the development execution environment. The synthetic example
returned one exact-date contact, two due-through contacts, zero matches, and an
invalid-date error. [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46166418973) and
[post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46166769886) passed. The merge commit
on `main` is `1d2e8e1d33d4edfde5cc27f9d82cf90c92fd6809`.
Separate macOS validation of this milestone is pending confirmation.

**Milestone 28 — Date guidance when the model requests no lookup**

When a completed model response contains zero function calls, the live example reports:

> No lookup was requested. Try asking who is due on or through a specific date.

The custom-question test covers both empty output and a message-only response.
Each case checks the guidance and confirms that the workbook reader was never called.
A separate test verifies that multiple function calls still raise the existing error.

All 88 offline tests passed in the development environment, and the synthetic example
produced the four expected outcomes. GitHub Actions passed on the pull request and
after the merge into `main` at `56d9831`. Separate macOS validation is unconfirmed.
[PR #47](https://github.com/AICloudDataPulse/ai-system-of-record/pull/47) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46174969890) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46175068400)

**Milestone 29 — First live follow-up query against the configured personal workbook**

On macOS, with the project environment active and the API key and workbook path set locally, the developer compared these two commands:

```bash
python -m examples.live_followups --model gpt-4.1-mini --configured-workbook --question "Who is due through November 30, 2026?"
python -m networking.followups --date 2026-11-30 --due-through --json
```

The model selected `due_through` with cutoff `2026-11-30`. Both commands returned the same 12 records in the same order, including one earlier follow-up. Their field values matched after JSON decoding.

All 90 offline tests passed in the development environment. On a temporary workbook, both exact-date and due-through results matched the CLI, and the workbook bytes were preserved. The developer also asked “Who is due on November 30, 2026?” on macOS. The model selected `exact`. The live lookup and deterministic CLI returned the same 11 records in the same order. Only the due-through result included the November 27 follow-up. The feature merged at `22d481d`. [PR #49](https://github.com/AICloudDataPulse/ai-system-of-record/pull/49) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46177640875) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46177918107)

**Milestone 30 — Read-only rescheduling preview verified on macOS**

The command previews a proposed follow-up date in a temporary fictional workbook.
It matches the full contact name after trimming surrounding spaces and ignoring case.
Missing or ambiguous names produce an error. A unique match displays the current
and proposed dates.

The developer ran this command on macOS:

```bash
python -m examples.reschedule_preview --name "Alex Example" --date 2026-12-01
```

```text
Contact: Alex Example
Current due date: 2026-11-14
Proposed due date: 2026-12-01
```

All 94 offline tests passed in the development environment. The preview tests
compared workbook bytes before and after successful and rejected previews.
The feature merged into `main` at `cc4031b`, and post-merge CI passed.
[PR #52](https://github.com/AICloudDataPulse/ai-system-of-record/pull/52) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46180807401)

**Milestone 31 — Read-only preview on the configured workbook**

The `--configured-workbook` flag tells `examples.reschedule_preview` to read the
workbook selected by `NETWORKING_WORKBOOK`. The default command still uses fictional
contacts. Both modes run locally and display a proposed date without saving it.

The developer verified two cases on macOS with the configured workbook:

| Name supplied | Observed result |
| --- | --- |
| An unmatched placeholder | `No contact matches that name.` |
| A unique full name | Current due date `2026-11-30`, proposed due date `2026-12-01` |

All 97 offline tests passed in the development environment. CLI tests covered workbook
selection, configuration and access errors, ambiguous matches, and preservation of the
synthetic workbook bytes. The feature merged into `main` at `53cc538`.
[PR #54](https://github.com/AICloudDataPulse/ai-system-of-record/pull/54) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46211807605) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46212046909)

**Milestone 32 — Invalid stored due date in the rescheduling preview**

A regression test runs the configured-workbook preview against a temporary fictional
workbook. The matched contact has `TBD` in `Follow-up Due`, and the proposed date is
valid. The test verifies exit status 1, empty stdout, and the exact stderr message
`The contact's current due date is invalid.` The fixture compares the workbook bytes
before and after the command.

All 97 baseline tests and all 98 tests after the addition passed in the development
environment. The offline synthetic example produced its four expected results.
[PR #56](https://github.com/AICloudDataPulse/ai-system-of-record/pull/56) merged into `main` at `287f492`.
[PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46331032332) and
[post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46331309911) both passed.

**Milestone 33 — First confirmed write to a temporary fictional workbook**

The developer ran the following command on macOS with the project virtual environment active:

```bash
python -m examples.reschedule_apply --name "Alex Example" --date 2026-12-01
```

The preview showed Alex Example’s current due date as `2026-11-14` and proposed
`2026-12-01`. After the developer entered `yes`, the CLI reported
`Verified saved due date: 2026-12-01`. The example reopens the staged workbook to
verify the date before replacing the fictional original. Its temporary directory
holds both the workbook and its backup for the duration of the run.

All 103 offline tests passed in the development environment, and the synthetic
query example produced its four expected results. The new tests checked that
only the selected cell changed, that the backup matched the original bytes,
and that cancellation, invalid input, backup failure, and save failure preserved
the original. [PR #58](https://github.com/AICloudDataPulse/ai-system-of-record/pull/58) merged into `main` at `a970f78`.
[PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46332703787) and
[post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/46332994394) both passed.

**Milestone 34 — Reject a staged workbook with the wrong due date**

A regression test confirms a reschedule, then stages a readable fictional workbook
containing the contact’s old due date. The verifier reopens it and raises
`The saved due date failed verification.` The test checks that the command stops
before attempting replacement, preserves the original and backup byte-for-byte,
and omits the success message.

All 104 offline tests passed in the development environment. The synthetic example
returned one exact-date match, two due-through matches, zero matches, and an
invalid-date error. The test merged into `main` at `e3b296c`. Both GitHub Actions
runs passed.
[PR #60](https://github.com/AICloudDataPulse/ai-system-of-record/pull/60) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47544594898) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47544749201)

**Milestone 35 — Preserve the original and backup when replacement fails**

A regression test runs the apply CLI with a temporary fictional workbook and confirms
the proposed date. After the staged date passes verification, the test simulates a
`PermissionError` on the single attempt to replace the original. It checks that the
CLI exits with status 1, writes the expected error to stderr, omits the success
message, and preserves the original and backup byte-for-byte.

All 105 offline tests passed in the implementation workspace. The synthetic example
returned one exact-date match, two due-through matches, an empty result, and the
expected invalid-date error. PR #62 merged into `main` at `0b2839d`. Both GitHub
Actions runs passed. A separate macOS run of the 105-test suite is unconfirmed.
[PR #62](https://github.com/AICloudDataPulse/ai-system-of-record/pull/62) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47702690639) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47702903338)

**Milestone 36 — Detect a due date changed during confirmation**

After the user enters `yes`, the fictional apply command looks up the contact again.
If the due date differs from the preview, the CLI exits with status 1 and asks the
user to rerun the preview. It preserves the intervening edit and creates neither a
backup nor a staged workbook. If the date still matches, the command uses the
refreshed row and column for the update.

The regression test edited the workbook during the confirmation prompt. It failed
against the previous implementation and passed with the recheck. All 106 offline
tests passed in the implementation workspace, and the synthetic example returned its
four expected results. The developer reported completing local validation on macOS.
PR #64 merged into `main` at `001a4e1`. Both GitHub Actions runs passed.
[PR #64](https://github.com/AICloudDataPulse/ai-system-of-record/pull/64) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47704225305) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47704412040)

**Milestone 37 — Reschedule the selected contact after worksheet rows move**

A regression test swaps Alex Example’s and Sam Sample’s rows in the fictional
workbook while the confirmation prompt is open. After confirmation, it reopens
the saved workbook and checks the dates by contact name. Alex received the
proposed date, and Sam retained his original date. The test also caught a
simulated regression that reused Alex’s row number from the preview.

All 107 offline tests passed in the implementation workspace, and the synthetic
example returned its four expected results. The developer reported testing
locally on macOS after the merge. PR #66 merged into `main` at `e87c221`.
Both GitHub Actions runs passed.
[PR #66](https://github.com/AICloudDataPulse/ai-system-of-record/pull/66) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47706952742) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47707064654)

**Milestone 38 — Skip a reschedule when the due date already matches**

The fictional apply command displays the preview and compares the current and
proposed dates. When they match, it reports the existing date and exits
successfully before prompting for confirmation. The regression test verifies
the message, byte-for-byte preservation of the workbook, and the absence of
backup and staged files.

All 108 offline tests passed in the implementation workspace, and the synthetic
example returned its four expected results. The developer reported testing
locally on macOS after the merge. PR #68 merged into `main` at `348daec`.
Both GitHub Actions runs passed.
[PR #68](https://github.com/AICloudDataPulse/ai-system-of-record/pull/68) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47709287436) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47709420077)

**Milestone 39 — Preserve an existing reschedule backup**

After confirmation and the due-date recheck, the fictional apply command opens
the backup for exclusive creation. If the backup already exists, the CLI exits
with status 1 before staging the update. The regression test checks the conflict
message and verifies that both the workbook and the earlier backup retain their
original bytes. If copying into a newly created backup fails, the CLI removes
the incomplete copy.

All 109 offline tests passed in the implementation workspace, and the synthetic
example returned its four expected results. The developer reported testing
locally on macOS after the merge. PR #70 merged into `main` at `672715b`.
Both GitHub Actions runs passed.
[PR #70](https://github.com/AICloudDataPulse/ai-system-of-record/pull/70) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47710395273) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/47710524967)

**Milestone 40 — Handle a corrupt staged workbook**

If reopening the staged fictional workbook raises `BadZipFile` or
`InvalidFileException`, the CLI exits with status 1 and reports
“The staged workbook could not be verified. Reschedule cancelled.”
The regression test reproduced an uncaught `BadZipFile` before the fix.
It now verifies the error message and exit status, confirms that replacement
is never attempted and no success message appears, and checks that the
original and backup remain byte-for-byte unchanged.

All 110 offline tests passed in the implementation workspace, and the synthetic
example returned its four expected results. The developer reported testing
locally after the merge. PR #72 merged into `main` at `b809442`.
Both GitHub Actions runs passed.
[PR #72](https://github.com/AICloudDataPulse/ai-system-of-record/pull/72) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49012027631) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49012511325)

**Milestone 41 — Preserve an existing staged workbook**

After creating the backup, the fictional rescheduling command opens the
`.pending.xlsx` file for exclusive creation and passes the open stream to
`openpyxl`. If the file already exists, the CLI exits with status 1 and reports
“A staged workbook already exists. Reschedule cancelled.”

The regression test failed before the fix. It now verifies that the original
and existing staged file retain their bytes, the new backup matches the
original, and the command skips replacement and the success message.

All 111 offline tests passed in the implementation workspace. The synthetic
example returned its four expected results. The developer reported testing
locally after the merge. PR #74 merged into `main` at `c8d9117`.
Both GitHub Actions runs passed.
[PR #74](https://github.com/AICloudDataPulse/ai-system-of-record/pull/74) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49014428668) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49015925984)

**Milestone 42 — Detect workbook edits before replacement**

After verifying the staged date, the command reads the backup and original
workbook into memory. If their bytes differ, the CLI exits with status 1
and reports “The workbook changed. Run the preview again.”

The regression test changes Sam Sample’s next action while verifying Alex
Example’s reschedule. It failed before the fix. It now confirms that the
command skips replacement, preserves Sam’s edit and the original backup,
and omits the success message.

All 112 offline tests passed in the implementation workspace. The synthetic
example returned its four expected results. The developer reported testing
locally after the merge. PR #76 merged into `main` at `abe42b4`.
Both GitHub Actions runs passed.
[PR #76](https://github.com/AICloudDataPulse/ai-system-of-record/pull/76) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49017116036) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49017800096)

**Milestone 43 — Extract reusable rescheduling logic**

The preview and apply examples now share the rescheduling module. Three new
tests in `tests/test_reschedule.py` cover use of an explicit path without console
interaction or changes to a separately configured workbook, rejection of invalid
confirmation before workbook access, and an unchanged date with no writes.

All 115 offline tests passed in the implementation workspace. The synthetic
query example returned its four expected results. The apply CLI verified Alex
Example’s saved date of `2026-12-01` after confirmation. The developer reported
testing locally after the merge. PR #78 merged into `main` at `629d1d2`.
Both GitHub Actions runs passed.
[PR #78](https://github.com/AICloudDataPulse/ai-system-of-record/pull/78) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49023290483) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49024138238)

**Milestone 44 — Persistent fictional sandbox workbook**

Six tests in `tests/test_sandbox.py` cover persistence across processes, backup
protection, cancellation, default temporary mode, configuration errors, personal
workbook isolation and replacement of the sandbox during confirmation.

All 121 offline tests passed in the implementation workspace. The synthetic
query example returned its four expected results. Reopening both files in
Python confirmed Alex Example’s due date was `2026-12-01` in the sandbox and
`2026-11-14` in the backup. Sam Sample retained `2026-11-13` in both files.
The developer reported testing locally after the merge. PR #80 merged into
`main` at `13948dd`. Both GitHub Actions runs passed.
[PR #80](https://github.com/AICloudDataPulse/ai-system-of-record/pull/80) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49025822560) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49026245957)

**Milestone 45 — Numbered sandbox backups and recovery**

The two-update regression test reproduced the earlier backup conflict before
implementation. All 125 offline tests passed after the change, and the synthetic
query example returned its four expected results. Reopening the files in Python
confirmed Alex Example’s due date was `2026-11-14` in backup 1, `2026-12-01` in
backup 2 and its recovery copy, and `2026-12-02` in the active sandbox.
Sam Sample retained `2026-11-13` in all four files.

The developer reported testing locally after the merge. PR #82 merged into
`main` at `e56eaad`. Both GitHub Actions runs passed.
[PR #82](https://github.com/AICloudDataPulse/ai-system-of-record/pull/82) · [PR validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49037154301) · [Post-merge validation](https://github.com/AICloudDataPulse/ai-system-of-record/actions/runs/49037451512)

## 6. Next development tasks

1. Review this documentation status update and its CI result, then merge.
2. Confirm the documentation merge's push-to-main CI run succeeds.
3. Synchronize local `main` after the documentation merge.
4. Agree on the scope of proposed Milestone 46. Validate preservation of unrelated records, worksheets, formulas and formatting using a representative fictional workbook.

Complete and validate each increment before starting the next.
Keep personal workbook data and local configuration out of Git.

## 7. Longer-term roadmap

**Phase 1 — Deterministic data access**

Read Excel records and support queries.

**Phase 2 — Controlled updates**

Milestone 30 delivered the read-only preview on fictional data. Milestone 31 added opt-in previews against the configured workbook. Milestone 33 delivered a confirmed write with backup and saved-date verification on fictional data. Milestone 44 added a persistent fictional sandbox. Milestone 45 added numbered backups and recovery to a separate file. The configured personal workbook remains read-only.

**Phase 3 — AI integration**

Milestone 25 verified the first narrow operation with a live model and fictional
contacts. Milestone 26 extended the live example to a developer-supplied question.
Milestone 29 delivered opt-in read-only access to the locally configured workbook. The developer validated both query modes against the deterministic CLI on macOS.

**Phase 4 — MCP integration**

Expose selected operations through an MCP server, subject to appropriate security controls.

**Phase 5 — Governance**

Introduce audit trails, authorization boundaries, error recovery, and operational safeguards.

## 8. Engineering principles

- Take small, independently testable steps.
- Validate each milestone before proceeding.
- Separate data, configuration, and source code.
- Apply least privilege.
- Keep personal information out of public repositories.
- Avoid introducing AI where deterministic code is sufficient.
- Preserve Git configuration-management discipline.
- Include focused automated tests with changes to parsing, validation,
  configuration handling, and query behavior.
- Run the existing test suite before committing an increment.
- Use synthetic data and temporary workbooks for automated tests;
  never depend on personal workbook data or a developer-specific path.
- Supplement automated tests with manual checks of the user-facing
  script where appropriate.
- Record what was tested and distinguish verified results from
  pending checks.

## 9. Current stopping point

Milestones 1–45 are on protected `main`. The configured personal workbook supports both the deterministic CLI and an opt-in natural-language question. The local CLI also previews a proposed follow-up date for a uniquely matched contact. The apply CLI supports temporary and persistent fictional workbooks. Persistent sandbox tests cover successive updates and recovery from numbered backups. The apply tests cover a successful reschedule, a request for the existing due date, a due date changed during confirmation, contact rows swapped during confirmation, an existing backup, an existing staged workbook, a staged date mismatch, a corrupt staged workbook, an intervening edit to another contact, and a permission error during final replacement.

Review and merge this documentation update, then verify its post-merge CI
as described in section 6. The next increment is open for agreement.
