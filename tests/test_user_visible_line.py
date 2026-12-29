"""The title check's user-visible step, run as GitHub runs it."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

import bootstrap
import validate_templates

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "pr-title-check.yml"


def _script(text):
    job = yaml.safe_load(text)["jobs"]["validate-title"]
    return next(step["run"] for step in job["steps"] if step.get("name") == validate_templates.USER_VISIBLE_STEP)


# Each releasable case here was checked against release-please 17.6.0's own
# parseConventionalCommits and DefaultChangelogNotes and each <details>
# case against its PullRequestBody on 2026-10-18 or 2026-10-19.
# Recovery and Release-As were checked against the pinned v5.0.4 action,
# bundling Release Please 17.13.1, on 2026-12-29.
@unittest.skipUnless(shutil.which("bash") and shutil.which("python3"), "needs bash and python3")
class UserVisibleLineTests(unittest.TestCase):
    SCRIPT = _script(TEMPLATE.read_text())

    def _run(self, title, body):
        # GitHub's default shell for a run step on Linux; the runner writes
        # the event file outside the workspace.
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as runner:
            event = Path(runner) / "event.json"
            event.write_text(json.dumps({"pull_request": {"title": title, "body": body}}), encoding="utf-8")
            result = subprocess.run(
                ["bash", "--noprofile", "--norc", "-eo", "pipefail", "-c", self.SCRIPT],
                env={"PATH": os.environ["PATH"], "GITHUB_EVENT_PATH": str(event)},
                cwd=tmp, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(os.listdir(tmp), [], "the script must not write files")
        return result.returncode, result.stdout + result.stderr

    def assertPasses(self, title, body):
        code, out = self._run(title, body)
        self.assertEqual(code, 0, out)
        self.assertNotIn("::error", out)

    def assertFails(self, title, body, needle):
        code, out = self._run(title, body)
        self.assertNotEqual(code, 0, out)
        self.assertIn("::error title=User-visible line::", out)
        self.assertIn(needle, out)

    def assertReleases(self, title, body, reason):
        self.assertFails(title, body + "\n\nUser-visible: no", f"because {reason}.")
        self.assertPasses(title, body + "\n\nUser-visible: yes")

    def assertFooterRelease(self, title, body, reason):
        # Release Please releases this only through a trailing footer, which
        # GitHub's co-author block after the body ends, so either answer
        # fails; in an override, which no block follows, it releases.
        for answer in ("yes", "no"):
            self.assertFails(title, f"{body}\n\nUser-visible: {answer}",
                             f"because {reason}, which it reads as a footer only while it ends the squash commit")
        override = f"BEGIN_COMMIT_OVERRIDE\n{title}\n\n{body}\nEND_COMMIT_OVERRIDE"
        self.assertReleases(title, override, reason.replace("the body", "the commit override"))

    def assertBlockRelease(self, title, body, reason):
        # Release Please does not release this as the body stands, but
        # GitHub's co-author block after the body makes it a breaking change
        # (release-please 17.6.0, checked 2026-10-22), so either answer
        # fails; in an override, which no block follows, it does not release.
        for answer in ("yes", "no"):
            self.assertFails(title, f"{body}\n\nUser-visible: {answer}",
                             f"because {reason} only once GitHub's default squash commit adds")
        self.assertDoesNotRelease(title, f"BEGIN_COMMIT_OVERRIDE\n{title}\n\n{body}\nEND_COMMIT_OVERRIDE")

    def assertDoesNotRelease(self, title, body):
        self.assertPasses(title, body + "\n\nUser-visible: no")
        self.assertFails(title, body + "\n\nUser-visible: yes", "will not release this change")

    def test_a_pull_request_with_no_description_is_asked_for_the_line(self):
        # GitHub sends a null body when the description is empty.
        code, out = self._run("fix: x", None)
        self.assertNotEqual(code, 0, out)
        self.assertIn("::error title=User-visible line::", out)

    def test_an_answer_that_agrees_with_the_title_type_passes(self):
        for title in ("feat: add a flag", "fix(cli): stop crashing", "perf: cache renders", "revert: drop the flag"):
            self.assertPasses(title, "Prose.\n\nUser-visible: yes\n")
        for title in ("docs: fix a typo", "chore: tidy", "refactor(core): split a module",
                      "test: cover x", "build: bump a tool", "ci: cache"):
            self.assertPasses(title, "Prose.\n\nUser-visible: no\n")

    def test_an_answer_that_disagrees_with_the_title_type_fails(self):
        self.assertFails("chore: tidy", "User-visible: yes", "neither the title nor the body")
        self.assertFails("docs: fix a typo", "User-visible: yes", "retitle it feat, fix, perf or revert")
        self.assertFails("fix: stop crashing", "User-visible: no", "because the title type is fix")

    def test_a_breaking_change_releases_whatever_its_type(self):
        self.assertReleases("chore!: drop the old flag", "Prose.", "the title marks a breaking change")
        self.assertReleases("refactor(api)!: rename", "", "the title marks a breaking change")
        note = "the body has a breaking-change note"
        self.assertReleases("docs: x", "Prose.\n\nBREAKING CHANGE: the flag is gone\n\nMore prose.", note)
        self.assertReleases("docs: x", "Prose.\n\nBREAKING CHANGE:\n- the flag is gone", note)
        self.assertFooterRelease("docs: x", "Prose.\n\nBREAKING CHANGE #12", note)
        # Release Please finds this token anywhere in the body, quoted or not.
        self.assertReleases("docs: x", "The `BREAKING-CHANGE:` token is accepted.", note)
        self.assertReleases("docs: x", "Prose.\n\n    BREAKING-CHANGE: indented\n\nMore.", note)
        self.assertDoesNotRelease("docs: x", "Prose about a BREAKING CHANGE: inline.")
        # A footer note is its value or its last continuation line, and the
        # last marker's note replaces the earlier ones.
        self.assertReleases("docs: x", "Prose.\n\nBREAKING CHANGE:\n  the flag is gone", note)
        for body in ("Prose.\n\nBREAKING-CHANGES: none", "Prose.\n\nBREAKING CHANGES: none"):
            with self.subTest(body=body):
                self.assertDoesNotRelease("docs: x", body)
        # These give no note as the body stands, but GitHub's co-author
        # block after the body gives each one.
        for body in (
            "Prose.\n\nBREAKING CHANGE:",
            "Prose.\n\nBREAKING CHANGE:\nRefs: #1",
            "Prose.\n\nBREAKING-CHANGE:",
            "Prose.\n\nBREAKING-CHANGE:\nRefs: #1",
            "Prose.\nBREAKING CHANGE: the flag is gone\n\nRefs: #1\nBREAKING CHANGE:",
            "Prose.\n\nRefs: the BREAKING-CHANGE: token",
            "Prose ending BREAKING-CHANGE:",
            "Prose.\n\nBREAKING CHANGE: the flag is gone\n   \nRefs: #1",
        ):
            with self.subTest(body=body):
                self.assertBlockRelease("docs: x", body, note)
        self.assertFooterRelease("docs: x", "Prose.\n\nci!: drop a job", "the body has a commit marked breaking")
        # Under a released title the same bare markers pass as the body
        # stands but make the release a breaking one after the block, so
        # either answer fails there too (#240).
        for body in ("Prose.\n\nBREAKING CHANGE:", "Prose.\n\nBREAKING-CHANGE:\nRefs: #1"):
            for answer in ("yes", "no"):
                with self.subTest(body=body, answer=answer):
                    self.assertFails("fix: thing", f"{body}\n\nUser-visible: {answer}",
                                     "reads this change as breaking only once")
        # With no subject, only a type of word characters is breaking.
        for body in ("Prose.\n\nBEGIN_NESTED_COMMIT\ndocs!:\nEND_NESTED_COMMIT",
                     "Prose.\n\nBEGIN_NESTED_COMMIT\nre-ref!: y\nEND_NESTED_COMMIT"):
            with self.subTest(body=body):
                self.assertReleases("docs: x", body, "the body has a commit marked breaking")
        for body in ("Prose.\n\nBEGIN_NESTED_COMMIT\nre-ref!:\nEND_NESTED_COMMIT", "Prose.\n\nRe-ref!:",
                     "Prose.\n\nBEGIN_NESTED_COMMIT\nd\u00f6cs!:\nEND_NESTED_COMMIT"):
            with self.subTest(body=body):
                self.assertDoesNotRelease("docs: x", body)
        # An empty footer marker after the header replaces the subject's
        # note, which the preset then restores only for a word type.
        for body in ("Prose.\n\nRe-ref!: x\n  BREAKING CHANGE:",
                     "Prose.\n\nBEGIN_NESTED_COMMIT\nRe-ref!: x\n\nBREAKING CHANGE:\nEND_NESTED_COMMIT",
                     ("BEGIN_COMMIT_OVERRIDE\nre-ref(api)!: x\n\nBREAKING CHANGE: y\nBREAKING CHANGE:\n"
                      "END_COMMIT_OVERRIDE")):
            with self.subTest(body=body):
                self.assertDoesNotRelease("docs: x", body)
        self.assertFooterRelease("docs: x", "Prose.\n\nci!: x\n  BREAKING CHANGE:", "the body has a commit marked breaking")
        self.assertReleases("docs: x", "BEGIN_COMMIT_OVERRIDE\nre-ref!: x\n\nBREAKING CHANGE:\nBREAKING CHANGE: y\n"
                            "END_COMMIT_OVERRIDE", "the commit override has a commit marked breaking")
        # Release Please reads a footer and its continuation lines again as
        # a commit of their own.
        self.assertFooterRelease("docs: x", "Prose.\n\nExample:\n\n    BREAKING CHANGE: the --foo flag is gone", note)
        self.assertReleases("docs: x", "Prose.\n\nRefs: #1\n  the BREAKING-CHANGE: token", note)

    def test_extra_entries_count_where_release_please_reads_them(self):
        # A paragraph that opens with a lowercase standard type is a commit.
        self.assertReleases("docs: x", "Prose.\n\nfix: also stop crashing\n\nMore prose.", "the body has a fix entry")
        self.assertReleases("docs: x", "Prose.\n\nperf(cli): also y\ndetail", "the body has a perf entry")
        self.assertReleases("docs: x", "Prose.\n\n```\n\nfix: keep the key\n```\n\nMore.", "the body has a fix entry")
        # So is a trailing footer of a released type, in any case.
        self.assertFooterRelease("docs: x", "Prose.\n\nFix: also y", "the body has a fix entry")
        self.assertFooterRelease("docs: x", "Prose.\n\nfeature(cli): add a flag", "the body has a feature entry")
        self.assertFooterRelease("docs: x", "Note: this matters.\nFeat: y\n  continued", "the body has a feat entry")
        # Release Please reads each footer with its continuation lines, less
        # their indent, as a commit, unless it has no colon or such a line
        # makes the parser throw.
        self.assertFooterRelease("docs: x", "Prose.\n\nExample:\n\n    feat(api): add the endpoint",
                            "the body has a feat entry")
        # Elsewhere such lines are prose.
        for body in (
            "Prose.\n\nFix: also y\n\nMore prose.",
            "Prose.\n\nfeature: y\n\nMore prose.",
            "Prose.\nfix: no blank line before\n\nMore prose.",
            "Prose.\n\n```\nfix: keep the key\n```\n\nMore prose.",
            "Prose.\n\n  fix: indented\n\nchore: also\n\nstyle: too\n\nFixes: #12",
            "Prose.\n\n- fix: a bullet\n\n> fix: quoted",
            "Prose.\n\nFeat: y\n  continued\nnot a footer",
            "Prose.\n\nFix #12",
            "Prose.\n\nRefs #12\n  feat: y",
            "Prose.\n\nOutput:\n  fix: y\n\n  More output.",
        ):
            with self.subTest(body=body):
                self.assertDoesNotRelease("docs: x", body)
        # So is this, whose last line an override would strip.
        for answer in ("yes", "no"):
            self.assertFails("docs: x", f"Prose.\n\nBREAKING-CHANGE: x\n  feat: y\n   \n\nUser-visible: {answer}",
                             "because the body has a breaking-change note only once GitHub's default squash")
        # A footer with an empty scope is prose (a paragraph that opens with
        # one is a dropped entry, tested below); a "!" footer keeps the
        # footers together.
        self.assertDoesNotRelease("docs: x", "Prose.\n\nOther: x\nfix(): y")
        self.assertFooterRelease("docs: x", "Prose.\n\nFeat: y\n!: x", "the body has a feat entry")
        code, out = self._run("chore: x", "Prose.\n\nfeat(cli)!: y\n\nMore prose.\n\nUser-visible: yes")
        self.assertIn("will not release this change", out)

    def test_a_release_as_footer_releases(self):
        self.assertFooterRelease("chore: release 1.0.0", "Release-As: 1.0.0", "the body has a Release-As footer")
        self.assertFooterRelease("chore: release 1.0.0", "Prose.\n\nRelease-As: v1.0.0\nCo-Authored-By: A <a@b.c>",
                            "the body has a Release-As footer")
        self.assertDoesNotRelease("chore: release 1.0.0", "Release-As: 1.0.0\n\nThen prose.")
        # The version is the footer's value or its last continuation line.
        for body in ("Release-As #1.0.0", "Release-As:\n  1.0.0",
                     "Release-As: 1.0.0\nRelease-As: next", "Prose.\n\nExample:\n  Release-As: 2.0.0"):
            with self.subTest(body=body):
                self.assertFooterRelease("chore: release 1.0.0", body, "the body has a Release-As footer")
        # A Release-As paragraph that an extra entry follows ends the title's
        # own commit, which the co-author block after the entry cannot reach
        # (release-please 17.6.0 keeps the RELEASE AS note, checked 2026-10-22).
        self.assertReleases("chore: release 1.0.0", "Release-As: 2.0.0\n\nchore: y\n\nRelease-As: next",
                            "the body has a Release-As footer")
        self.assertDoesNotRelease("chore: release 1.0.0", "Release-As: 1.2.x\n\nThen prose.")

    def test_a_release_as_version_release_please_cannot_read_fails(self):
        # Release Please reads the first Release-As footer's version before
        # it writes the changelog, and stops with an error when it cannot.
        for body in ("Release-As: 1.2.x", "Release-As: next", "Release-As:", "Release-As: 1.0.0\n  then words",
                     "Release-As: next\nRelease-As: 1.0.0", "Prose.\n\nExample:\n  Release-As: next",
                     "Release-As: 1.0.0\nRefs: x\n  Release-As: next", "release-as: next"):
            for title, answer in (("chore: release 1.0.0", "yes"), ("docs: x", "no"), ("feat: x", "yes")):
                with self.subTest(body=body, title=title):
                    self.assertFails(title, f"{body}\n\nUser-visible: {answer}",
                                     "cannot read the version in the Release-As footer")

    def test_release_as_accepts_complete_semver(self):
        for version in ("0.0.0", "v1.2.3-RC.1+007.sha-ab", "1.2.3-01a.0+00", "1.2.3+007",
                        "9007199254740991.9007199254740991.9007199254740991",
                        "1.2.3-9007199254740993", "1.2.3+" + "a" * 250, "1.2.3\ufeff"):
            with self.subTest(version=version):
                body = f"BEGIN_COMMIT_OVERRIDE\nchore: x\n\nRelease-As: {version}\nEND_COMMIT_OVERRIDE"
                self.assertReleases("chore: x", body, "the commit override has a Release-As footer")

    def test_release_as_rejects_values_with_a_valid_looking_fragment(self):
        for version in ("pkg@1.2.3", "@scope/pkg@1.2.3", "v 1.2.3", "V1.2.3", "=1.2.3", "1.2.3 extra",
                        "1.2.3.4", "01.2.3", "1.02.3", "1.2.03", "1.2.3-01", "1.2.3-", "1.2.3+",
                        "1.2.3+foo..bar", "1.2.3+é", "1.2.3-rc_1", "9007199254740992.2.3",
                        "1.9007199254740992.3", "1.2.9007199254740992", "1.2.3+" + "a" * 251):
            with self.subTest(version=version):
                body = f"BEGIN_COMMIT_OVERRIDE\nfeat: x\n\nRelease-As: {version}\nEND_COMMIT_OVERRIDE"
                self.assertFails("feat: x", body + "\n\nUser-visible: yes", "Give the footer a complete SemVer version")

    def test_release_as_preserves_non_javascript_whitespace(self):
        for footer in ("Release-As: \u00851.2.3", "Release-As: 1.2.3\u0085",
                       "Release-As:\n  \u00851.2.3", "Release-As:\n  1.2.3\u0085",
                       "Release-As: 1.2.3\u0085\nRefs: x"):
            with self.subTest(footer=footer):
                override = f"BEGIN_COMMIT_OVERRIDE\nchore: x\n\n{footer}\nEND_COMMIT_OVERRIDE"
                for body in (footer, override):
                    self.assertFails("chore: x", body + "\n\nUser-visible: no", "cannot read the version")

    def test_release_as_continuation_uses_conventional_commit_indentation(self):
        for indent in ("\u0085", "\u1680"):
            with self.subTest(indent=indent):
                body = f"BEGIN_COMMIT_OVERRIDE\nchore: x\n\nRelease-As:\n{indent}1.2.3\nEND_COMMIT_OVERRIDE"
                self.assertDoesNotRelease("chore: x", body)
        self.assertFooterRelease("chore: x", "Release-As:\n\ufeff1.2.3", "the body has a Release-As footer")

    def test_release_as_preserves_non_javascript_whitespace_when_github_wraps(self):
        # Padding triggers the rewrap. It must leave NEL next to the version.
        body = "Release-As: 1.2.3\u0085" + " " * 80
        self.assertFails("chore: x", body + "\n\nUser-visible: no", "cannot read the version")

    def test_release_as_is_checked_before_footer_types_with_unicode_characters(self):
        for character in ("\u0085", "\u1680"):
            for header in ("chore: x", f"chore{character}: x"):
                with self.subTest(character=character, header=header):
                    body = (
                        f"BEGIN_COMMIT_OVERRIDE\n{header}\n\nRelease-As: pkg@1.2.3\n"
                        f"{character}Refs: x\nEND_COMMIT_OVERRIDE\n\nUser-visible: no"
                    )
                    self.assertFails("chore: x", body, "cannot read the version in the Release-As footer")
                    valid = body.replace("pkg@", "").replace("User-visible: no", "User-visible: yes")
                    self.assertPasses("chore: x", valid)

    def test_release_as_is_checked_when_repaired_scope_type_contains_nel(self):
        body = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nRelease-As: pkg@1.2.3\n"
            "Refs: x\n\u0085foo(bar\nAction: y\nEND_COMMIT_OVERRIDE\n\nUser-visible: no"
        )
        self.assertFails("chore: x", body, "cannot read the version in the Release-As footer")

    def test_release_as_is_checked_when_release_please_repairs_a_body_line(self):
        body = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nfoo(bar\n\n"
            "Release-As: pkg@1.2.3\nEND_COMMIT_OVERRIDE\n\nUser-visible: no"
        )
        self.assertFails("chore: x", body, "cannot read the version in the Release-As footer")
        self.assertPasses("chore: x", body.replace("pkg@", "").replace("User-visible: no", "User-visible: yes"))

    def test_repair_indents_breaking_marker_lines_only_after_a_parser_error(self):
        override = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nRelease-As: pkg@1.2.3\nRefs: x\n"
            "{}BREAKING-CHANGE(foo(bar\nAction: y\nEND_COMMIT_OVERRIDE"
        )
        self.assertFails("chore: x", override.format("foo(bar\n") + "\n\nUser-visible: no",
                         "cannot read the version in the Release-As footer")
        self.assertDoesNotRelease("chore: x", override.format(""))

    def test_release_as_is_ignored_when_the_repaired_message_still_cannot_parse(self):
        override = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nfoo(bar\n\u1680foo(bar\n\n"
            "Release-As: pkg@1.2.3\nEND_COMMIT_OVERRIDE"
        )
        self.assertDoesNotRelease("chore: x", override)

    def test_a_valid_footer_exposed_by_a_repaired_continuation_releases(self):
        footer = "Release-As: 1.2.3\nRefs: x\nfoo(bar\nAction: y"
        self.assertFooterRelease("chore: x", footer, "the body has a Release-As footer")

    def test_invalid_unselected_release_as_does_not_add_a_changelog_entry(self):
        # The first footer supplies the version. A later commit with a
        # valid footer would also enter the changelog and expose its <details>.
        override = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nRelease-As: 1.2.3\n\n"
            "chore(<details>): example\n\nRelease-As: {}\nEND_COMMIT_OVERRIDE\n\nUser-visible: yes"
        )
        self.assertPasses("chore: x", override.format("pkg@2.0.0"))
        self.assertFails("chore: x", override.format("2.0.0"), "could not read back its release pull request")

    def test_repair_can_expose_a_fix_in_trailing_footers(self):
        # The repaired line becomes a continuation of Refs, allowing the
        # preceding Fix to count. NEL is part of the token in JavaScript.
        for prefix in ("", "\u0085"):
            with self.subTest(prefix=prefix):
                footer = f"Fix: y\nRefs: x\n{prefix}foo(bar\nAction: y"
                self.assertFooterRelease("chore: x", footer, "the body has a fix entry")

    def test_repair_can_expose_a_changelog_entry_with_an_html_tag(self):
        body = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nFix(<details>): y\nRefs: x\nfoo(bar\nAction: y\n"
            "END_COMMIT_OVERRIDE\n\nUser-visible: yes"
        )
        self.assertFails("chore: x", body, "could not read back its release pull request")

    def test_repaired_later_release_as_can_add_a_changelog_entry(self):
        override = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\nRelease-As: 1.2.3\n\n"
            "chore(<details>): y\n\n{}\nRefs: x\nfoo(bar\nAction: y\n"
            "END_COMMIT_OVERRIDE\n\nUser-visible: yes"
        )
        invalid = "Release-As: pkg@2.0.0"
        self.assertPasses("chore: x", override.format(invalid))
        for footer in ("Release-As: 2.0.0", invalid + "\nRelease-As: 2.0.0"):
            with self.subTest(footer=footer):
                self.assertFails("chore: x", override.format(footer), "could not read back its release pull request")

    def test_override_and_nested_commits_count(self):
        self.assertDoesNotRelease("feat: x", "BEGIN_COMMIT_OVERRIDE\ndocs: y\nEND_COMMIT_OVERRIDE")
        self.assertReleases("docs: x", "BEGIN_COMMIT_OVERRIDE\nfix: y\nEND_COMMIT_OVERRIDE",
                            "the commit override has a fix entry")
        self.assertReleases("docs: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfix: y\nEND_NESTED_COMMIT",
                            "the body has a fix entry")
        # A commit's header may use " #" in place of ":".
        self.assertReleases("docs: x", "BEGIN_COMMIT_OVERRIDE\nfix #123 y\nEND_COMMIT_OVERRIDE",
                            "the commit override has a fix entry")
        self.assertReleases("docs: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfix #12 y\nEND_NESTED_COMMIT",
                            "the body has a fix entry")

    def test_a_repaired_body_line_preserves_the_title_and_extra_entries(self):
        for line in ("z.array(z.boolean())", "`f(g(x))`   ", "f(x\n\nMore.", "print(len(x))"):
            with self.subTest(line=line):
                self.assertReleases("fix: x", f"Prose.\n\n{line}", "the title type is fix")
        for code in ("useEffect(() => {\n  load();\n}, []);", 'describe("x", () => {', "print(len(x))",
                     "subprocess.run(\n    [\"x\"],\n)"):
            with self.subTest(code=code):
                self.assertPasses("fix: x", f"Prose.\n\n```\n{code}\n```\n\nUser-visible: yes")
        self.assertReleases("docs: x", "Prose.\n\nfix: y\nf(a(b))", "the body has a fix entry")
        self.assertReleases("docs: x", "BEGIN_NESTED_COMMIT\nfix: y\nf(a(b))\nEND_NESTED_COMMIT",
                            "the body has a fix entry")

    def test_a_footer_reparse_drops_an_entry_with_a_malformed_continuation(self):
        # The v5.0.4 action retries the surrounding message and strips
        # existing and repaired indentation from continuations. The
        # recursive footer parser drops the entry without retrying.
        for entry in ("feat: add a flag", "Fix: stop crashing", "chore!: remove the old flag",
                      "Refs: follow up\n BREAKING CHANGE: remove the flag"):
            for continuation in ("f(g(x))", "  f(g(x))", "  example\n  f(g(x))"):
                with self.subTest(entry=entry, continuation=continuation):
                    message = f"fix: primary\n\nWhy\n{entry}\n{continuation}"
                    for start, end in (("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                                       ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                        body = f"User-visible: yes\n\n{start}\n{message}\n{end}"
                        self.assertFails("fix: primary", body, "cannot parse an extra changelog entry")
                    self.assertFails("fix: primary", f"User-visible: yes\n\nWhy\n{entry}\n{continuation}",
                                     "cannot parse an extra changelog entry")
        for body in ("Prose.\n\nFix: y\n  f(g(x))", "Prose.\n\nFix: y\n  ok\n  f(g(x))"):
            with self.subTest(body=body):
                self.assertFails("docs: x", f"{body}\n\nUser-visible: no",
                                 "cannot parse an extra changelog entry")

    def test_a_dropped_footer_can_be_the_only_release_entry(self):
        override = (
            "BEGIN_COMMIT_OVERRIDE\ndocs: primary\n\nWhy\nfeature: add a flag\n{}\n"
            "END_COMMIT_OVERRIDE"
        )
        for answer in ("yes", "no"):
            self.assertFails("docs: x", f"{override.format('f(g(x))')}\n\nUser-visible: {answer}",
                             "cannot parse an extra changelog entry")
        self.assertReleases("docs: x", override.format(" f (g(x))"), "the commit override has a feature entry")

    def test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse(self):
        for header, failure in (("docs(a(b)): primary", 2), ("docs: primary", 4)):
            body = (
                f"BEGIN_COMMIT_OVERRIDE\n{header}\n\n\u1680f(g(x))\n\n"
                "feature: add a flag\n  f(g(x))\nEND_COMMIT_OVERRIDE\n\nUser-visible: no"
            )
            self.assertFails("docs: x", body, f"cannot parse line {failure} of the body, so it would drop a change")

        # The last line keeps the footer in the original body, then
        # becomes a malformed footer continuation on the failed retry.
        body = (
            "BEGIN_COMMIT_OVERRIDE\ndocs: primary\n\n\u1680f(g(x))\n"
            "Feature: add a flag\nf(g(x))\nEND_COMMIT_OVERRIDE\n\nUser-visible: no"
        )
        self.assertFails("docs: x", body, "cannot parse line 4 of the body, so it would drop a change")

    def test_a_footer_with_a_parseable_continuation_keeps_its_entry(self):
        override = (
            "BEGIN_COMMIT_OVERRIDE\nfix: primary\n\nWhy\nfeat: add a flag\n f (g(x))\n"
            "END_COMMIT_OVERRIDE"
        )
        self.assertReleases("docs: x", override, "the commit override has a feat entry")

    def test_a_malformed_prose_footer_drops_no_release_entry(self):
        for footer in ("Refs: follow up", "Docs: document the syntax", "Fix #12", "Refs #12\n  feat: y"):
            with self.subTest(footer=footer):
                self.assertDoesNotRelease("docs: x", f"Prose.\n\n{footer}\n  f(g(x))")

    def test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change(self):
        # The parser treats Ogham space as part of the token, but the
        # recovery regex treats it as whitespace and cannot indent the line.
        broken = "\u1680f(g(x))"
        for answer in ("yes", "no"):
            self.assertFails("fix: x", f"Prose.\n\n{broken}\n\nUser-visible: {answer}",
                             "Release Please cannot parse line 3 of the body")
        self.assertFails("feat: x", f"Prose.\n\nfix: y\n{broken}\n\nUser-visible: yes", "cannot parse line 4")
        # The line named is the remaining error after the repair.
        self.assertFails("fix: x", f"Prose.\n\n```\nf(g(x))\n{broken}\n```\n\nUser-visible: yes",
                         "cannot parse line 5")
        self.assertFails("docs: x", f"Prose.\n\n```\nf(g(x))\n```\n\nfix: y\n{broken}\n\nUser-visible: yes",
                         "cannot parse line 8")
        self.assertFails("docs: x", f"Intro.\n\nBEGIN_COMMIT_OVERRIDE\nfix: y\n{broken}\nEND_COMMIT_OVERRIDE\n\n"
                         "User-visible: yes", "cannot parse line 5")
        self.assertFails("docs: x", f"User-visible: yes\n\n```\nfix: y\nf(g(x))\n```\n\nfix: y\n{broken}",
                         "cannot parse line 9")
        self.assertFails("docs: x", f"Prose.\n\nBEGIN_NESTED_COMMIT\nfix: y\n{broken}\nEND_NESTED_COMMIT\n\n"
                         "feat: z\n\nUser-visible: yes", "cannot parse line 5")
        self.assertFails("docs: x", "Prose.\n\n```\nfix: y\nf(g(x))\n```\n\n"
                         f"BEGIN_NESTED_COMMIT\nfix: y\n{broken}\nEND_NESTED_COMMIT\n\nfeat: z\n\nUser-visible: yes",
                         "cannot parse line 10")
        self.assertFails("docs: x", f"Prose.\n\nBEGIN_NESTED_COMMIT\ndocs: n\nEND_NESTED_COMMIT\n\nfix: y\n{broken}\n\n"
                         "User-visible: yes", "cannot parse line 8")
        self.assertFails("fix: x", f"Prose.\nBEGIN_NESTED_COMMIT\ndocs: n\nEND_NESTED_COMMIT\n{broken}\n\n"
                         "User-visible: yes", "cannot parse a line of the body")
        self.assertPasses("docs: x", f"Prose.\n\n```\n{broken}\n```\n\nUser-visible: no")
        for line in ("  z.array(z.boolean())", "- f(g(x))", "f (g(x))", "f(x)(y)", "f()", "Prose ending f(g(x",
                     "BREAKING-CHANGE(x(", f" {broken}"):
            with self.subTest(line=line):
                self.assertPasses("feat: x", f"Prose.\n\n{line}\n\nUser-visible: yes")

    def test_partial_repair_identifies_the_footer_lost_to_a_remaining_error(self):
        body = (
            "BEGIN_COMMIT_OVERRIDE\nchore: x\n\n\u1680f(g(x))\n\n"
            "Fix: y\nRefs: x\nfoo(bar\nAction: y\nEND_COMMIT_OVERRIDE"
        )
        self.assertFails("chore: x", body + "\n\nUser-visible: yes",
                         "Release Please cannot parse line 4 of the body, so it would drop a change")
        self.assertReleases("chore: x", body.replace("\u1680", " \u1680"), "the commit override has a fix entry")

    def test_failed_retry_does_not_hide_a_release_signal_from_the_original_body(self):
        override = (
            "User-visible: {}\n\nBEGIN_COMMIT_OVERRIDE\ndocs: update\n\n"
            "x\u2002f(g(x))\n{}\nf(g(x))\nEND_COMMIT_OVERRIDE"
        )
        for answer in ("yes", "no"):
            with self.subTest(answer=answer):
                self.assertFails("docs: update", override.format(answer, "Docs: see BREAKING-CHANGE: migrate"),
                                 "cannot parse line 6 of the body, so it would drop a change")
        for footer in ("Docs: describe migration", "Release-As: invalid"):
            with self.subTest(footer=footer):
                self.assertPasses("docs: update", override.format("no", footer))

    def test_release_please_can_repair_a_line_github_wraps(self):
        # The wrapped line starts with a call whose parenthesis stays open.
        long = "w " * 35 + "f(x, " + "y " * 34 + "z)"
        span = "Keys the cache on " + "the lockfile " * 3 + "with `hashFiles('**/package-lock.json', " + "'x' " * 12 + "'y')`."
        for body in (f"Prose.\n\n{long}", f"Prose.\n\n{span}", "Prose. f(" + "x" * 80,
                     f"Prose.\n\n```\n{long}\n```", f"Prose.\n\n    {long}", f"Prose.\r\n\r\n{long}"):
            with self.subTest(body=body):
                self.assertReleases("fix: x", body, "the title type is fix")
        self.assertReleases("docs: x", f"Prose.\n\nBEGIN_NESTED_COMMIT\nfix: y\n{long}\nEND_NESTED_COMMIT",
                            "the body has a fix entry")
        self.assertReleases("docs: x", f"BEGIN_COMMIT_OVERRIDE\nfix: y\n\n{long}\nEND_COMMIT_OVERRIDE",
                            "the commit override has a fix entry")

    def test_a_wrap_outside_a_fence_can_expose_a_footer_in_an_indented_line(self):
        body = "Prose.\n\n    " + "x" * 70 + " fix: y\n\nUser-visible: no"
        self.assertFails("chore: x", body, "because the body has a fix entry, which it reads as a footer")

    def test_an_unrepairable_line_after_a_wrap_keeps_its_body_line_number(self):
        self.assertFails("feat: x", f"Prose.\n\n{'w ' * 50}\n\n\u1680f(g(x))\n\nUser-visible: yes",
                         "cannot parse line 5 of the body, so it")

    def test_fences_github_leaves_alone_are_found_at_any_indent(self):
        long = "    " + "w " * 35 + "f(x, " + "y " * 34 + "z)"
        for fence in ("```\n{}\n```", "~~~py\n{}\n~~~~", "````\n{}\n```\n````", "```\n{}",
                      "- Item:\n\n    ```py\n    {}\n    ```"):
            with self.subTest(fence=fence):
                self.assertPasses("feat: x", "Prose.\n\n" + fence.format(long) + "\n\nUser-visible: yes")

    def test_trailing_whitespace_adds_no_wrapped_line(self):
        # A hard break of two spaces after a part of exactly 72 characters.
        self.assertPasses("docs: x", "Prose.\n\n" + "w " * 10 + "x" * 72 + "  \nfix: y\nmore prose.\n\n"
                          "User-visible: no")

    def test_a_wrap_can_make_a_change_release(self):
        # GitHub's wrap puts the token at the start of a line.
        line = "w " * 33 + "the BREAKING CHANGE: marker is described here and more words follow"
        self.assertReleases("docs: x", f"Prose.\n\n{line}", "the body has a breaking-change note")
        # On either reading of a fenced line.
        self.assertReleases("docs: x", f"Prose.\n\n```\n{line}\n```", "the body has a breaking-change note")

    def test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change(self):
        # Release Please drops the entry whole, with the change it carries.
        for body, line in (("Prose.\n\nfix(a(b)): y", 3), ("Prose.\n\nfix(): y", 3),
                           ("Prose.\n\nBEGIN_NESTED_COMMIT\nfix(a(b)): y\nEND_NESTED_COMMIT", 4),
                           ("Prose.\n\nBEGIN_NESTED_COMMIT\nFIX(a) (b): y\nEND_NESTED_COMMIT", 4),
                           ("Prose.\n\nBEGIN_NESTED_COMMIT\nfix(a(b)) #12 y\nEND_NESTED_COMMIT", 4),
                           ("Prose.\n\nBEGIN_NESTED_COMMIT\ndocs(a(b))!: y\nEND_NESTED_COMMIT", 4),
                           ("Prose.\n\nBEGIN_NESTED_COMMIT\ndocs(a(b)): y\n\nBREAKING CHANGE: z\nEND_NESTED_COMMIT", 4),
                           ("BEGIN_COMMIT_OVERRIDE\nfix(a(b)): y\n\nfeat: z\nEND_COMMIT_OVERRIDE", 2)):
            for title in ("fix: x", "docs: x"):
                for answer in ("yes", "no"):
                    with self.subTest(title=title, body=body, answer=answer):
                        self.assertFails(title, f"{body}\n\nUser-visible: {answer}",
                                         f"cannot parse line {line} of the body, so it would drop a change")
        # Nothing that would release is lost.
        self.assertReleases("fix: x", "Prose.\n\ndocs(a(b)): y", "the title type is fix")
        self.assertReleases("fix: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nsee f(g(x)): y\nEND_NESTED_COMMIT",
                            "the title type is fix")
        self.assertDoesNotRelease("docs: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nchore(): y\nEND_NESTED_COMMIT")

    def test_a_details_tag_the_changelog_keeps_as_html_fails(self):
        # node-html-parser reads it as a <details> element when Release Please
        # parses its release pull request's body, which then throws, or reads
        # it as the notes of another release.
        for title, body in (("fix: keep `<details>` open", "Prose."), ("fix: keep ``<DETAILS open>`` open", "Prose."),
                            ("fix: keep `<details/>` open", "Prose."),
                            ("fix: keep `<details><summary>x 1.2.3</summary>` open", "Prose."),
                            ("fix(<details>): x", "Prose."), ("docs!: drop <details> support", "Prose."),
                            ("fix: x", "BREAKING CHANGE: drop <details> support"),
                            ("fix: x", "BREAKING CHANGE: drop\n  <details> support"),
                            ("feat: x", "Prose about BREAKING-CHANGE: the <details> tag"),
                            ("feat: x", "Prose.\n\nBREAKING CHANGE: the <details> tag goes.\n\nMore."),
                            ("fix: x", "Prose.\n\nBREAKING CHANGE: a\nb <details> c\n\nMore."),
                            ("fix: x", "Prose.\n\nBREAKING CHANGE: a\n#### Removed\n- <details>\n\nMore."),
                            ("fix: x", "Prose.\n\nBREAKING CHANGE: a\nBREAKING-CHANGE: <details>\n\nMore."),
                            ("fix: x", "Prose BREAKING-CHANGE: <details> x\n\nRefs: #1\nBREAKING CHANGE: b"),
                            ("fix: x", "Prose.\n\nRefs: #1\nfeat: y\n  BREAKING CHANGE: <details>"),
                            ("fix: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfeat!: drop <details>\nEND_NESTED_COMMIT"),
                            ("fix: x", "Prose.\n\nfix: keep `<details>` open"),
                            ("fix: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfix: keep `<details>` open\nEND_NESTED_COMMIT"),
                            ("fix: x", "Prose.\n\nRefs: #1\nfix(<details>): y"),
                            ("docs: x", "BEGIN_COMMIT_OVERRIDE\nfix: keep `<details>` open\nEND_COMMIT_OVERRIDE"),
                            ("chore: keep `<details>` open", "Release-As: 1.2.3")):
            for answer in ("yes", "no"):
                with self.subTest(title=title, body=body, answer=answer):
                    self.assertFails(title, f"{body}\n\nUser-visible: {answer}",
                                     "could not read back its release pull request")
        # Text the changelog escapes, leaves out, or that is not the tag. A
        # breaking-change note ends at its first empty line, and a footer
        # marker's note, which keeps a footer's last line, replaces the
        # body's and the subject's.
        for title, body in (("fix: keep <details> open", "Prose."),
                            ("fix: keep `</details>` and `<detailsx>` open", "Prose."),
                            ("fix: keep `<details` open", "Prose."), ("fix(details): x", "Prose."),
                            ("fix: x", "Prose with `<details>` and <details> in the body."),
                            ("fix: x", "Prose.\n\ndocs: keep `<details>` open"),
                            ("fix: x", "Prose.\n\nBREAKING CHANGE: a.\n\nThe page uses a `<details>` element."),
                            ("fix: x", "BREAKING CHANGE: a\n\n<details><summary>Log</summary>\n\nok\n\n</details>"),
                            ("fix: x", "BREAKING CHANGE:\n<details> is gone"),
                            ("fix: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfeat!: drop <details>\n\n"
                             "BREAKING CHANGE: b\nEND_NESTED_COMMIT")):
            with self.subTest(title=title, body=body):
                self.assertReleases(title, body, "the title type is fix")
        for body in ("BREAKING CHANGE: the accordion props are gone.", "Prose.\n\nBREAKING CHANGE:\nfoo\n\nMore."):
            with self.subTest(body=body):
                self.assertReleases("feat!: replace the accordion with <details>", body,
                                    "the title marks a breaking change")
        self.assertReleases("fix: keep `<details>` open", "BEGIN_COMMIT_OVERRIDE\nfix: y\nEND_COMMIT_OVERRIDE",
                            "the commit override has a fix entry")
        self.assertDoesNotRelease("docs: keep `<details>` open", "Prose.")

    def test_trailers_can_expose_a_details_tag_in_a_breaking_change_note(self):
        # The pinned action reads only the last line of a BREAKING CHANGE
        # footer without trailers. With trailers it keeps the earlier tag
        # in the body note, and PullRequestBody fails to read the release.
        for body in (
            "BREAKING CHANGE: <details>\nf(g(x))",
            "BREAKING CHANGE: drop <details> support\n  and more",
            "Prose.\n\nBREAKING CHANGE: first <details>\nBREAKING CHANGE: second",
            "Prose.\n\nBREAKING CHANGE: a <details>\n\nRefs: #1\nBREAKING CHANGE: b",
        ):
            with self.subTest(body=body):
                for answer in ("yes", "no"):
                    for placement in (f"User-visible: {answer}\n\n{body}", f"{body}\n\nUser-visible: {answer}"):
                        self.assertFails("fix: x", placement, "could not read back its release pull request")
                override = f"BEGIN_COMMIT_OVERRIDE\nfix: x\n\n{body}\nEND_COMMIT_OVERRIDE"
                if "f(g(x))" in body:
                    self.assertFails("fix: x", override + "\n\nUser-visible: yes",
                                     "replace the breaking-change note with a continuation")
                    # A deliberately indented continuation is already the
                    # selected note, so scope recovery never replaces it.
                    override = override.replace("\nf(g(x))", "\n f(g(x))")
                self.assertReleases("fix: x", override, "the commit override has a fix entry")

    def test_trailers_can_expose_a_details_tag_after_a_squash_rewrap(self):
        # The marker reaches column zero only on one wrap model each time.
        line = "w " * 36 + "BREAKING CHANGE: <details>\nf(g(x))"
        for body in (f"```\n{line}\n    ```", f"    {line}"):
            with self.subTest(body=body):
                self.assertFails("fix: x", f"User-visible: yes\n\n{body}",
                                 "could not read back its release pull request")

    def test_a_title_release_please_cannot_parse_releases_nothing(self):
        for title in ("feat(): x", "feat(a(b)): x"):
            with self.subTest(title=title):
                self.assertFails(title, "Prose.\n\nUser-visible: yes", "cannot parse the title")
                self.assertPasses(title, "Prose.\n\nUser-visible: no")

    def test_the_line_is_required(self):
        for body in ("", "Prose with no answer.\n", "**User-visible:** yes", "- User-visible: yes",
                     " User-visible: yes", "User visible: yes"):
            self.assertFails("feat: x", body, "The body has no User-visible line")

    def test_the_answer_must_be_yes_or_no(self):
        for body in ("User-visible:", "User-visible: yes or no", "User-visible: maybe", "User-visible: y"):
            self.assertFails("feat: x", body, "must answer yes or no")

    def test_the_generated_pull_request_template_waits_for_an_answer(self):
        template = (ROOT / "templates" / "pull-request-template.md").read_text()
        for body in (template, template.replace("\n", "\r\n")):
            self.assertFails("feat: x", body, "must answer yes or no")
            self.assertPasses("feat: x", body.replace("User-visible: yes or no", "User-visible: yes"))
            self.assertPasses("docs: x", body.replace("User-visible: yes or no", "User-visible: no"))

    def test_conflicting_answers_fail_and_repeated_ones_pass(self):
        self.assertFails("docs: x", "User-visible: yes\nUser-visible: no", "Keep one")
        self.assertPasses("docs: x", "User-visible: no\n\nUser-visible: no")

    def test_case_trailing_spaces_and_crlf_bodies_are_accepted(self):
        self.assertPasses("feat: x", "Prose.\r\n\r\nuser-visible:YES  \r\n")
        self.assertPasses("docs: x", "Prose.\r\n\r\nUSER-VISIBLE: No\r\n")
        self.assertFails("docs: x", "Prose.\r\n\r\nfix: y\r\n\r\nUser-visible: no\r\n", "fix entry")

    def test_body_text_is_neither_run_nor_echoed(self):
        body = "$(touch pwned) `touch pwned2` ${IFS}\n::warning::injected\nUser-visible: yes\n"
        code, out = self._run("feat: x", body)
        self.assertEqual(code, 0, out)
        self.assertNotIn("injected", out)
        code, out = self._run("chore: x", "Prose.\n\nfix: ::warning::injected\n\nUser-visible: no\n")
        self.assertNotEqual(code, 0, out)
        self.assertNotIn("injected", out)
        code, out = self._run("docs: x", "BEGIN_COMMIT_OVERRIDE\n::warning::injected: y\nEND_COMMIT_OVERRIDE\n"
                                         "User-visible: yes\n")
        self.assertNotEqual(code, 0, out)
        self.assertNotIn("injected", out)

    def test_a_fence_closes_only_on_its_own_marker(self):
        # A long indented line is left alone inside a fence and wrapped
        # outside it, so only a matching closer may end the fence.
        long = "    " + "x" * 70 + " fix: y"
        for opened, inner in (("```", "~~~"), ("````", "```"), ("```", "```py")):
            with self.subTest(opened=opened, inner=inner):
                self.assertDoesNotRelease("docs: x", f"{opened}\n{inner}\n{long}")

    def test_a_wrapped_line_is_not_also_read_as_written(self):
        # The wrapped parts are the body line; appending the line as written
        # too hides the trailing footer the last part makes.
        for answer in ("yes", "no"):
            with self.subTest(answer=answer):
                self.assertFails("docs: x", "Prose.\n\n" + "x" * 70 + f" fix: y\n\nUser-visible: {answer}",
                                 "because the body has a fix entry, which it reads as a footer only while it "
                                 "ends the squash commit")

    def test_a_bang_with_no_subject_is_not_a_breaking_change(self):
        # The preset makes "!" a note only when the subject is not empty.
        self.assertFails("feat!:", "User-visible: no", "because the title type is feat")

    def test_a_title_bang_with_a_body_breaking_marker_is_breaking(self):
        # "BREAKING-CHANGE:" anywhere in the body gives a hyphen note.
        self.assertFails("feat!:", "Prose BREAKING-CHANGE: gone\n\nUser-visible: no",
                         "the title marks a breaking change")

    def test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block(self):
        for answer in ("yes", "no"):
            with self.subTest(answer=answer):
                self.assertFails("fix!: x", f"BREAKING CHANGE:\n\nUser-visible: {answer}",
                                 "reads this change as breaking only once")

    def test_an_unparsable_title_passes_when_the_body_releases(self):
        self.assertPasses("feat(): x", "fix: y\n\nUser-visible: yes")

    def test_a_lost_entry_that_is_named_omits_the_title_hint(self):
        code, out = self._run("chore: x", "Prose.\n\nfix: y\n\nDocs!: z\n\nUser-visible: no")
        self.assertNotEqual(code, 0, out)
        self.assertIn("it marks that entry), or put the whole commit message", out)

    def test_a_footer_that_only_looks_like_a_version_is_no_release(self):
        # A footer's own text is searched for a version, not any footer's.
        self.assertPasses("chore: x", "Prose.\n\nRefs: 1.2.3\n\nUser-visible: no")

    def test_a_details_tag_between_markers_is_kept_text(self):
        self.assertFails("fix: x", "BREAKING CHANGE: <details>\nBREAKING-CHANGE: b\n\nMore prose.\n\n"
                         "User-visible: no", "could not read back its release pull request")

    def test_a_details_tag_in_a_subject_with_an_empty_note_fails(self):
        body = ("BEGIN_COMMIT_OVERRIDE\nfix!: <details>\n\nProse BREAKING-CHANGE: gone\n\nBREAKING CHANGE:\n"
                "END_COMMIT_OVERRIDE")
        self.assertFails("fix: x", body + "\n\nUser-visible: no",
                         "because the commit override has a commit marked breaking")

    def test_a_release_as_footer_names_a_details_tag_in_a_subject(self):
        body = ("BEGIN_COMMIT_OVERRIDE\nre-ref!: <details>\n\nBREAKING CHANGE:\n\nRelease-As: 1.0.0\n"
                "END_COMMIT_OVERRIDE")
        self.assertFails("docs: x", body + "\n\nUser-visible: no",
                         "because the commit override has a Release-As footer")

    def test_a_lost_entry_of_a_released_type_is_listed(self):
        self.assertFails("fix: x", "Prose.\n\nFix: z\n\nUser-visible: no", "as an extra changelog entry")

    def test_a_subjectless_bang_footer_is_breaking_only_after_the_block(self):
        self.assertPasses("feat: x", "docs!:\n\nUser-visible: yes")

    def test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block(self):
        self.assertFails("feat: x", "Prose.\n\nfix!: y\n  BREAKING CHANGE:\n\nUser-visible: yes",
                         "reads this change as breaking only while")

    def test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured(self):
        # The fences=false reading wraps a long line that opens a fence; the
        # fences=true reading must not open one when it is not honouring them.
        self.assertFails("docs: x", "``` " + "x" * 70 + " feat: y\n\nUser-visible: no",
                         "the body has a feat entry")

    def test_an_empty_title_is_named_as_missing(self):
        self.assertFails("", "docs: x\n\nUser-visible: yes", "neither the title nor the body")

    def test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking(self):
        self.assertFails("feat!: x", "Prose.\n\n" + "w " * 35 + "Chore!: z\n\nUser-visible: yes",
                         "starts a line of the body with a breaking entry")


class OwnTitleCheckTests(unittest.TestCase):
    def test_this_repository_runs_both_generated_workflows_verbatim(self):
        rendered = bootstrap.generate_files(dict(validate_templates.OWN_COPY_CONFIG))
        for name in ("pr-title-check.yml", "release-please.yml"):
            path = f".github/workflows/{name}"
            self.assertEqual((ROOT / path).read_bytes(), rendered[path].encode())
            self.assertTrue(bootstrap.stamp_is_valid(rendered[path], True))


class UserVisibleStepCheckTests(unittest.TestCase):
    def _check(self, edit):
        text = edit(TEMPLATE.read_text())
        return validate_templates.check_user_visible_step("t", {".github/workflows/pr-title-check.yml": text})

    def test_the_template_passes_and_other_files_are_skipped(self):
        self.assertEqual(self._check(lambda t: t), [])
        self.assertEqual(validate_templates.check_user_visible_step("t", {}), [])

    def test_the_step_must_follow_the_title_step(self):
        text = TEMPLATE.read_text()
        start = text.index("\n      # Asking a yes/no question") + 1
        moved = text[:start].rstrip("\n") + "\n"
        step = text[start:]
        moved = moved.replace("    steps:\n", "    steps:\n" + step + "\n", 1)
        errors = validate_templates.check_user_visible_step("t", {".github/workflows/pr-title-check.yml": moved})
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("must come after 'Validate PR title'", errors[0])

    def test_a_changed_step_fails(self):
        for edit, needle in (
            (lambda t: t.replace("Check the user-visible line", "Check the body", 1), "exactly once"),
            (lambda t: t.replace('pull_request.get("body")', '"""${{ github.event.pull_request.body }}"""', 1),
             "without ${{ }} expressions"),
            (lambda t: t.replace("      - name: Check the user-visible line\n",
                                 "      - name: Check the user-visible line\n        env:\n"
                                 "          TITLE: ${{ github.event.pull_request.title }}\n", 1),
             "must not set env"),
            (lambda t: t.replace("      - name: Check the user-visible line\n",
                                 "      - name: Check the user-visible line\n        shell: sh\n", 1),
             "must not set shell"),
        ):
            errors = self._check(edit)
            self.assertEqual(len(errors), 1, errors)
            self.assertIn(needle, errors[0])


if __name__ == "__main__":
    unittest.main()
