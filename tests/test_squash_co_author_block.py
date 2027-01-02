"""The title check reads the body as GitHub's default squash commit ends it.

GitHub's default squash commit can add a line of dashes and the commits'
Signed-off-by and Co-authored-by trailers after the body, which ends the
body's trailing footers and can give a breaking-change token a note it lacks.
Each case was checked against release-please 17.6.0's parseConventionalCommits
on 2026-10-22, with and without that block. Paired wrap and note recovery
were checked against release-please-action v5.0.4 on 2026-12-29.
"""

import shutil
import unittest
from pathlib import Path

import bootstrap
import test_user_visible_line as base

ROOT = Path(__file__).resolve().parent.parent
LOST = "which it reads as a footer only while it ends the squash commit"


@unittest.skipUnless(shutil.which("bash") and shutil.which("python3"), "needs bash and python3")
class SquashCoAuthorBlockTests(unittest.TestCase):
    SCRIPT = base.UserVisibleLineTests.SCRIPT
    _run = base.UserVisibleLineTests._run
    assertPasses = base.UserVisibleLineTests.assertPasses
    assertFails = base.UserVisibleLineTests.assertFails

    def _override(self, title, body):
        return f"BEGIN_COMMIT_OVERRIDE\n{title}\n\n{body}\nEND_COMMIT_OVERRIDE"

    def assertAmbiguousRecovery(self, body):
        # Check the malformed input and the spaced form that avoids recovery.
        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")
        self.assertPasses("fix: upgrade", body.replace("oldApi(", "oldApi (").replace("olderApi(", "olderApi ("))

    def test_a_release_only_a_trailing_footer_makes_fails_either_answer(self):
        for body, reason in (
            ("Release-As: 1.0.0", "the body has a Release-As footer"),
            ("Prose.\n\nFix: also y", "the body has a fix entry"),
            ("Prose.\n\nci!: drop a job", "the body has a commit marked breaking"),
            ("BREAKING CHANGE #12", "the body has a breaking-change note"),
        ):
            for answer in ("yes", "no"):
                with self.subTest(body=body, answer=answer):
                    self.assertFails("chore: release 1.0.0", f"{body}\n\nUser-visible: {answer}", LOST)
                    self.assertFails("chore: release 1.0.0", f"{body}\n\nUser-visible: {answer}", reason)

    def test_the_same_footer_in_an_override_releases(self):
        for body in ("Release-As: 1.0.0", "Prose.\n\nFix: also y", "BREAKING CHANGE #12"):
            with self.subTest(body=body):
                self.assertPasses("chore: release 1.0.0", self._override("chore: release 1.0.0", body)
                                  + "\n\nUser-visible: yes")

    def test_a_release_the_block_cannot_reach_passes(self):
        # The title, an extra entry that opens a paragraph, and a
        # BREAKING CHANGE: note all survive the block.
        for title, body in (
            ("fix: stop crashing", "Prose."),
            ("chore: tidy", "Prose.\n\nfix: also y"),
            ("docs: x", "Prose.\n\nBREAKING CHANGE: drops x"),
        ):
            with self.subTest(title=title, body=body):
                self.assertPasses(title, f"{body}\n\nUser-visible: yes")

    def test_a_release_as_version_only_a_trailing_footer_carries_fails(self):
        # The title still releases, but at the version Release Please
        # would propose without the footer.
        self.assertFails("feat: add a flag", "Release-As: 1.0.0\n\nUser-visible: yes",
                         "uses the Release-As version only while the footer ends the squash commit")
        self.assertPasses("feat: add a flag",
                          self._override("feat: add a flag", "Release-As: 1.0.0") + "\n\nUser-visible: yes")

    def test_a_lost_release_as_points_only_to_the_override(self):
        # The title, an extra entry or a note would release the change but
        # still lose the version, so the message names only the override.
        override = "Put the whole commit message with its Release-As footer in a BEGIN_COMMIT_OVERRIDE block"
        for answer in ("yes", "no"):
            with self.subTest(answer=answer):
                code, out = self._run("chore: release 1.0.0", f"Release-As: 1.0.0\n\nUser-visible: {answer}")
                self.assertNotEqual(code, 0, out)
                self.assertIn(override, out)
                self.assertNotIn("Give the release to the title", out)
        self.assertFails("fix: release 1.0.0", "Release-As: 1.0.0\n\nUser-visible: yes", override)
        self.assertFails("chore: x", "Release-As: 1.0.0\n\nFix: also y\n\nUser-visible: yes", override)

    def test_the_block_making_a_release_fails_either_answer(self):
        # An empty BREAKING CHANGE: footer gives no note until the block
        # follows it (release-please 17.6.0, checked 2026-10-22).
        for body in ("Prose.\n\nUser-visible: {}\nBREAKING CHANGE:", "Prose.\n\nBREAKING CHANGE:\n\nUser-visible: {}"):
            for answer in ("yes", "no"):
                with self.subTest(body=body, answer=answer):
                    self.assertFails("docs: x", body.format(answer), "because the body has a "
                                     "breaking-change note only once GitHub's default squash commit adds")

    def test_the_block_making_a_released_change_breaking_fails_either_answer(self):
        # Under a title that releases on its own, a bare marker gives no
        # note as the body stands, but after the block the release is a
        # breaking one (release-please 17.6.0, checked 2026-11-16 for each
        # of these titles, both spellings, and prose that ends in the
        # hyphenated token).
        needle = "reads this change as breaking only once GitHub's default squash commit adds"
        for title in ("fix: x", "feat: x", "perf: x", "revert: x"):
            for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
                for body in (
                    f"Prose.\n\n{marker}:\n\nUser-visible: {{}}",
                    f"Prose.\n\n{marker}:\nRefs: #1\n\nUser-visible: {{}}",
                    f"Prose.\n\nUser-visible: {{}}\n{marker}:",
                ):
                    for answer in ("yes", "no"):
                        with self.subTest(title=title, body=body, answer=answer):
                            self.assertFails(title, body.format(answer), needle)
            with self.subTest(title=title, body="prose ending in the token"):
                self.assertFails(title, "Prose ending BREAKING-CHANGE:\n\nUser-visible: yes", needle)

    def test_a_bare_marker_after_a_breaking_title_fails_either_answer(self):
        # "!" makes the subject the note, but a bare footer marker replaces
        # it with nothing, so the commit is not breaking as written and is
        # once the block follows (release-please 17.6.0, checked
        # 2026-11-16). Under docs!, which then releases nothing, the
        # existing message for a release only the block makes applies.
        for title, needle in (
            ("fix!: x", "reads this change as breaking only once"),
            ("feat!: x", "reads this change as breaking only once"),
            ("docs!: x", "only once GitHub's default squash commit adds"),
        ):
            for body in ("Prose.\n\nBREAKING CHANGE:", "Prose.\n\nBREAKING-CHANGE:\nRefs: #1"):
                for answer in ("yes", "no"):
                    with self.subTest(title=title, body=body, answer=answer):
                        self.assertFails(title, f"{body}\n\nUser-visible: {answer}", needle)

    def test_a_breaking_change_the_block_leaves_alone_passes(self):
        # A note after the colon, or "!" on the title with no empty marker
        # to erase its subject note, is breaking with or without the block,
        # and an override, which no block follows, keeps a bare marker an
        # empty footer.
        for title, body in (
            ("fix!: x", "Prose."),
            ("docs!: x", "Prose.\n\nRefs: #1"),
            ("fix: x", "Prose.\n\nBREAKING CHANGE: drops x"),
            ("feat: x", "Prose.\n\nBREAKING-CHANGE: drops x\nRefs: #1"),
            ("fix: x", self._override("fix: x", "Prose.\n\nBREAKING CHANGE:")),
            ("perf: x", self._override("perf: x", "Prose.\n\nBREAKING-CHANGE:\nRefs: #1")),
        ):
            with self.subTest(title=title, body=body):
                self.assertPasses(title, f"{body}\n\nUser-visible: yes")

    def test_a_breaking_change_only_a_trailing_footer_gives_fails_either_answer(self):
        # An entry with a type and "!", or a breaking-change marker with a
        # hash, among the trailing footers makes a breaking commit while it
        # ends the squash commit and is body text once the block follows:
        # the release is a plain one (release-please 17.6.0, checked
        # 2026-11-17 for each of these titles and bodies).
        needle = "reads this change as breaking only while the body's trailing footers end the squash commit"
        for title in ("fix: x", "feat: x", "perf: x", "revert: x"):
            for body in (
                "Prose.\n\nfeat!: y\n\nUser-visible: {}",
                "Prose.\n\nfeat!: y\nUser-visible: {}",
                "Prose.\n\nUser-visible: {}\nfix(api)!: y",
                "Prose.\n\nBREAKING CHANGE #12\n\nUser-visible: {}",
                "Prose.\n\nUser-visible: {}\nBREAKING CHANGE #12",
            ):
                for answer in ("yes", "no"):
                    with self.subTest(title=title, body=body, answer=answer):
                        self.assertFails(title, body.format(answer), needle)

    def test_a_breaking_change_the_block_keeps_passes(self):
        # A BREAKING CHANGE: note, on its own or after an entry it then
        # marks, "!" on the title, and an override all keep the release a
        # breaking one after the block (release-please 17.6.0, checked
        # 2026-11-17). A "!" entry that is not among the trailing footers is
        # not read at all, as written or after the block, so the title's
        # plain release passes.
        for title, body in (
            ("fix: x", "Prose.\n\nfeat: y\n\nBREAKING CHANGE: drops z"),
            ("fix: x", "Prose.\n\nBREAKING CHANGE: drops y"),
            ("fix!: x", "Prose."),
            ("feat!: x", "Prose.\n\nfeat: y\n\nBREAKING CHANGE: drops z"),
            ("fix: x", self._override("fix: x", "Prose.\n\nfeat!: y")),
            ("fix: x", "Prose.\n\nfeat!: y\n\nMore prose."),
        ):
            with self.subTest(title=title, body=body):
                self.assertPasses(title, f"{body}\n\nUser-visible: yes")

    def test_an_entry_only_a_trailing_footer_gives_fails_either_answer(self):
        # Under a title that releases on its own, an extra entry of a
        # released type that only the body's trailing footers give is
        # body text once the block follows, so it drops out of the
        # changelog, and a feat's bump with it (release-please 17.6.0,
        # checked 2026-11-17 for each of these titles and bodies).
        for title, body, kinds in (
            ("fix: x", "Prose.\n\nUser-visible: {}\nfeat: y", "feat entry as an extra changelog entry"),
            ("fix: x", "Prose.\n\nFeat: y\n\nUser-visible: {}", "Feat entry as an extra changelog entry"),
            ("fix!: x", "Prose.\n\nfeat!: y\n\nUser-visible: {}", "feat! entry as an extra changelog entry"),
            ("feat!: x", "Prose.\n\nfeat!: y\n\nUser-visible: {}", "feat! entry as an extra changelog entry"),
            ("fix: x", "Prose.\n\nfeat!:\n\nUser-visible: {}", "feat! entry as an extra changelog entry"),
            ("fix: x", "Prose.\n\nfeature: y\n\nUser-visible: {}", "feature entry as an extra changelog entry"),
            ("fix!: x", "Prose.\n\nchore!: y\n\nUser-visible: {}", "breaking entry as an extra changelog entry"),
            ("perf: x", "Prose.\n\nUser-visible: {}\nfeat: y\nfix(api): z",
             "feat and fix entries as extra changelog entries"),
            ("perf: x", "Prose.\n\nUser-visible: {}\nfeat: y\nfix: z\nrevert: w",
             "feat, fix and revert entries as extra changelog entries"),
        ):
            for answer in ("yes", "no"):
                with self.subTest(title=title, body=body, answer=answer):
                    self.assertFails(title, body.format(answer), f"Release Please reads the body's {kinds} only while")

    def test_the_dropped_entry_message_fits_the_entry(self):
        # A feat's bump is named only when a feat entry drops, and a
        # breaking change lost with its entry is not told to move to the
        # title, where the entry would still drop.
        tail = "Give each entry a paragraph of its own"
        self.assertFails("fix: x", "Prose.\n\nUser-visible: yes\nfeat: y", "and a feat entry's bump out of the version")
        code, out = self._run("perf: x", "Prose.\n\nUser-visible: yes\nfix: y")
        self.assertIn(tail, out)
        self.assertNotIn("bump", out)
        code, out = self._run("fix: x", "Prose.\n\nUser-visible: yes\nfeat!: y")
        self.assertIn("reads this change as breaking only while", out)
        self.assertNotIn("mark the title", out)
        self.assertIn("mark the title with !", self._run("fix: x", "Prose.\n\nBREAKING CHANGE #12\n\nUser-visible: yes")[1])
        # Under a feat title the bump stays; two entries of one type are
        # still plural.
        code, out = self._run("feat: x", "Prose.\n\nUser-visible: yes\nfeat: y")
        self.assertIn("the body's feat entry as an extra changelog entry", out)
        self.assertNotIn("bump", out)
        self.assertFails("fix: x", "Prose.\n\nUser-visible: yes\nfeat: a\nfeat: b",
                         "the body's feat entries as extra changelog entries")

    def test_an_entry_the_rewrap_makes_names_the_rewrap(self):
        # GitHub refills the long line, starting a line with "fix:", which
        # is an entry only while it ends the squash commit (release-please
        # 17.6.0 on the refilled text, checked 2026-11-17).
        line = "The parser change keeps the old behaviour for every caller that passes fix: the docs say so"
        self.assertFails("fix: x", f"Prose.\n\n{line}\n\nUser-visible: yes",
                         "GitHub's 72-column rewrap for the squash commit starts a line of the body with a fix entry")
        # A footer's indented continuation, read again as an entry, is the
        # author's own line, not the rewrap's.
        code, out = self._run("fix: x", "Prose.\n\nExample:\n\n    feat(api): add the endpoint\n\nUser-visible: yes")
        self.assertIn("Release Please reads the body's feat entry as an extra changelog entry", out)
        self.assertNotIn("rewrap", out)
        # With an entry the author wrote, the rewrap is still named.
        self.assertFails("fix: x", f"Prose.\n\n{line}\n\nUser-visible: yes\nfeat: z",
                         "GitHub's 72-column rewrap starts a line with the fix one: break the long line")

    def test_an_entry_the_block_keeps_passes(self):
        # An entry that opens a paragraph with a lowercase type is a commit
        # of its own wherever it stands, and a nested commit block, an
        # override and a footer of another type read the same either way
        # (release-please 17.6.0, checked 2026-11-17).
        for title, body in (
            ("fix: x", "Prose.\n\nfix: also y"),
            ("fix: x", "Prose.\n\nfeat: y\n\nMore prose."),
            ("fix!: x", "Prose.\n\nfeat: y\n\nBREAKING CHANGE: drops z"),
            ("fix!: x", "Prose.\n\nchore: y\n\nBREAKING CHANGE: drops z"),
            ("fix: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfeat: y\nEND_NESTED_COMMIT"),
            ("fix: x", "Prose.\n\nBEGIN_NESTED_COMMIT\nfeat!: y\nEND_NESTED_COMMIT"),
            ("fix: x", self._override("fix: x", "Prose.\n\nfeat: y")),
            ("fix: x", "Prose.\n\nchore: y"),
            ("fix: x", "Prose.\n\nRefs: #1"),
        ):
            with self.subTest(title=title, body=body):
                self.assertPasses(title, f"{body}\n\nUser-visible: yes")

    def test_a_version_the_block_changes_fails(self):
        # Without the block the title's own footer sets 1.0.0; after it,
        # the nested commit's 2.0.0 is the first Release-As note.
        nested = "Release-As: 1.0.0\n\nBEGIN_NESTED_COMMIT\nchore: y\n\nRelease-As: 2.0.0\nEND_NESTED_COMMIT"
        self.assertFails("feat: x", f"{nested}\n\nUser-visible: yes", "proposes another version")

    def test_the_block_compares_the_full_normalized_version(self):
        nested = "BEGIN_NESTED_COMMIT\nchore: y\n\nRelease-As: {}\nEND_NESTED_COMMIT"
        body = "Release-As: v1.0.0-rc.1+alpha\n\n" + nested + "\n\nUser-visible: yes"
        for version in ("1.0.0-rc.2+alpha", "1.0.0-rc.1+beta"):
            with self.subTest(version=version):
                self.assertFails("feat: x", body.format(version), "proposes another version")
        self.assertPasses("feat: x", body.format("1.0.0-rc.1+alpha"))

    def test_a_retained_mixed_case_feat_keeps_the_version_bump(self):
        body = "BEGIN_NESTED_COMMIT\nFeat: retained\nEND_NESTED_COMMIT\n\nWhy\nfeat: dropped"
        code, out = self._run("fix: x", f"User-visible: yes\n\n{body}")
        self.assertNotEqual(code, 0, out)
        self.assertIn("drops out of the changelog", out)
        self.assertNotIn("bump out of the version", out)

    def test_a_retained_release_as_controls_the_version_when_a_feat_drops(self):
        nested = "BEGIN_NESTED_COMMIT\nchore: publish\n\nRelease-As: 1.2.3\nEND_NESTED_COMMIT"
        for kind in ("feat", "Feat"):
            with self.subTest(kind=kind):
                extra = f"Why\n{kind}: dropped"
                code, out = self._run("fix: update storage", f"User-visible: yes\n\n{nested}\n\n{extra}")
                self.assertNotEqual(code, 0, out)
                self.assertIn(f"the body's {kind} entry as an extra changelog entry", out)
                self.assertIn("drops out of the changelog", out)
                self.assertNotIn("bump out of the version", out)
                self.assertFails("fix: update storage", f"User-visible: yes\n\n{extra}",
                                 "and a feat entry's bump out of the version")

    def test_a_retained_release_as_keeps_the_version_when_breaking_status_changes(self):
        nested = "BEGIN_NESTED_COMMIT\nchore: publish\n\nRelease-As: 1.2.3\nEND_NESTED_COMMIT"
        for footer, change, consequence in (
            ("BREAKING CHANGE:", "reads this change as breaking only once", "a minor bump"),
            ("docs!: drop API", "reads this change as breaking only while", "drops out of the version"),
        ):
            with self.subTest(footer=footer):
                body = f"User-visible: yes\n\n{nested}\n\nWhy\n{footer}"
                code, out = self._run("fix: update storage", body)
                self.assertNotEqual(code, 0, out)
                self.assertIn(change, out)
                self.assertNotIn(consequence, out)
                self.assertNotIn("the release is a plain one", out)
                self.assertNotIn("1.2.3", out)
                self.assertFails("fix: update storage", f"User-visible: yes\n\nWhy\n{footer}", consequence)

    def test_scope_recovery_does_not_silently_replace_a_migration_note(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for continuation in ("f(g(x))", "\nf(g(x))", "f(g(x))\n  last", "  prior\nf(g(x))",
                                 "f(g(x))\nRefs: fixed"):
                with self.subTest(marker=marker, continuation=continuation):
                    body = f"{marker}: keep the migration guidance\n{continuation}"
                    code, out = self._run("fix: x", f"User-visible: yes\n\n{body}")
                    self.assertNotEqual(code, 0, out)
                    self.assertIn("replace the breaking-change note with a continuation", out)
                    self.assertNotIn("keep the migration guidance", out)

    def test_scope_recovery_can_replace_a_migration_note_in_explicit_commit_messages(self):
        for begin, end in (("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                           ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
            for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
                with self.subTest(begin=begin, marker=marker):
                    message = f"{begin}\nfix: x\n\n{marker}: keep the migration guidance\nf(g(x))\n{end}"
                    self.assertFails("fix: x", f"User-visible: yes\n\n{message}",
                                     "replace the breaking-change note with a continuation")

    def test_scope_recovery_preserves_an_earlier_migration_note(self):
        guidance = "keep the migration guidance"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            earlier = f"{marker}: {guidance}"
            for gap, footer in (("\n\nWhy\n\n", ""), ("\n", ""), ("\n", " f(g(x))"),
                                ("\n  keep these details\n", ""), ("\n\nWhy\n\n", " newer wording")):
                for begin, end in (("", ""), ("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                                   ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                    with self.subTest(marker=marker, gap=gap, footer=footer, begin=begin):
                        prefix = f"{begin}\nfix: x\n\n" if begin else ""
                        suffix = f"\n{end}" if end else ""
                        body = f"User-visible: yes\n\n{prefix}{earlier}{gap}{marker}:{footer}\n"
                        code, out = self._run("fix: x", body + "f(g(x))" + suffix)
                        self.assertNotEqual(code, 0, out)
                        self.assertIn("replace the breaking-change note with a continuation", out)
                        self.assertNotIn(guidance, out)
                        self.assertPasses("fix: x", body + "f (g(x))" + suffix)

    def test_scope_recovery_does_not_drop_inline_migration_guidance(self):
        guidance = "Migrate to v2"
        inline = f"Docs: BREAKING-CHANGE: {guidance}"
        for before, after in ((f"{inline}\nBREAKING CHANGE:\n", ""),
                              (f"{inline}\n", ""),
                              (f"{inline}\n", "\nBREAKING CHANGE: Secondary note")):
            for begin, end in (("", ""), ("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                               ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                with self.subTest(before=before, after=after, begin=begin):
                    prefix = f"{begin}\nfix: x\n\n" if begin else ""
                    suffix = f"\n{end}" if end else ""
                    body = f"User-visible: yes\n\n{prefix}{before}"
                    code, out = self._run("fix: x", body + "f(g(x))" + after + suffix)
                    self.assertNotEqual(code, 0, out)
                    self.assertIn("or drop it", out)
                    self.assertIn("Add a space before the first parenthesis of each scope-like example line", out)
                    self.assertIn("one nonempty BREAKING CHANGE: note after the examples.", out)
                    self.assertNotIn("Move that line", out)
                    self.assertNotIn(guidance, out)
                    self.assertPasses("fix: x", body + "f (g(x))" + after + suffix)

    def test_scope_recovery_keeps_safe_inline_migration_guidance(self):
        for body in (
            "Migration — BREAKING-CHANGE: Migrate to v2\nBREAKING CHANGE:\nf(g(x))",
            "Docs: BREAKING-CHANGE: Migrate to v2\nBREAKING CHANGE:\n  f(g(x))",
            "Docs: BREAKING-CHANGE: f(g(x))\nBREAKING CHANGE:\nf(g(x))",
            "BREAKING CHANGE: Migrate to v2\n\nWhy\n\nDocs: BREAKING-CHANGE: Migrate to v2\nf(g(x))",
            "Docs: BREAKING-CHANGE:\nBREAKING CHANGE:\nf(g(x))",
            "Docs: BREAKING-CHANGE:\nf(g(x))",
            "Docs: BREAKING-CHANGE:\nf(g(x))\n\nAnother sentence\nBREAKING CHANGE:\ng(h(i))",
        ):
            with self.subTest(body=body):
                self.assertPasses("fix: x", self._override("fix: x", body) + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_guidance_that_survives_in_the_fallback(self):
        for earlier, footer in (("BREAKING CHANGE: Migrate to v2\n\n", "BREAKING CHANGE:"),
                                ("", "BREAKING CHANGE: Migrate to v2"),
                                ("", "BREAKING CHANGE:\n  Migrate to v2")):
            for fallback_version in (2, 3):
                with self.subTest(earlier=earlier, footer=footer, fallback_version=fallback_version):
                    message = (
                        f"{earlier}Migration — BREAKING-CHANGE: Migrate to v{fallback_version}\n"
                        f"{footer}\nf(g(x))"
                    )
                    body = self._override("fix: upgrade", message) + "\n\nUser-visible: yes"
                    if fallback_version == 2:
                        self.assertPasses("fix: upgrade", body)
                    else:
                        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_checks_authored_guidance_between_repairs(self):
        guidance = "Migrate to v2"
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for value, fallback in (("", ""), (" h(i(j))", ""),
                                    ("", "Migration — BREAKING-CHANGE: Migrate to v3\n")):
                for begin, end in (("", ""), ("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                                   ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                    with self.subTest(marker=marker, value=value, fallback=fallback, begin=begin):
                        wrapper = f"{begin}\nfix: upgrade\n\n" if begin else ""
                        tail = f"\n{end}" if end else ""
                        body = f"{wrapper}{fallback}{marker}:{value}\nf(g(x))\n  {guidance}\nh(i(j)){tail}"
                        code, out = self._run("fix: upgrade", f"{body}\n\nUser-visible: yes")
                        self.assertNotEqual(code, 0, out)
                        self.assertIn(reason, out)
                        self.assertIn("one nonempty BREAKING CHANGE: note after the examples.", out)
                        self.assertNotIn(guidance, out)

    def test_scope_recovery_detects_lost_guidance_across_a_blank_continuation(self):
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for blank in ("", "  ", "\t", " \t "):
                for note in (
                    f"{marker}: Migrate to v2",
                    f"{marker}:\n  Migrate to v2",
                    f"{marker}: h(i(j))\nf(g(x))\n  Migrate to v2",
                    f"{marker}:\nf(g(x))\n  Migrate to v2",
                ):
                    with self.subTest(note=note, blank=blank):
                        message = f"{note}\n{blank}\nh(i(j))"
                        body = self._override("fix: upgrade", message)
                        self.assertFails("fix: upgrade", body + "\n\nUser-visible: yes", reason)

                lost = f"{marker}: Migrate to v2\n  h(i(j))\n{blank}\nh(i(j))"
                self.assertFails("fix: upgrade", self._override("fix: upgrade", lost) + "\n\nUser-visible: yes",
                                 reason)
                for note in (
                    f"{marker}: h(i(j))\n  h(i(j))\n{blank}\nh(i(j))",
                    f"{marker}: Migrate to v2\n{blank}\n  h(i(j))",
                    f"{marker}: Migrate to v2\n{blank}\nf(g(x))\n  Migrate to v2",
                    f"{marker}:\n  Migrate to v2\n{blank}\nf(g(x))\n  Migrate to v2",
                ):
                    with self.subTest(note=note, blank=blank):
                        body = self._override("fix: upgrade", note)
                        self.assertPasses("fix: upgrade", body + "\n\nUser-visible: yes")

    def test_scope_recovery_detects_note_promotion_under_a_following_footer(self):
        reason = "replace the breaking-change note with a continuation"

        def body(message):
            return self._override("fix: upgrade", message) + "\n\nUser-visible: yes"

        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for following in ("Docs: example", "Refs: follow up"):
                with self.subTest(marker=marker, following=following):
                    opener = f"{marker}: Migrate to the replacement endpoint.\n"
                    rest = f"  Restart the service.\n{following}\n"
                    self.assertFails("fix: upgrade", body(opener + rest + "f(g(x))"), reason)
                    self.assertPasses("fix: upgrade", body(opener + rest + "f (g(x))"))
                    self.assertPasses("fix: upgrade", body(opener + rest + "  f(g(x))"))
                    repeated = f"{marker}: Use v2.\n  Move customer data.\n  Use v2.\n{following}\n"
                    self.assertFails("fix: upgrade", body(repeated + "f(g(x))"), reason)
                    self.assertPasses("fix: upgrade", body(repeated + "f (g(x))"))
                    self.assertPasses("fix: upgrade", body(repeated + "  f(g(x))"))
                    retained = "Migration — BREAKING-CHANGE: Move customer data.\n"
                    self.assertFails("fix: upgrade", body(retained + repeated + "f(g(x))"), reason)
                    detached = repeated.replace("\n  Use v2.\n", "\n\n  Use v2.\n")
                    self.assertPasses("fix: upgrade", body(retained + detached + "f(g(x))"))
                    same = f"{marker}: Restart the service.\n" + rest
                    self.assertFails("fix: upgrade", body(same + "f(g(x))"), reason)
                    self.assertPasses("fix: upgrade", body(same + "f (g(x))"))
                    detached_footer = same.replace(f"\n{following}\n", f"\n\n{following}\n")
                    self.assertPasses("fix: upgrade", body(detached_footer + "f(g(x))"))
                    fallback = "Migration — BREAKING-CHANGE: Migrate to the replacement endpoint.\n"
                    self.assertFails("fix: upgrade", body(fallback + opener + rest + "f(g(x))"), reason)
                    fallback = "Migration — BREAKING-CHANGE: Restart the service.\n"
                    ordered = opener + "  Restart the service.\n\n  Migrate to the replacement endpoint.\n"
                    self.assertPasses("fix: upgrade", body(fallback + ordered + following + "\nf(g(x))"))

    def test_scope_recovery_checks_only_the_body_notes_first_paragraph_on_promotion(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for instructions, retained in (
                ("\n  Example only.\n  Use v2.", True),
                ("  Use v2.\n\n  Example only.\n\n  Use v2.", True),
                ("  Move customer data.\n\n  Use v2.", False),
                (" \t \n  Move customer data.\n  Use v2.", False),
            ):
                with self.subTest(marker=marker, instructions=instructions):
                    message = f"{marker}: Use v2.\n{instructions}\nRefs: #1\nf(g(x))"
                    body = self._override("fix: upgrade", message) + "\n\nUser-visible: yes"
                    if retained:
                        self.assertPasses("fix: upgrade", body)
                    else:
                        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_retains_a_body_note_across_an_ordinary_footer(self):
        for example in ("f(g(x))", "  f(g(x))", "f (g(x))"):
            with self.subTest(example=example):
                message = f"BREAKING CHANGE: Use v2\nImportant\nRefs: follow up\n{example}"
                body = self._override("fix: upgrade", message) + "\n\nUser-visible: yes"
                self.assertPasses("fix: upgrade", body)

    def test_scope_recovery_detects_guidance_lost_before_an_authored_final_line(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for gap in ("\n", "\n\n"):
                with self.subTest(marker=marker, gap=gap):
                    prefix = f"{marker}: Initial note\n  Stage 1{gap}"
                    suffix = "\n  Stage 2"
                    body = self._override("fix: upgrade", prefix + "f(g(x))" + suffix)
                    self.assertFails("fix: upgrade", body + "\n\nUser-visible: yes",
                                     "replace the breaking-change note with a continuation")
                    spaced = self._override("fix: upgrade", prefix + "f (g(x))" + suffix)
                    self.assertPasses("fix: upgrade", spaced + "\n\nUser-visible: yes")
                    empty = self._override("fix: upgrade", f"{marker}:\n  Stage 1{gap}f(g(x))" + suffix)
                    self.assertPasses("fix: upgrade", empty + "\n\nUser-visible: yes")
                    duplicate = self._override("fix: upgrade", f"{marker}: Initial note\n  f(g(x)){gap}f(g(x))")
                    # The automatic final line repeats an authored
                    # continuation, while the opening guidance still disappears.
                    self.assertFails("fix: upgrade", duplicate + "\n\nUser-visible: yes",
                                     "replace the breaking-change note with a continuation")
                    repeated = duplicate.replace("Initial note", "f(g(x))")
                    self.assertPasses("fix: upgrade", repeated + "\n\nUser-visible: yes")

    def test_repeated_continuation_cannot_hide_lost_migration_guidance(self):
        reason = "replace the breaking-change note with a continuation"
        for begin, end in (("", ""), ("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                           ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
            for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
                for gap in ("\n", "\n\n", "\n \t \n"):
                    with self.subTest(begin=begin, marker=marker, gap=gap):
                        prefix = f"{begin}\nfix: upgrade\n\n" if begin else ""
                        suffix = f"\n{end}" if end else ""
                        start = f"User-visible: yes\n\n{prefix}{marker}: "
                        opening = "Back up the database."
                        repeated = "Rebuild the search index."
                        for final in (repeated, "Check the backup."):
                            body = f"{start}{opening}\n  {repeated}{gap}oldApi(newApi())\n  {final}{suffix}"
                            self.assertFails("fix: upgrade", body, reason)
                            self.assertPasses("fix: upgrade", body.replace("oldApi(", "oldApi ("))
                        safe = f"{start}{repeated}\n  {repeated}{gap}oldApi(newApi())\n  {repeated}{suffix}"
                        self.assertPasses("fix: upgrade", safe)

    def test_scope_recovery_treats_hash_form_as_a_reference(self):
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            with self.subTest(marker=marker):
                authored = f"{marker} #12\n  Rebuild the search index.\noldApi(newApi())"
                kept = self._override("fix: upgrade", authored + "\n  Rebuild the search index.")
                self.assertPasses("fix: upgrade", kept + "\n\nUser-visible: yes")
                for final in ("", "\n  Verify the backup."):
                    lost = self._override("fix: upgrade", authored + final)
                    self.assertFails("fix: upgrade", lost + "\n\nUser-visible: yes", reason)

    def test_scope_recovery_preserves_opening_sentence_in_authored_continuation(self):
        reason = "replace the breaking-change note with a continuation"

        def body(opening, continuation):
            note = f"BREAKING CHANGE: {opening}\n  {continuation}\noldApi(newApi())\n  {continuation}"
            return self._override("fix: upgrade", note) + "\n\nUser-visible: yes"

        opening = "Back up the database."
        self.assertPasses("fix: upgrade", body(opening, opening))
        self.assertFails("fix: upgrade", body(opening, "Back up the database. Verify the backup."), reason)
        self.assertFails("fix: upgrade", body(opening, "Verify the backup. Back up the database."), reason)
        self.assertFails("fix: upgrade", body("Use API v2", "Use API v20."), reason)
        self.assertFails("fix: upgrade", body("Use API v2", "Use API v2 only after reboot."), reason)
        self.assertFails("fix: upgrade", body("Use API v2.", "Use API v2.1."), reason)

        # A line added by scope recovery is no substitute for authored guidance.
        automatic = "BREAKING CHANGE: oldApi(newApi()).\noldApi(newApi()). Rebuild the index."
        self.assertFails("fix: upgrade", self._override("fix: upgrade", automatic) + "\n\nUser-visible: yes",
                         reason)

    def test_scope_recovery_preserves_consolidated_authored_guidance(self):
        for opening, earlier, final, retained in (
            ("Back up the database.", "  Verify the backup.\n", "Back up the database. Verify the backup.", True),
            ("Back up the database.", "  Verify the backup.\n  Record confirmation.\n",
             "Back up the database. Verify the backup. Record confirmation.", True),
            ("Back up the database.", "  Verify the backup.\n",
             "Back up the database. Verify the backup. Record confirmation.", False),
            ("Back up the database.", "  Use API v2\n",
             "Back up the database. Use API v2 only after reboot.", False),
            ("Back up the", "  database.\n", "Back up the database.", True),
            ("Back up the database. Verify the backup.", "  Verify the backup.\n",
             "Back up the database. Verify the backup.", False),
            ("Back up the database.", "\n", "Back up the database. Verify the backup.", False),
        ):
            with self.subTest(opening=opening, earlier=earlier, final=final):
                note = f"BREAKING CHANGE: {opening}\n{earlier}  {final}\noldApi(newApi())\n  {final}"
                body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
                if retained:
                    self.assertPasses("fix: upgrade", body)
                else:
                    self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

        note = "BREAKING CHANGE: Back up the database.\n\noldApi(newApi())\n  Back up the database. Verify the backup."
        self.assertFails("fix: upgrade", self._override("fix: upgrade", note) + "\n\nUser-visible: yes",
                         "replace the breaking-change note with a continuation")

        # Seeing both instructions in reverse order cannot preserve their ordering.
        reordered = (
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n"
            "  Verify the backup. Back up the database.\noldApi(newApi())\n"
            "  Verify the backup. Back up the database."
        )
        self.assertFails("fix: upgrade", self._override("fix: upgrade", reordered) + "\n\nUser-visible: yes",
                         "replace the breaking-change note with a continuation")

    def test_scope_recovery_keeps_quoted_and_unicode_openings_literal(self):
        for opening, addition in (
            ('The API returns "no results."', " Handle the empty list."),
            ("The API returns “no results.”", " Handle the empty list."),
            ("Die API meldet „keine Treffer.“", " Behandle die leere Liste."),
            ("L’API répond «\u202faucun résultat.\u202f»", " Traitez la liste vide."),
            ("データベースをバックアップします。", " 再起動します。"),
            ("「データベースをバックアップします。」", "再起動します。"),
        ):
            with self.subTest(opening=opening):
                exact = f"BREAKING CHANGE: {opening}\n  {opening}\noldApi(newApi())\n  {opening}"
                self.assertPasses("fix: upgrade", self._override("fix: upgrade", exact) + "\n\nUser-visible: yes")
                expanded = (
                    f"BREAKING CHANGE: {opening}\n  {opening}{addition}\noldApi(newApi())\n  {opening}{addition}"
                )
                self.assertFails("fix: upgrade", self._override("fix: upgrade", expanded) + "\n\nUser-visible: yes",
                                 "replace the breaking-change note with a continuation")

    def test_scope_recovery_preserves_internal_spaces(self):
        for quote in ("`", '"'):
            opening = f"Pass {quote}a  b{quote} to the migration."
            for kept, retained in ((opening, True), (opening.replace("a  b", "a b"), False)):
                with self.subTest(quote=quote, kept=kept):
                    note = f"BREAKING CHANGE: {opening}\n  {kept}\noldApi(newApi())\n  {kept}"
                    body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
                    if retained:
                        self.assertPasses("fix: upgrade", body)
                    else:
                        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_rejects_an_incomplete_step_match(self):
        reason = "replace the breaking-change note with a continuation"
        for opening, continuation, final in (
            ("First restart the service.", "restart the service.", "First restart the service."),
            ("Back up the database. Once the backup is", "Once the backup is",
             "Back up the database. Once the backup is"),
            ("Use API v2", "", "Use API v2 only after reboot."),
        ):
            with self.subTest(opening=opening):
                note = f"BREAKING CHANGE: {opening}\n"
                if continuation:
                    note += f"  {continuation}\n"
                note += f"oldApi(newApi())\n  {final}"
                self.assertFails("fix: upgrade", self._override("fix: upgrade", note) + "\n\nUser-visible: yes",
                                 reason)

    def test_scope_recovery_requires_the_selected_note_before_the_inline_fallback(self):
        reason = "replace the breaking-change note with a continuation"
        opening = "BREAKING CHANGE: Back up the database.\n  Rebuild the search index.\n"
        for fallback in ("Back up the database. Verify the backup.", "Skip the backup. Back up the database."):
            with self.subTest(fallback=fallback):
                note = f"Migration — BREAKING-CHANGE: {fallback}\n{opening}oldApi(newApi())\n"
                note += "  Rebuild the search index."
                self.assertFails("fix: upgrade", self._override("fix: upgrade", note) + "\n\nUser-visible: yes",
                                 reason)

        original = (
            "Migration — BREAKING-CHANGE: Back up the database\n"
            "BREAKING CHANGE: Back up the database\n  Rebuild the search index.\n"
            "oldApi(newApi())\n  Rebuild the search index."
        )
        self.assertFails("fix: upgrade", self._override("fix: upgrade", original) + "\n\nUser-visible: yes", reason)
        ordered = (
            "Migration — BREAKING-CHANGE: Rebuild the search index.\n"
            "BREAKING CHANGE: Back up the database\n  Rebuild the search index.\n\n"
            "oldApi(newApi())\n  Back up the database"
        )
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", ordered) + "\n\nUser-visible: yes")

    def test_scope_recovery_empty_note_can_select_whitespace_after_authored_text(self):
        reason = "replace the breaking-change note with a continuation"
        no_authored_text = "BREAKING CHANGE:\noldApi(newApi())\n  \nRefs: follow up"
        body = self._override("fix: upgrade", no_authored_text) + "\n\nUser-visible: yes"
        self.assertFails("fix: upgrade", body, reason)
        original = (
            "Migration — BREAKING-CHANGE: Keep the migration guidance.\n"
            "BREAKING CHANGE:\n  Example output.\noldApi(newApi())\n  Example output.\n  \nRefs: follow up"
        )
        self.assertFails("fix: upgrade", self._override("fix: upgrade", original) + "\n\nUser-visible: yes", reason)
        for blank in ("  ", "  \u2003"):
            note = (
                "BREAKING CHANGE:\n  Back up the database.\noldApi(newApi())\n"
                f"  Back up the database.\n{blank}\nRefs: follow up"
            )
            for fallback, retained in (("", False), ("Restart the client.", False), ("Back up the database.", True)):
                with self.subTest(blank=blank, fallback=fallback):
                    prefix = f"Migration — BREAKING-CHANGE: {fallback}\n" if fallback else ""
                    body = self._override("fix: upgrade", prefix + note) + "\n\nUser-visible: yes"
                    if retained:
                        self.assertPasses("fix: upgrade", body)
                    else:
                        self.assertFails("fix: upgrade", body, reason)

    def test_scope_recovery_can_select_whitespace_under_a_hash_without_an_original_note(self):
        note = "BREAKING CHANGE #\n  Example output.\noldApi(newApi())\n  Example output.\n  \nRefs: follow up"
        body = self._override("docs: update", note)
        self.assertPasses("docs: update", body + "\n\nUser-visible: no")
        self.assertFails("docs: update", body + "\n\nUser-visible: yes", "will not release this change")

    def test_scope_recovery_preserves_raw_breaking_status_of_blank_hash_continuations(self):
        for blank, answer in (("  ", "no"), ("  \u2003", "yes")):
            with self.subTest(blank=blank):
                note = f"BREAKING CHANGE #12\noldApi(newApi())\n{blank}\nRefs: follow up"
                body = self._override("docs: update", note)
                reason = "replace the breaking-change note with a continuation"
                for response in ("yes", "no"):
                    self.assertFails("docs: update", body + f"\n\nUser-visible: {response}", reason)
                spaced = body.replace("oldApi(", "oldApi (")
                self.assertPasses("docs: update", spaced + "\n\nUser-visible: no")
                self.assertFails("docs: update", spaced + "\n\nUser-visible: yes", "will not release this change")
                empty = body.replace(" #12", " #")
                self.assertPasses("docs: update", empty + f"\n\nUser-visible: {answer}")

    def test_scope_recovery_distinguishes_breaking_status_from_blank_note_text(self):
        reason = "replace the breaking-change note with a continuation"
        for guidance in ("", "  Back up the database.\n"):
            for blank in ("  ", "  \u2003"):
                with self.subTest(guidance=guidance, blank=blank):
                    note = f"BREAKING CHANGE:\n{guidance}\noldApi(newApi())\n{blank}\nRefs: follow up"
                    body = self._override("docs!: upgrade", note) + "\n\nUser-visible: yes"
                    if guidance or blank == "  ":
                        self.assertFails("docs: upgrade", body, reason)
                    else:
                        self.assertPasses("docs: upgrade", body)

    def test_scope_recovery_preserves_nonconsecutive_occurrences_of_the_same_step(self):
        steps = "Snapshot the database. Migrate the database."
        authored = "BREAKING CHANGE: Snapshot the database.\n  Migrate the database.\n  Snapshot the database.\n"
        for final, retained in ((steps, False), (steps + " Snapshot the database.", True)):
            with self.subTest(final=final):
                note = f"{authored}  {final}\noldApi(newApi())\n  {final}"
                body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
                if retained:
                    self.assertPasses("fix: upgrade", body)
                else:
                    self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_does_not_reuse_one_exact_note_for_two_steps(self):
        reason = "replace the breaking-change note with a continuation"
        start = (
            "BREAKING CHANGE: Snapshot the database.\n  Migrate the database.\n"
            "  Snapshot the database.\noldApi(newApi())\n  "
        )
        lost = "Migration — BREAKING-CHANGE: Migrate the database.\n" + start + "Snapshot the database."
        self.assertFails("fix: upgrade", self._override("fix: upgrade", lost) + "\n\nUser-visible: yes", reason)
        consolidated = (
            "Migration — BREAKING-CHANGE: Snapshot the database.\n" + start +
            "Snapshot the database. Migrate the database."
        )
        self.assertFails("fix: upgrade", self._override("fix: upgrade", consolidated) + "\n\nUser-visible: yes",
                         reason)
        detached = consolidated.replace("\noldApi(", "\n\noldApi(")
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", detached) + "\n\nUser-visible: yes")

    def test_scope_recovery_preserves_hash_marker_prose_after_a_numeric_reference(self):
        reason = "replace the breaking-change note with a continuation"
        guidance = "Back up the database."
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            with self.subTest(marker=marker):
                note = f"{marker} #12 {guidance}\noldApi(newApi())\n  "
                for final in ("", "Rebuild the search index."):
                    lost = self._override("fix: upgrade", (note + final).rstrip())
                    self.assertFails("fix: upgrade", lost + "\n\nUser-visible: yes", reason)
                kept = self._override("fix: upgrade", note + guidance)
                self.assertAmbiguousRecovery(kept + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_hash_references_with_an_inline_fallback(self):
        prefix = "Migration — BREAKING-CHANGE: Keep the migration guidance.\nBREAKING CHANGE #12\n"
        for body in ("oldApi(newApi())",
                     "  Rebuild the search index.\noldApi(newApi())\n  Rebuild the search index."):
            with self.subTest(body=body):
                note = self._override("fix: upgrade", prefix + body)
                if body.startswith("oldApi("):
                    self.assertAmbiguousRecovery(note + "\n\nUser-visible: yes")
                else:
                    self.assertPasses("fix: upgrade", note + "\n\nUser-visible: yes")

    def test_scope_recovery_does_not_treat_a_colon_note_number_as_a_reference(self):
        note = "BREAKING CHANGE: 2 servers must be backed up.\noldApi(newApi())\n  servers must be backed up."
        body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_keeps_the_original_hash_footer_value(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            with self.subTest(marker=marker):
                note = f"{marker} #12 Back up the database.\nRefs: follow up\noldApi(newApi())"
                self.assertPasses("fix: upgrade", self._override("fix: upgrade", note) + "\n\nUser-visible: yes")

    def test_scope_recovery_matches_duplicate_inline_guidance_against_a_hash_footer(self):
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            with self.subTest(marker=marker):
                note = f"{marker} #12 Back up the database.\nRefs: follow up\noldApi(newApi())"
                kept = self._override("fix: upgrade", "Docs: BREAKING-CHANGE: Back up the database.\n" + note)
                self.assertAmbiguousRecovery(kept + "\n\nUser-visible: yes")
                lost = self._override("fix: upgrade", "Docs: BREAKING-CHANGE: Save the audit logs.\n" + note)
                self.assertFails("fix: upgrade", lost + "\n\nUser-visible: yes", reason)

    def test_scope_recovery_keeps_numbers_in_the_selected_prose(self):
        guidance = "2 servers must be backed up."
        prefix = f"Docs: BREAKING-CHANGE: {guidance}\n"
        attached = f"BREAKING CHANGE: {guidance}\nRefs: follow up\noldApi(newApi())"
        self.assertAmbiguousRecovery(self._override("fix: upgrade", prefix + attached) + "\n\nUser-visible: yes")
        for note in (
            attached.replace("\nRefs:", "\n\nRefs:"),
            f"BREAKING CHANGE #12\n  {guidance}\noldApi(newApi())\n  {guidance}",
        ):
            with self.subTest(note=note):
                body = self._override("fix: upgrade", prefix + note) + "\n\nUser-visible: yes"
                self.assertPasses("fix: upgrade", body)

    def test_scope_recovery_preserves_order_across_markers_in_one_paragraph(self):
        reason = "replace the breaking-change note with a continuation"
        first = "BREAKING CHANGE: Back up the database."
        fallback = "Migration — BREAKING-CHANGE: Back up the database.\n"
        end = "\nRefs: follow up\noldApi(newApi())"
        for last in ("BREAKING CHANGE: Then verify the backup.", "BREAKING CHANGE:\n  Then verify the backup."):
            with self.subTest(last=last):
                adjacent = self._override("fix: upgrade", fallback + first + "\n" + last + end)
                self.assertFails("fix: upgrade", adjacent + "\n\nUser-visible: yes", reason)
                detached = self._override("fix: upgrade", fallback + first + "\n\n" + last + end)
                self.assertPasses("fix: upgrade", detached + "\n\nUser-visible: yes")
                ordered = (
                    "Migration — BREAKING-CHANGE: Then verify the backup.\n" + first + "\n" + last +
                    "\n\noldApi(newApi())\n  Back up the database."
                )
                self.assertPasses("fix: upgrade", self._override("fix: upgrade", ordered) + "\n\nUser-visible: yes")

        # The inline fallback keeps the earlier note, including its indent,
        # while the detached marker keeps a different instruction.
        separate = (
            "Migration — BREAKING-CHANGE: Back up the database.   Verify the backup.\n"
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n\n"
            "BREAKING CHANGE: Upgrade client configuration.\nRefs: follow up\noldApi(newApi())"
        )
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", separate) + "\n\nUser-visible: yes")

    def test_scope_recovery_preserves_an_earlier_markers_authored_continuation_order(self):
        reason = "replace the breaking-change note with a continuation"
        first = "BREAKING CHANGE:\n  Back up the database."
        last = "BREAKING CHANGE: Then verify the backup."
        fallback = "Migration — BREAKING-CHANGE: Back up the database.\n"
        end = "\nRefs: follow up\noldApi(newApi())"
        adjacent = self._override("fix: upgrade", fallback + first + "\n" + last + end)
        self.assertFails("fix: upgrade", adjacent + "\n\nUser-visible: yes", reason)
        detached = self._override("fix: upgrade", fallback + first + "\n\n" + last + end)
        self.assertPasses("fix: upgrade", detached + "\n\nUser-visible: yes")
        ordered = (
            "Migration — BREAKING-CHANGE: Then verify the backup.\n" + first + "\n" + last +
            "\n\noldApi(newApi())\n  Back up the database."
        )
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", ordered) + "\n\nUser-visible: yes")

    def test_scope_recovery_compares_literal_prose_but_skips_repaired_examples(self):
        note = (
            "BREAKING CHANGE: 2 servers must be backed up.\noldApi(newApi())\n"
            "BREAKING CHANGE notes matter.\nDocs: Record the migration identifier.\n"
            "BREAKING CHANGE: Verify the backup.\nolderApi(newApi())\n"
            "  2 servers must be backed up. BREAKING CHANGE notes matter. "
            "Docs: Record the migration identifier. Verify the backup."
        )
        body = self._override("fix: upgrade", note)
        self.assertAmbiguousRecovery(body + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_authored_guidance_after_an_empty_middle_marker(self):
        reason = "replace the breaking-change note with a continuation"
        note = "BREAKING CHANGE: Use v2.\nBREAKING CHANGE:\n  Back up the database.\nBREAKING CHANGE: Use v2."
        lost = self._override("fix: upgrade", note + "\nRefs: follow up\noldApi(newApi())")
        self.assertFails("fix: upgrade", lost + "\n\nUser-visible: yes", reason)
        kept = self._override(
            "fix: upgrade", note + "\n\noldApi(newApi())\n  Use v2. Back up the database. Use v2."
        )
        self.assertAmbiguousRecovery(kept + "\n\nUser-visible: yes")

    def test_scope_recovery_rejects_lost_inline_guidance_even_if_a_step_matches(self):
        reason = "replace the breaking-change note with a continuation"
        note = (
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n"
            "oldApi(newApi())\n  Back up the database. Verify the backup."
        )
        for inline, retained in (("Verify the backup.", True), ("Verify", False), ("Record the audit output.", False)):
            with self.subTest(inline=inline):
                body = self._override("fix: upgrade", f"Docs: BREAKING-CHANGE: {inline}\n{note}")
                if retained:
                    self.assertAmbiguousRecovery(body + "\n\nUser-visible: yes")
                else:
                    self.assertFails("fix: upgrade", body + "\n\nUser-visible: yes", reason)

    def test_scope_recovery_does_not_move_a_middle_step_into_the_fallback(self):
        reason = "replace the breaking-change note with a continuation"
        steps = "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n  Only then apply the migration.\n"
        example = "\noldApi(newApi())\n  "
        reversed_note = (
            "Migration — BREAKING-CHANGE: Verify the backup.\n" + steps + example +
            "Back up the database. Only then apply the migration."
        )
        self.assertFails("fix: upgrade", self._override("fix: upgrade", reversed_note) + "\n\nUser-visible: yes",
                         reason)
        fallback = "Migration — BREAKING-CHANGE: Only then apply the migration.\n"
        ordered = fallback + steps + example + "Back up the database. Verify the backup."
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", ordered) + "\n\nUser-visible: yes")
        detail = "Check the disk space."
        unproved = ordered + f" {detail}"
        self.assertFails("fix: upgrade", self._override("fix: upgrade", unproved) + "\n\nUser-visible: yes", reason)
        documented = unproved.replace("  Only then apply the migration.\n", f"  {detail}\n  Only then apply the migration.\n")
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", documented) + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_existing_rejections_when_retained_text_looks_complete(self):
        # Recovery can promote an ordinary footer and lose its migration
        # step, split an inline code span, or drop an occurrence in a note.
        promoted = (
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n"
            "  Back up the database. Verify the backup.\nRefs: follow up\n"
            "  Apply the migration.\noldApi(newApi())"
        )
        split = (
            "Migration — BREAKING-CHANGE: data` before migration.\n"
            "BREAKING CHANGE: Run `restore data` before migration.\n\noldApi(newApi())\n  Run `restore"
        )
        repeated = (
            "Docs: BREAKING-CHANGE: Back up the database.\n"
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n"
            "oldApi(newApi())\n  Back up the database. Verify the backup."
        )
        for note in (promoted, split, repeated):
            with self.subTest(note=note):
                self.assertAmbiguousRecovery(self._override("fix: upgrade", note) + "\n\nUser-visible: yes")

    def test_scope_recovery_checks_the_authored_paragraph_after_the_existing_checks(self):
        verify = "Verify the backup."
        backup = "Back up the database."
        numeric = "12 servers must be backed up."
        suffix = "\nRefs: follow up\noldApi(newApi())"
        reason = "replace the breaking-change note with a continuation"
        cases = (
            (
                f"Migration — BREAKING-CHANGE: {backup} {verify}\n"
                f"BREAKING CHANGE: {backup}\n  {verify}\noldApi(newApi())\n  {verify}",
                f"{backup} {verify}",
            ),
            (
                f"BREAKING CHANGE #12 {backup}\n  {verify}\noldApi(newApi())\n  {verify}",
                f"{backup} {verify}",
            ),
            (
                f"BREAKING CHANGE:\nBREAKING CHANGE notes matter.\nBREAKING CHANGE: {verify}" + suffix,
                f"BREAKING CHANGE notes matter. {verify}",
            ),
            (
                f"BREAKING CHANGE:\nDocs: {verify}\nBREAKING CHANGE:\noldApi(newApi())\n  {verify}",
                f"Docs: {verify}",
            ),
            (
                "BREAKING CHANGE: servers must be backed up.\nBREAKING CHANGE:\n"
                f"BREAKING CHANGE: {numeric}\nBREAKING CHANGE: servers must be backed up.\n" + suffix,
                numeric,
            ),
            (
                f"BREAKING CHANGE: {numeric}\n  servers must be backed up.\n"
                "oldApi(newApi())\n  servers must be backed up.",
                numeric,
            ),
        )
        for malformed, guidance in cases:
            with self.subTest(malformed=malformed):
                body = self._override("fix: upgrade", malformed) + "\n\nUser-visible: yes"
                self.assertFails("fix: upgrade", body, reason)
                rewrite = f"oldApi (newApi())\n\nBREAKING CHANGE: {guidance}"
                self.assertPasses("fix: upgrade", self._override("fix: upgrade", rewrite) + "\n\nUser-visible: yes")

    def test_scope_recovery_excludes_repaired_examples_between_markers(self):
        note = (
            "BREAKING CHANGE:\noldApi(newApi())\nBREAKING CHANGE:\n"
            "olderApi(newApi())\n  Verify the backup."
        )
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", note) + "\n\nUser-visible: yes")

    def test_scope_recovery_checks_ordinary_footers_in_the_original_paragraph(self):
        opening = "BREAKING CHANGE: Back up the database."
        two_repairs = (
            opening + "\n  Verify the backup.\n  Back up the database. Verify the backup.\n"
            "oldApi(newApi())\n  Back up the database. Verify the backup."
        )
        for note, footer in (
            (opening, "Docs: Record the migration identifier.\noldApi(newApi())"),
            (two_repairs, "Refs: follow up\n  Apply the migration.\nolderApi(newApi())"),
        ):
            with self.subTest(footer=footer):
                attached = self._override("fix: upgrade", f"{note}\n{footer}") + "\n\nUser-visible: yes"
                self.assertAmbiguousRecovery(attached)
                detached = self._override("fix: upgrade", f"{note}\n\n{footer}") + "\n\nUser-visible: yes"
                self.assertPasses("fix: upgrade", detached)

        empty = (
            "Migration — BREAKING-CHANGE: Keep the guidance.\nBREAKING CHANGE:\n\n"
            "Refs: follow up\n  Example output.\noldApi(newApi())"
        )
        self.assertPasses("fix: upgrade", self._override("fix: upgrade", empty) + "\n\nUser-visible: yes")

    def test_scope_recovery_trims_an_earlier_hash_reference_in_the_paragraph(self):
        guidance = "Back up the database."
        for space in ("", "\u2003"):
            with self.subTest(space=space):
                message = (
                    f"BREAKING CHANGE: {guidance}\nBREAKING CHANGE:\n"
                    f"BREAKING CHANGE #{space}12 {guidance}\nBREAKING CHANGE: {guidance}\n"
                    "\nRefs: follow up\noldApi(newApi())"
                )
                body = self._override("fix: upgrade", message) + "\n\nUser-visible: yes"
                self.assertPasses("fix: upgrade", body)

    def test_scope_recovery_keeps_all_occurrences_of_a_compound_suffix(self):
        reason = "replace the breaking-change note with a continuation"
        repeated = "Restart the service. Verify the backup."
        opening = "Back up the database. " + repeated
        start = f"BREAKING CHANGE: {opening}\n  {repeated}\noldApi(newApi())\n  "
        lost = self._override("fix: upgrade", start + opening)
        self.assertFails("fix: upgrade", lost + "\n\nUser-visible: yes", reason)
        retained = self._override("fix: upgrade", start + opening + " " + repeated)
        self.assertAmbiguousRecovery(retained + "\n\nUser-visible: yes")

    def test_scope_recovery_uses_the_actual_order_of_retained_notes(self):
        reason = "replace the breaking-change note with a continuation"
        start = (
            "BREAKING CHANGE: Snapshot the database.\n  Verify the backup.\n"
            "  Snapshot the database. Migrate the database.\noldApi(newApi())\n"
            "  Snapshot the database. Migrate the database."
        )
        for fallback in ("Verify the backup.", "Snapshot the database. Verify the backup."):
            with self.subTest(fallback=fallback):
                note = f"Migration — BREAKING-CHANGE: {fallback}\n{start}"
                body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
                self.assertFails("fix: upgrade", body, reason)
                self.assertPasses("fix: upgrade", body.replace("oldApi(", "oldApi ("))

    def test_scope_recovery_does_not_omit_a_compound_step_to_match_a_prefix(self):
        note = (
            "BREAKING CHANGE: Snapshot the database.\n  Verify the backup.\n"
            "  Snapshot the database. Verify the backup.\n\noldApi(newApi())\n"
            "  Snapshot the database. Verify the backup. Restart the service."
        )
        body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_checks_order_of_selected_copy_before_complete_fallback(self):
        reason = "replace the breaking-change note with a continuation"
        paragraph = "Back up the database. Verify the backup."
        prefix = (
            f"Migration — BREAKING-CHANGE: {paragraph}\n"
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n\noldApi(newApi())\n  "
        )
        for continuation, retained in (
            ("Verify the backup. Back up the database.", False),
            ("Back up the database. Verify", False),
            ("Back up the database.", True),
            (paragraph, True),
        ):
            with self.subTest(continuation=continuation):
                body = self._override("fix: upgrade", prefix + continuation) + "\n\nUser-visible: yes"
                if retained:
                    self.assertAmbiguousRecovery(body)
                else:
                    self.assertFails("fix: upgrade", body, reason)

        three_steps = (
            f"Migration — BREAKING-CHANGE: {paragraph} Confirm the deployment.\n"
            "BREAKING CHANGE: Back up the database.\n  Verify the backup.\n  Confirm the deployment.\n"
            f"\noldApi(newApi())\n  {paragraph}"
        )
        self.assertAmbiguousRecovery(self._override("fix: upgrade", three_steps) + "\n\nUser-visible: yes")

        blank = prefix + "\u2003\nRefs: follow up"
        self.assertAmbiguousRecovery(self._override("fix: upgrade", blank) + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_the_existing_rejection_for_a_whole_fallback(self):
        note = (
            "Migration — BREAKING-CHANGE: Snapshot the database. Verify the backup.\n"
            "BREAKING CHANGE: Snapshot the database.\n  Verify the backup.\n"
            "oldApi(newApi())\n  Snapshot the database."
        )
        # Without the paragraph break, recovery moves the second
        # snapshot before verification in the retained notes.
        body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
        self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")
        detached = note.replace("\noldApi(", "\n\noldApi(")
        self.assertAmbiguousRecovery(self._override("fix: upgrade", detached) + "\n\nUser-visible: yes")

    def test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph(self):
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for guidance, detached, final, retained in (
                ("Use v2.", "Example only.", "Use v2.", True),
                ("Use v2.\n  Move customer data.", "Example only.", "Move customer data.", False),
                ("Use v2.\n  Move customer data.", "Use v2.", "Use v2.", False),
                ("Remove the old endpoint.", "Use v2.", "Use v2.", False),
            ):
                for example in ("f(g(x))", "  f(g(x))", "f (g(x))"):
                    with self.subTest(marker=marker, guidance=guidance, final=final, example=example):
                        message = f"{marker}: {guidance}\n\n  {detached}\n \t \n{example}\n  {final}"
                        body = self._override("fix: upgrade", message) + "\n\nUser-visible: yes"
                        if retained or example != "f(g(x))":
                            self.assertPasses("fix: upgrade", body)
                        else:
                            self.assertFails("fix: upgrade", body, reason)

    def test_scope_recovery_checks_each_repair_in_a_populated_note(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for gap in ("\n", "\n\n"):
                for first, middle, fallback, retained in (
                    ("Migrate to v2", "Move customer data.", "", False),
                    ("Update the client.", "Move customer data.", "", False),
                    ("Migrate to v2", "Migrate to v2", "", True),
                    ("Migrate to v2", "Move customer data.", "Migration — BREAKING-CHANGE: Move customer data.\n", True),
                ):
                    with self.subTest(marker=marker, gap=gap, first=first, middle=middle, fallback=fallback):
                        message = (
                            f"{fallback}{marker}: Migrate to v2\n  {first}\nf(g(x))\n"
                            f"  {middle}{gap}h(i(j))\n  Migrate to v2"
                        )
                        body = self._override("fix: upgrade", message) + "\n\nUser-visible: yes"
                        if retained and (not fallback or gap == "\n\n"):
                            self.assertPasses("fix: upgrade", body)
                        else:
                            self.assertFails("fix: upgrade", body, "replace the breaking-change note with a continuation")

    def test_scope_recovery_keeps_the_final_authored_continuation(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for leading, between in (("f(g(x))\n", "h(i(j))\n"),
                                     ("  f(g(x))\n", "  h(i(j))\n"), ("", "")):
                with self.subTest(marker=marker, leading=leading, between=between):
                    message = (
                        f"{marker}:\n{leading}  Example showing legacy usage.\n"
                        f"{between}  Migrate to the replacement endpoint."
                    )
                    self.assertPasses("fix: upgrade", self._override("fix: upgrade", message) + "\n\nUser-visible: yes")

    def test_scope_recovery_detects_when_a_bare_footer_clears_the_breaking_flag(self):
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for title in ("fix: upgrade", "fix!: upgrade"):
                for begin, end in (("", ""), ("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                                   ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                    with self.subTest(marker=marker, title=title, begin=begin):
                        note = f"{marker}:\nDocs: keep an ordinary footer\nf(g(x))"
                        if begin:
                            note = f"{begin}\n{title}\n\n{note}\n{end}"
                        body = f"User-visible: yes\n\n{note}"
                        self.assertFails(title, body, reason)
                        self.assertPasses(title, body.replace("f(", "f (", 1))

    def test_scope_recovery_distinguishes_inline_whitespace_from_raw_footer_text(self):
        title = "fix: upgrade"
        reason = "replace the breaking-change note with a continuation"
        for inline, footer, retained in (
            ("\ufeff", "", False),
            ("\u0085", "", True),
            ("\ufeff", "\u2003", True),
            ("\ufeff\nRetain the migration guidance.", "", True),
        ):
            with self.subTest(inline=inline, footer=footer):
                note = f"Migration — BREAKING-CHANGE: {inline}\nBREAKING CHANGE:\nf(g(x))\n  {footer}\nRefs: follow up"
                body = self._override(title, note) + "\n\nUser-visible: yes"
                if retained:
                    self.assertPasses(title, body)
                else:
                    self.assertFails(title, body, reason)
                self.assertPasses(title, body.replace("f(", "f (", 1))

    def test_scope_recovery_ends_inline_notes_at_ecmascript_line_terminators(self):
        for separator in ("\r", "\u2028", "\u2029"):
            with self.subTest(separator=separator):
                note = (
                    f"Docs: BREAKING-CHANGE: Retain the migration guidance.{separator}Unrelated prose.\n"
                    "BREAKING CHANGE:\nf(g(x))\n  Retain the migration guidance."
                )
                body = self._override("fix: upgrade", note) + "\n\nUser-visible: yes"
                self.assertPasses("fix: upgrade", body)

    def test_scope_recovery_does_not_treat_a_synthesized_bang_note_as_the_breaking_flag(self):
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for begin, end in (("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                               ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                for title in ("fix: upgrade", "fix!: upgrade"):
                    with self.subTest(marker=marker, begin=begin, title=title):
                        note = f"{marker} #\nDocs: keep an ordinary footer\nf(g(x))"
                        body = f"{begin}\n{title}\n\n{note}\n{end}\n\nUser-visible: yes"
                        if "!" in title:
                            self.assertFails(title, body, reason)
                        else:
                            self.assertPasses(title, body)
                        self.assertPasses(title, body.replace("f(", "f (", 1))

    def test_scope_recovery_uses_the_raw_bang_subject_for_the_breaking_flag(self):
        title = "fix: upgrade"
        reason = "replace the breaking-change note with a continuation"
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for begin, end in (("BEGIN_COMMIT_OVERRIDE", "END_COMMIT_OVERRIDE"),
                               ("BEGIN_NESTED_COMMIT", "END_NESTED_COMMIT")):
                for subject, breaking in ((" ", False), ("\t", False), ("\ufeff", False),
                                          ("\u2003", True), ("\u2028", True)):
                    with self.subTest(marker=marker, begin=begin, subject=subject):
                        note = f"{marker} #\nDocs: keep an ordinary footer\nf(g(x))"
                        body = f"{begin}\nfix!: {subject}\n\n{note}\n{end}\n\nUser-visible: yes"
                        if breaking:
                            self.assertFails(title, body, reason)
                        else:
                            self.assertPasses(title, body)
                        self.assertPasses(title, body.replace("f(", "f (", 1))

    def test_scope_recovery_keeps_a_retained_breaking_flag(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            bare = f"{marker}:\nDocs: keep an ordinary footer\nf(g(x))"
            for note in (
                bare.replace(f"{marker}:", f"{marker}: Keep the migration guidance.\n", 1),
                f"Migration — BREAKING-CHANGE: Keep the migration guidance.\n{bare}",
                f"{marker}:\nf(g(x))\n  \u2003\nRefs: follow up",
                bare + "\n\n---------\n\nCo-authored-by: A <a@example.com>",
            ):
                with self.subTest(marker=marker, note=note):
                    title = "fix!: upgrade"
                    self.assertPasses(title, self._override(title, note) + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_selected_or_intentionally_indented_guidance(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            for body in (
                f"{marker}:\nf(g(x))\nh(i(j))",
                f"{marker}:\nf(g(x))\n  Migrate to v2",
                f"{marker}:\nf(g(x))\nh(i(j))\n  Migrate to v2",
                f"{marker}:\nf(g(x))\n  Migrate to v2\nh(i(j))\n  Migrate to v2",
                f"{marker}:\n  f(g(x))\n  Migrate to v2\n  h(i(j))",
                f"Migration — BREAKING-CHANGE: Migrate to v2\n{marker}:\nf(g(x))\n  Migrate to v2\nh(i(j))",
                f"f (g(x))\nh (i(j))\n\n{marker}: Migrate to v2",
            ):
                with self.subTest(body=body):
                    self.assertPasses("fix: upgrade", self._override("fix: upgrade", body) + "\n\nUser-visible: yes")

    def test_scope_recovery_keeps_identical_earlier_notes_and_empty_bang_notes(self):
        for marker in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            self.assertPasses("fix: x", f"User-visible: yes\n\n{marker}: f(g(x))\n{marker}:\nf(g(x))")
            self.assertPasses("fix!: x", f"User-visible: yes\n\n{marker}:\nf(g(x))")

    def test_scope_recovery_can_replace_a_migration_note_after_wrapping(self):
        for prefix, end in (("    ", ""), ("```\n", "\n    ```")):
            line = "BREAKING CHANGE: " + "w " * 25 + "end f(g(x))"
            self.assertFails("fix: x", f"User-visible: yes\n\n{prefix}{line}{end}",
                             "replace the breaking-change note with a continuation")

    def test_scope_recovery_keeps_safe_breaking_notes(self):
        note = "BREAKING CHANGE: keep the migration guidance"
        attached = f"{note}\nRefs: follow up\n  Unrelated\nf(g(x))"
        reason = "replace the breaking-change note with a continuation"
        self.assertFails("fix: x", f"User-visible: yes\n\n{attached}", reason)
        self.assertPasses("fix: x", "User-visible: yes\n\n" + attached.replace("f(", "f (", 1))
        for body in (
            f"{note}\n f(g(x))",
            f"{note}\nf (g(x))",
            f"{note}\nf(g(x))\nMore prose.",
            f"f(g(x))\n\n{note}",
            "BREAKING CHANGE:\nf(g(x))",
            "BREAKING CHANGE: f(g(x))\nf(g(x))",
            f"{note}\n\nRefs: follow up\n  Unrelated\nf(g(x))",
            f"{note}\nf(g(x))\nBREAKING CHANGE: use the new API",
            self._override("fix: x", f"f(g(x))\n\n{note}"),
            f"BEGIN_NESTED_COMMIT\nfix: x\n\n{note}\n f(g(x))\nEND_NESTED_COMMIT",
        ):
            with self.subTest(body=body):
                self.assertPasses("fix: x", f"User-visible: yes\n\n{body}")

    def test_scope_recovery_reports_a_release_error_before_note_replacement(self):
        self.assertFails("fix: x", "User-visible: yes\n\nBREAKING CHANGE: <details>\nf(g(x))",
                         "could not read back its release pull request")
        body = self._override("fix: keep `<details>` open", "BREAKING CHANGE: keep the migration guidance\nf(g(x))")
        self.assertFails("fix: x", f"User-visible: yes\n\n{body}", "could not read back its release pull request")
        body = self._override("fix: keep `<details>` open", "BREAKING CHANGE:\nf(g(x))\n  Migrate to v2\nh(i(j))")
        self.assertFails("fix: x", f"User-visible: yes\n\n{body}", "could not read back its release pull request")

    def test_a_release_as_version_must_survive_trailers_in_each_wrap_reading(self):
        version = "1.2.3-rc.1+alpha"
        line = "w " * 36 + f"Release-As: {version}"
        for earlier in (f"    {line}\n\nfix: additional", f"```\n{line}\n\nfix: additional\n```"):
            with self.subTest(earlier=earlier):
                body = f"User-visible: yes\n\n{earlier}\n\nRelease-As: v{version}"
                code, out = self._run("fix: update storage", body)
                self.assertNotEqual(code, 0, out)
                self.assertIn("proposes another version", out)
                for text in ("1.2.3", "rc.1", "alpha"):
                    self.assertNotIn(text, out)
                # An identical version on a nested commit survives trailers
                # in both readings. Only the optional v can differ.
                nested = "\n\nBEGIN_NESTED_COMMIT\nchore: publish\n\nRelease-As: {}\nEND_NESTED_COMMIT"
                self.assertPasses("fix: update storage", body + nested.format(version))
                for other in ("1.2.3-rc.2+alpha", "1.2.3-rc.1+beta"):
                    self.assertFails("fix: update storage", body + nested.format(other), "proposes another version")

    def test_scope_recovery_does_not_mask_a_version_lost_in_one_reading(self):
        line = "    " + "w " * 35 + "Release-As: 1.2.3"
        body = f"User-visible: yes\nf(g(x))\n\n{line}\n\nfix: additional\n\nRelease-As: 1.2.3"
        self.assertFails("fix: update storage", body, "proposes another version")

    def test_other_release_changes_are_compared_within_each_wrap_reading(self):
        for title, earlier, footer, expected in (
            ("docs: x", "Fix: add flag", "Fix: add flag", LOST),
            ("docs: x", "BREAKING CHANGE: drop API", "BREAKING CHANGE:", "only once GitHub's default"),
            ("fix: x", "Feat: add flag", "Feat: add flag", "a feat entry's bump out of the version"),
            ("fix: x", "docs!: drop API", "docs!: drop API", "so the release is a plain one"),
            ("fix: x", "BREAKING CHANGE: drop API", "BREAKING CHANGE:", "reads this change as breaking only once"),
        ):
            for indent, opening, closing in (("    ", "", ""), ("", "```\n", "\n```")):
                with self.subTest(title=title, footer=footer, indent=indent):
                    line = indent + "w " * 36 + earlier
                    prior = f"{opening}BEGIN_NESTED_COMMIT\nchore: earlier\n\n{line}\nEND_NESTED_COMMIT{closing}"
                    if footer != "BREAKING CHANGE:":
                        # Only the opposite reading exposes the final footer.
                        lead = "```\n" if indent else "    "
                        tail = f"{lead}{'w ' * 36}{footer}"
                    else:
                        tail = footer
                    self.assertFails(title, f"User-visible: yes\n\n{prior}\n\n{tail}", expected)

    def test_the_messages_print_no_footer_text(self):
        for title, lost in (("feat: x", "uses the Release-As version"), ("chore: x", "has a Release-As footer")):
            for version, expected in (("1.0.0 <b>arbitrary PR text</b>", "cannot read the version"),
                                      ("1.0.0-arbitrary+build123", lost)):
                with self.subTest(title=title, version=version):
                    code, out = self._run(title, f"Release-As: {version}\n\nUser-visible: yes")
                    self.assertNotEqual(code, 0, out)
                    self.assertIn(expected, out)
                    self.assertNotIn("1.0.0", out)
                    self.assertNotIn("arbitrary", out)
                    self.assertNotIn("build123", out)

    def test_both_copies_of_the_workflow_carry_the_check(self):
        template = (ROOT / "templates" / "pr-title-check.yml").read_bytes()
        stamped = bootstrap.stamp(template.decode(), is_yaml=True, template="pr-title-check.yml")
        self.assertEqual((ROOT / ".github" / "workflows" / "pr-title-check.yml").read_bytes(), stamped.encode())
        self.assertIn(b'CO_AUTHORS = "\\n\\n---------\\n\\nCo-authored-by: A <a@example.com>"', template)


if __name__ == "__main__":
    unittest.main()
