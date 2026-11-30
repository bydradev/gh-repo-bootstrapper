"""Layout of the --check report."""

import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import bootstrap


def _render(repo_type):
    return bootstrap.generate_files(
        {"name": "sample", "repo_type": repo_type, "postgres": False, "scheme": "App",
         "screenshots": False, "actions_minutes_rules": False}
    )


def _git(repo: Path, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=env)


class CheckReportColumnTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        _git(self.repo, "init", "-q")

    def _report_rows(self, report):
        output = io.StringIO()
        cfg = {"repo_type": "simple", "actions_minutes_rules": False}
        with contextlib.redirect_stdout(output):
            bootstrap.print_repository_report(self.repo, cfg, report)
        # File rows and warnings are indented two spaces. Omit the notices.
        return [line for line in output.getvalue().splitlines()
                if line.startswith("  ") and not line.startswith(("   ", "  notice:"))]

    def test_every_path_starts_in_the_same_column(self):
        # A nextjs repository checked as simple prints other-type rows, and an
        # edited template skill prints local-modified: the two longest states.
        bootstrap.adopt_repository(self.repo, _render("nextjs"))
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "adopt")
        with (self.repo / ".agents/skills/pull-requests/SKILL.md").open("a") as skill:
            skill.write("Edited.\n")
        report = bootstrap.compare_repository(self.repo, _render("simple"))
        rows = self._report_rows(report)
        statuses = {line.split()[0] for line in rows}
        self.assertLessEqual({"other-type", "local-modified", "same", "differs"}, statuses)
        column = 2 + bootstrap.REPORT_STATUS_WIDTH + 1
        for line in rows:
            with self.subTest(line):
                status, rel = line.split()[:2]
                self.assertEqual(line.index(rel, len(status) + 2), column)
                self.assertEqual(line[2:column].rstrip(), status)

    def test_exact_copies_warn_per_occurrence_without_causing_drift(self):
        files = _render("simple")
        bootstrap.adopt_repository(self.repo, files)
        minutes = "#" + bootstrap._load("AGENTS-actions-minutes.md")
        authorization = bootstrap._load("AGENTS-upfront-authorization.md")
        minutes = minutes.replace("### Actions minutes", "###  Actions  minutes", 1)
        rewrapped = " ".join(authorization.split()) + "\n"
        owned = (
            "\n### Stop and ask\n\n" + authorization + "\n" + rewrapped + "\n"
            + minutes + "\n<!-- work-tracking:start -->\n### Other instructions\n\nKeep this.\n"
        )
        with (self.repo / "AGENTS.md").open("a") as hub:
            hub.write(owned)
        report = bootstrap.compare_repository(self.repo, files)
        rows = self._report_rows(report)
        self.assertEqual(report["AGENTS.md"], ("same", None))
        self.assertEqual(sum("exact copy of the up-front authorization paragraph" in row for row in rows), 2)
        minutes_row, = [row for row in rows if "exact copy of ### Actions minutes" in row]
        self.assertIn("Omit --no-actions-minutes-rules to add the generated section", minutes_row)

    def test_authorization_warning_respects_markdown_paragraph_boundaries(self):
        files = _render("simple")
        bootstrap.adopt_repository(self.repo, files)
        hub = self.repo / "AGENTS.md"
        generated = hub.read_text()
        authorization = bootstrap._load("AGENTS-upfront-authorization.md")
        first, rest = authorization.split("\n", 1)
        cases = {
            "immediate bullet": (authorization + "- Keep the existing local rule.\n", True),
            "immediate ordered item": (authorization + "1. Keep the existing local rule.\n", True),
            "indented continuation": (first + "\n    " + rest, True),
            "indented local addition": (authorization + "    Follow the project-specific rule too.\n", False),
            "non-interrupting number": (authorization + "2. Keep the existing local rule.\n", False),
            "empty item": (authorization + "*\n", False),
            "list-item continuation": ("- Existing local rule.\n" + authorization, False),
            "immediate blockquote": (authorization + "> Existing project note.\n", True),
            "blockquote continuation": ("> Existing project note.\n" + authorization, False),
            "immediate asterisk break": (authorization + "***\n", True),
            "immediate underscore break": (authorization + "___\n", True),
            "immediate spaced dash break": (authorization + "- - -\n", True),
            "immediate dash underline": (authorization + "---\n", False),
            "immediate equals underline": (authorization + "===\n", False),
            "after a thematic break": ("***\n" + authorization, True),
            "after a standalone dash break": ("---\n" + authorization, True),
            "after a setext heading": ("Local title\n---\n" + authorization, True),
        }
        for label, (owned, warns) in cases.items():
            with self.subTest(label=label):
                hub.write_text(generated + "\n" + owned)
                rows = self._report_rows(bootstrap.compare_repository(self.repo, files))
                count = sum("exact copy of the up-front authorization paragraph" in row for row in rows)
                self.assertEqual(count, int(warns))

    def test_edited_guidance_and_code_examples_do_not_warn(self):
        files = _render("simple")
        bootstrap.adopt_repository(self.repo, files)
        minutes = "#" + bootstrap._load("AGENTS-actions-minutes.md")
        authorization = bootstrap._load("AGENTS-upfront-authorization.md")
        owned = (
            "\n```markdown\n" + authorization + "\n" + minutes + "```\n\n"
            + "<!--\n\n" + minutes + "\n```\n\n" + authorization + "\n-->\n\n"
            + "".join("    " + line for line in authorization.splitlines(keepends=True))
            + "\n" + authorization.replace("when the checks pass", "after CI", 1) + "\n"
            + minutes.replace("This narrows", "Our additional rule narrows", 1) + "\n"
            + minutes.replace("starts billed workflow runs.\n", "starts billed workflow runs.\n"
                              "\n<!-- project-owned update -->\n", 1)
        )
        with (self.repo / "AGENTS.md").open("a") as hub:
            hub.write(owned)
        rows = self._report_rows(bootstrap.compare_repository(self.repo, files))
        self.assertFalse(any("exact copy" in row for row in rows))

    def test_width_fits_every_file_state(self):
        # Every state the report prints for a file, as the README lists them.
        states = ("same", "stale", "local-modified", "missing", "shadowed", "ignored",
                  "dangling", "orphaned", "other-type", "differs", "symlink",
                  "unreadable", "own")
        self.assertEqual(bootstrap.REPORT_STATUS_WIDTH, max(map(len, states)))
        rows = self._report_rows({f"path/{state}": (state, None) for state in states})
        self.assertEqual({line.index("path/") for line in rows}, {2 + bootstrap.REPORT_STATUS_WIDTH + 1})


if __name__ == "__main__":
    unittest.main()
