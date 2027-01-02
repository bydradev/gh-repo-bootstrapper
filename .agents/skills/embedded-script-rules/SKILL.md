---
name: embedded-script-rules
description: >-
  Rule inventory of the Python programs the templates embed: each if, while,
  conditional expression, and/or operand, return, continue and break, the
  mutation that switches it off, and the test that catches it or why none does.
---

# Embedded script rules (2027-01-02)

Do the tests of the Python the templates embed fail when one rule alone is
switched off? The two programs are the title check's `User-visible` line
(`templates/pr-title-check.yml`, "Check the user-visible line") and the
pyproject reader of the Python suite (`templates/test-python.yml`, "Install
dependencies"). Their tests are `tests/test_user_visible_line.py` and
`tests/test_configure_repo.py` (`PythonToolInstallTests`).

[`inventory.md`](inventory.md) lists every rule, the mutation that switched
it off, and the test that catches it, or the reason none does. Line numbers
are relative to the embedded Python programs.

## What counts as a rule

Each `if`, `while` and conditional expression; each operand of an `and` or
`or` chain in such a condition; and each `return`, `continue` and `break`.
A rule's mutation is the value that makes it decide nothing:

| Rule | Mutation |
| --- | --- |
| `if` or conditional expression test | `True` |
| `while` test | `False` |
| `and` operand | `True` |
| `or` operand | `False` |
| `return`, `continue`, `break` | `pass` |

## How it was checked

A throwaway harness outside the repository extracts each heredoc with
`yaml`, enumerates its rules with `ast`, and splices one mutation at a time
into the original source text (no reformatting: with no mutation the text is
byte-identical, which was the control). A mutated assignment expression
keeps the assignment and substitutes the new condition value. The harness
then runs the program's tests and records the first test that fails. A kill
is a failing suite. A suite that never ends counts as a time limit, like
the reference inventory of
gh-agent-kit (its `docs/reports/2026-11-26-rule-inventory.md`).

The 17 tests added for previously surviving title-check rules are in
`tests/test_user_visible_line.py`; each fails on its rule's mutant and
passes on the template. A row marked `(added)` is caught by one of them, and
one marked `(companion file)` by an existing test in
`tests/test_squash_co_author_block.py`.

A rule that only changes a message is *not a rule* when the mutation changes
only words in an error message (an article, a plural, an alternative tail)
and leaves both the check's decision and the facts it names (the type, the
line, the version) unchanged. A mutation that changes the named cause or the
decision is a rule and got a test, such as the `!` with no subject naming
the title's type instead of a breaking change (#50), or a lost entry being
listed at all (#99).

The title check ran as `pytest tests/test_user_visible_line.py::UserVisibleLineTests`;
the structural tests of the same file were excluded, since they compare the
template with `.github/workflows/pr-title-check.yml` and would fail for every
mutation. The companion `tests/test_squash_co_author_block.py` was run
separately (its structural test deselected) against the rules it catches.
For the 2027-01-02 title-check refresh, the Bash workflow tests established
the baseline. The mutation harness passed the title-check and companion behavior tests, then ran
both test classes against each mutant in-process with the same JSON event
payload and captured output.
The pyproject reader ran as `pytest tests/test_configure_repo.py
-k PythonToolInstall` under bash 5 (in a `python:3.13-slim` container), because
`test_installs_the_dependency_set_the_project_declares` skips on the bash 3.2
macOS ships.

## In short

- **Title check, 246 rules:** 222 are caught by a test. The 24 left:
  - 7 Untested: the existing note checks cover the cases in the suite before
    the added comparison can distinguish the mutation.
  - 6 Equivalent: switching the rule off changes nothing the code can do.
  - 4 Not a rule: only a message's wording changes.
  - 7 Not a rule: only which of two errors is reported changes; both fail.
- **Pyproject reader, 40 rules:** 37 are caught by a test and 2 by a time
  limit (the suite never ends). The 1 left is Equivalent.

## Keeping it current

Re-run the inventory when either embedded program changes: extract it
again, mutate each rule, and update `inventory.md` and the counts above.
The harness is deliberately not committed; it is a few hundred lines of
`ast` and `yaml` (PyYAML, already a development dependency) around the two
test commands named here.
