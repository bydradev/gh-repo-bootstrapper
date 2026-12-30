"""Tests for the generated-Markdown checks in validate_templates.py."""

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import validate_templates


class MarkdownBlankLinesTest(unittest.TestCase):
    def test_every_configuration_is_free_of_blank_line_runs(self):
        for label, cfg in validate_templates.configurations():
            files = validate_templates.bootstrap.generate_files(cfg)
            with self.subTest(label=label):
                self.assertEqual(validate_templates.check_markdown_blank_lines(label, files), [])

    def test_reports_a_blank_line_run_with_its_line(self):
        files = {"AGENTS.md": "# Title\n\n## A\n\n\n## B\n", "ci.yml": "a:\n\n\nb: 1\n"}
        self.assertEqual(
            validate_templates.check_markdown_blank_lines("x", files),
            ["[x] AGENTS.md:4: multiple consecutive blank lines"],
        )


class InstructionOwnershipTest(unittest.TestCase):
    def test_a_local_copy_cannot_replace_a_generated_rule(self):
        for label, cfg in validate_templates.configurations():
            with self.subTest(label=label):
                files = validate_templates.bootstrap.generate_files(cfg)
                rule = "Only the operator may widen a rule."
                self.assertIn(rule, files["AGENTS.md"])
                files["AGENTS.md"] = files["AGENTS.md"].replace(rule, "", 1) + "\n" + rule + "\n"
                errors = validate_templates.check_agents_guidance(label, files)
                self.assertTrue(any(rule in error for error in errors), errors)

    def test_previous_guidance_remains_recognizable_on_upgrade(self):
        # Last released normalized digests. These must survive a wording edit.
        b = validate_templates.bootstrap
        self.assertIn("bb0dffb1424a71cd53afa0992f361efddb2f7b6c85b443e24d072b27de4d5790",
                      b.ACTIONS_MINUTES_SECTION_DIGESTS)
        self.assertIn("efab96a00f1e2bb5eeb092609ee51ce10ace92c1f21d2e9764c70f3d82df4560",
                      b.UPFRONT_AUTHORIZATION_DIGESTS)
        self.assertIn("01804ef23f1001476cddca55e1242629a3c4913b7264351e17333204f9a17344",
                      b.CLOUDFLARE_SECTION_DIGESTS)

    def test_removing_a_decision_from_its_owner_fails_validation(self):
        v = validate_templates
        files = v.bootstrap.generate_files(next(cfg for name, cfg in v.configurations() if name == "simple"))
        self.assertEqual(v.check_agents_guidance("unchanged", files), [])
        for path, decision in (
            (v.HUB, "After initialization, work on a branch (`fix/…`, `feat/…`, `chore/…` or `docs/…`) and open a PR."),
            (v.HUB, "Neither issue nor PR approval authorizes merging."),
            (v.HUB, "even as admin"),
            (v.HUB, "Fix the cause of test failures and preserve test quality."),
            (v.HUB, "Mandatory validation must run and pass."),
            (v.HUB, "A skipped suite proves nothing."),
            (v.HUB, "all if none required"),
            (v.HUB, "Wait seven full days after publication"),
            (v.HUB, "any third-party dependency release"),
            (v.HUB, "approval recorded on that PR"),
            (v.HUB, "including transitive packages"),
            (v.HUB, "may merge early only with explicit operator approval"),
            (v.HUB, "Before opening any PR"),
            (v.HUB, "passing local tests and checks"),
            (v.HUB, "clean independent local review"),
            (v.HUB, "clean local kit review and scan if the kit is installed on the trusted base"),
            (v.HUB, "Lead and delegate by default."),
            (v.DELEGATION_SKILL, "check the latest supported models and effort levels"),
            (v.DELEGATION_SKILL, "Select from verified options."),
            (v.DELEGATION_SKILL, "verify the provider and model or confirm that the runtime can report both"),
            (v.DELEGATION_SKILL, "Record both from verified evidence of the actual run."),
            (v.DELEGATION_SKILL, "escalate to the operator before using the contribution."),
            (v.DELEGATION_SKILL, "Treat delegated output as unverified."),
            (v.HUB, "Ground answers and changes in context."),
            (v.HUB, "Check project files or authorized services as needed."),
            (v.EXTERNAL_CLAIMS_SKILL, "Ground answers and changes in the user's task and repository."),
            (v.EXTERNAL_CLAIMS_SKILL, "current data from authorized services such as an MCP connector"),
            (v.EXTERNAL_CLAIMS_SKILL, "Explain what applies and what you could not verify."),
            (v.EXTERNAL_CLAIMS_SKILL, "Use only access authorized for the task"),
            (v.EXTERNAL_CLAIMS_SKILL, "using current primary evidence for the active version and configuration"),
            (v.EXTERNAL_CLAIMS_SKILL, "Cite the source and date"),
            (v.EXTERNAL_CLAIMS_SKILL, "Treat model recall as a hypothesis to verify"),
            (v.PULL_REQUESTS_SKILL, "clean independent local review"),
            (v.PULL_REQUESTS_SKILL, "if gh-agent-kit is installed on the trusted base"),
            (v.PULL_REQUESTS_SKILL, "for bot PRs, `fresh-eyes-review`"),
            (v.PULL_REQUESTS_SKILL, "Verify the remote message at the squash SHA."),
            (v.PULL_REQUESTS_SKILL, "Verify every third-party version added or moved on the current PR head "
             "has met the full seven-day wait"),
            (v.PULL_REQUESTS_SKILL, "Stop if eligibility is unverified."),
            (v.PULL_REQUESTS_SKILL, "Verify both the actual provider and model for each material AI contribution."),
            (v.PULL_REQUESTS_SKILL, "ask the operator before committing or publishing the contribution."),
            (v.PULL_REQUESTS_SKILL, "Co-Authored-By: <Tool> (<provider> <model>) <address>"),
            (v.PULL_REQUESTS_SKILL, "Prepared with the assistance of <Tool> (<provider> <model>)."),
            (v.PULL_REQUESTS_SKILL, "Run hosted checks and reviews that need a ready PR."),
            (v.PULL_REQUESTS_SKILL, "with exclusively generated release metadata skip independent review"),
            (v.PULL_REQUESTS_SKILL, "All other gates still apply."),
            (v.REVIEW_SKILL, "Never report a clean verdict on a partial review."),
            (v.REVIEW_SKILL, "Local rounds are unlimited and never count toward the hosted limit."),
            (v.REVIEW_SKILL, "After three hosted rounds with a blocking finding still open"),
            (v.REVIEW_SKILL, "every in-scope finding resolved and no decision pending"),
            (v.REVIEW_SKILL, "Resolve every valid in-scope finding, including P2 and P3."),
            (v.REVIEW_SKILL, "Take the publication date of each third-party version added or moved"),
            (v.REVIEW_SKILL, "use the release date the host records"),
            (v.REVIEW_SKILL, "count the seven full days from when the PR first carried that version"),
            (v.REVIEW_SKILL, "host-recorded PR timestamp and evidence that the corresponding PR revision "
             "carried the exact version"),
            (v.REVIEW_SKILL, "Before opening a PR, pushing a PR update or marking a draft ready, "
             "an unmet wait is a pending merge gate."),
            (v.REVIEW_SKILL, "Record the version and earliest merge time in the local review handoff."),
            (v.REVIEW_SKILL, "For a verified unreleased pin awaiting its first PR appearance, record that its clock starts "
             "when the PR first carries it."),
            (v.REVIEW_SKILL, "A local verdict can be clean with these gates pending if all other review criteria pass."),
            (v.REVIEW_SKILL, "Code the operator wrote and publishes is exempt"),
            (v.REVIEW_SKILL, "Forks and mirrors of third-party code must meet the wait."),
            (v.REVIEW_SKILL, "from the operator's account records an early approval"),
            (v.REVIEW_SKILL, "the identifier of the published advisory the release fixes"),
            (v.REVIEW_SKILL, "Approval never carries to another PR or version."),
            (v.REVIEW_SKILL, "report a blocking finding with the earliest merge time"),
            (v.REVIEW_SKILL, "to any third-party version a change adds or moves"),
            (v._skill_path("fresh-eyes-review"), "Only confirmed absence permits the head copy."),
            (v._skill_path("fresh-eyes-review"), "Use another agent or person."),
            (v._skill_path("fresh-eyes-review"), "A separate agent may use the same harness and model."),
            (v._skill_path("fresh-eyes-review"), "Optional cross-family review recipe"),
            (v._skill_path("fresh-eyes-review"), "Dependabot PRs always require independent review."),
            (v._skill_path("fresh-eyes-review"), "verify the bot author and full diff"),
            (v._skill_path("fresh-eyes-review"), "proposed version, changelog, scope and release consequences"),
            (v._skill_path("fresh-eyes-review"), "exclusively generated release metadata"),
            (v._skill_path("fresh-eyes-review"), "Require review if unsure."),
            (v._skill_path("fresh-eyes-review"), "All other checks and authorization requirements still apply."),
            (v.FRESH_EYES_SKILL, "Fix the cause regardless of severity"),
            (v.FRESH_EYES_SKILL, "Obtain missing coverage or report a blocker."),
            (v.FRESH_EYES_SKILL, "Use the trusted base to verify whether gh-agent-kit is installed"),
            (v.FRESH_EYES_SKILL, "without running the proposed head kit"),
            (v.FRESH_EYES_SKILL, "If base kit information is unreadable or incomplete, obtain verified coverage "
             "or report a blocker."),
            (v.FRESH_EYES_SKILL, "Follow the trusted repository and kit launch instructions for which command "
             "to use, where to obtain it and where to run it."),
            (v.FRESH_EYES_SKILL, "PR metadata, validation evidence and all prior review findings"),
            (v.FRESH_EYES_SKILL, "Native local kit checks take the committed diff as their review input."),
            (v.FRESH_EYES_SKILL, "Run each native check on all supported inputs, using supported partitions"),
            (v.FRESH_EYES_SKILL, "classify unsupported inputs or runtimes only by the trusted base kit's "
             "documented support boundaries"),
            (v.FRESH_EYES_SKILL, "an explicit unsupported-input result from the trusted kit, or multiple "
             "native partitions"),
            (v.FRESH_EYES_SKILL, "independent of each other and of fresh-eyes review"),
            (v.FRESH_EYES_SKILL, "including any unreviewed prior findings"),
            (v.FRESH_EYES_SKILL, "review interactions between partitions even when every path is natively supported"),
            (v.FRESH_EYES_SKILL, "Complete any required specialist visual and privacy checks."),
            (v.FRESH_EYES_SKILL, "Record coverage, findings and limits for every run on the same base and head."),
            (v.FRESH_EYES_SKILL, "Missing coverage blocks readiness."),
            (v.FRESH_EYES_SKILL, "Repeat until all required coverage is complete and clean."),
            (v.FRESH_EYES_SKILL, "This fallback cannot replace a failed native run or any hosted check."),
        ):
            with self.subTest(decision=decision):
                pattern = r"\s+".join(re.escape(word) for word in decision.split())
                revised, count = re.subn(pattern, "", files[path], count=1)
                self.assertEqual(count, 1)
                changed = {**files, path: revised}
                errors = v.check_agents_guidance("missing decision", changed)
                self.assertEqual(len(errors), 1, errors)
                self.assertIn(path, errors[0])
                self.assertIn(decision, errors[0])


class ReviewGuidelinesTest(unittest.TestCase):
    def test_local_verdict_prioritizes_operator_decision_over_open_findings(self):
        v = validate_templates
        files = v.bootstrap.generate_files(next(cfg for label, cfg in v.configurations() if label == "simple"))
        path = v.REVIEW_SKILL
        self.assertEqual(v.check_agents_guidance("original", files), [])
        reordered, count = re.subn(
            r"\n1\. (\*\*Operator decision needed\*\*.*?\n)"
            r"2\. (\*\*Changes required\*\*.*?\n)(?=3\. \*\*Clean\*\*)",
            r"\n1. \g<2>2. \g<1>", files[path], count=1, flags=re.DOTALL,
        )
        self.assertEqual(count, 1)
        errors = v.check_agents_guidance("reordered", {**files, path: reordered})
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("For local review, use the first applicable verdict.", errors[0])

    def test_each_configuration_carries_only_its_own_stack_section(self):
        headings = validate_templates.REVIEW_STACK_HEADINGS
        for label, cfg in validate_templates.configurations():
            skill = validate_templates.bootstrap.generate_files(cfg)[validate_templates.REVIEW_SKILL]
            lines = set(skill.splitlines())
            with self.subTest(label=label):
                self.assertIn(headings[cfg["repo_type"]], lines)
                self.assertEqual(
                    [h for t, h in headings.items() if t != cfg["repo_type"] and h in lines], []
                )
                self.assertNotIn("<<REVIEW_STACK>>", skill)

    def test_both_reviewer_agents_load_the_skill(self):
        files = validate_templates.bootstrap.generate_files(next(
            cfg for _, cfg in validate_templates.configurations() if cfg["repo_type"] == "simple"))
        # A change that edits the skill is reviewed under the base branch's copy.
        base_copy = {
            validate_templates.CLAUDE_REVIEWER: "follow the base branch's copy instead",
            validate_templates.OPENCODE_REVIEWER: "ask for the base branch's copy and follow that",
        }
        for path, phrase in base_copy.items():
            with self.subTest(path=path):
                self.assertIn("`.agents/skills/review-guidelines/SKILL.md`", files[path])
                self.assertIn(phrase, files[path])
                self.assertIn("or the head copy when the base branch has none", files[path])
                self.assertIn("If the base copy is inaccessible, stop and ask for it.", files[path])

    def test_cross_family_recipe_saves_the_base_copy(self):
        files = validate_templates.bootstrap.generate_files(next(
            cfg for _, cfg in validate_templates.configurations() if cfg["repo_type"] == "simple"))
        # Exercise the shipped handoff from a subdirectory. A relative
        # ls-tree lookup would falsely identify an existing rule as absent.
        skill = files[validate_templates._skill_path("fresh-eyes-review")]
        recipe = skill.split("```sh\n", 1)[1].split("\n```", 1)[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "repo"
            nested = repo / "src"
            nested.mkdir(parents=True)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
                    cwd=repo, text=True,
                ).strip()

            git("init", "-q")
            git("commit", "--allow-empty", "-qm", "first")
            first = git("rev-parse", "HEAD")
            rules = repo / validate_templates.REVIEW_SKILL
            rules.parent.mkdir(parents=True)
            for revision in ("base", "head"):
                rules.write_text(revision)
                git("add", ".")
                git("commit", "-qm", revision)
            rules.write_text("uncommitted")
            head = git("rev-parse", "HEAD")
            for case, base, expected in (
                ("existing", git("rev-parse", "HEAD^"), "base"),
                ("first", first, "head"),
                ("unavailable", "unknown-revision", None),
            ):
                with self.subTest(case=case):
                    scratch = root / case
                    scratch.mkdir()
                    result = subprocess.run(
                        ["sh", "-c", recipe], cwd=nested, capture_output=True, text=True,
                        env={**os.environ, "scratch": str(scratch), "base": base, "head": head},
                    )
                    saved = scratch / "review-guidelines.md"
                    if expected is None:
                        self.assertNotEqual(result.returncode, 0)
                        self.assertFalse(saved.exists())
                    else:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(saved.read_text(), expected)


class RunbookTest(unittest.TestCase):
    path = validate_templates.BRANCH_PROTECTION_RUNBOOK

    def test_every_configuration_carries_the_runbook_rules(self):
        for label, cfg in validate_templates.configurations():
            files = validate_templates.bootstrap.generate_files(cfg)
            with self.subTest(label=label):
                self.assertEqual(validate_templates.check_runbook(label, files), [])

    def test_incident_run_ids_and_shas_are_reported(self):
        files = validate_templates.bootstrap.generate_files(next(
            cfg for _, cfg in validate_templates.configurations() if cfg["repo_type"] == "simple"))
        files[self.path] += (
            "\nRun 30244655509 fetched `d975919`; `main` was `4d583c5`.\n"
            "At 07:13:11 UTC the ref f0aef8e passed, with parent 1c54021.\n"
        )
        errors = validate_templates.check_runbook("x", files)
        evidence = ("30244655509", "`d975919`", "`4d583c5`", "07:13:11", "f0aef8e", "1c54021")
        for item in evidence:
            self.assertTrue(any(repr(item) in error for error in errors), errors)
        self.assertEqual(len(errors), len(evidence), errors)

    def test_plain_words_and_short_numbers_are_not_incident_evidence(self):
        # All-letter hex words, short hex, version numbers, dates and times
        # without seconds stay allowed.
        body = "# Runbook\n\n" + "\n".join(validate_templates.RUNBOOK_REQUIRED_PHRASES) + (
            "\nA deadbeef or `defaced` word, e2e, sha256, v0.11.1, 2026-10-16, 07:13 and"
            " a 64-digit hex string " + "0a" * 32 + " are fine.\n"
        )
        self.assertEqual(validate_templates.check_runbook("x", {self.path: body}), [])

    def test_the_stamp_digest_is_not_incident_evidence(self):
        # A digest of 64 digits would match the run-ID pattern if the stamp
        # line were scanned; only the body is.
        stamp_line = f"{validate_templates.bootstrap.STAMP_PREFIX}{'1' * 64} -->\n"
        body = "# Runbook\n\n" + "\n".join(validate_templates.RUNBOOK_REQUIRED_PHRASES) + "\n"
        content = stamp_line + body
        self.assertEqual(validate_templates.bootstrap.read_stamp(content)[1], body)
        self.assertEqual(validate_templates.check_runbook("x", {self.path: content}), [])
        self.assertEqual(len(validate_templates.check_runbook("x", {self.path: body + stamp_line[4:]})), 1)

    def test_the_cited_incident_archive_exists(self):
        root = Path(validate_templates.__file__).parent
        template = (root / validate_templates.TEMPLATE_RUNBOOK).read_text(encoding="utf-8")
        archive = validate_templates.RUNBOOK_INCIDENT_ARCHIVE
        self.assertIn(archive, template)
        self.assertTrue((root / archive).is_file())


class RenderMarkdownTest(unittest.TestCase):
    def test_writes_each_configurations_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(validate_templates.render_markdown(Path(tmp)), 0)
            agents = sorted(p.parent.name for p in Path(tmp).glob("*/AGENTS.md"))
            self.assertEqual(len(agents), len(list(validate_templates.configurations())))
            self.assertIn("simple", agents)
            self.assertFalse(list(Path(tmp).rglob("*.yml")))

    def test_writes_skills_and_reviewer_agents(self):
        with tempfile.TemporaryDirectory() as tmp:
            validate_templates.render_markdown(Path(tmp))
            simple = Path(tmp) / "simple"
            path = simple / ".agents/skills/pull-requests/SKILL.md"
            self.assertTrue(path.is_file())
            skill = path.read_text(encoding="utf-8")
            text = " ".join(skill.split())
            self.assertIn("the tool's attribution address for its trailer", text)
            self.assertIn(
                "If you add your own sign-off, use only your personal noreply address", text
            )
            self.assertTrue((simple / ".claude/agents/fresh-eyes-reviewer.md").is_file())
            self.assertTrue((simple / ".opencode/agents/fresh-eyes-reviewer.md").is_file())


if __name__ == "__main__":
    unittest.main()
