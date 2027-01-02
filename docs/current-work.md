# Current work

Dated status for whoever picks this repository up next: work in progress,
decisions and when they were made, and anything deliberately not done yet.
`AGENTS.md` holds the durable rules; status that can go stale belongs here.
Date each entry, and delete it once it no longer applies.

## Breaking-change notes (2027-01-03)

The title check detects lost opening text and authored continuations
when scope recovery reduces a populated note to a single repeated line.
It also checks for loss of the breaking release signal when recovery
turns a bare marker followed by another footer into an empty footer.
See [Upgrading](upgrading.md#upgrading-to-the-next-release) for adoption.

## Rollout corrections (2026-12-29)

Verify the model and provider for attribution. Record pending dependency
age checks before opening a PR and enforce the wait at merge. The title
check now uses recovered changelog entries, reports release entries dropped
on footer reparse, checks squash messages with trailers for release errors
and protects prerelease suffixes in diagnostics. It compares each wrap
reading with its own trailer-bearing result and flags a migration note
lost or replaced by an automatically indented continuation, including
guidance before whitespace-only lines and authored continuations lost
when a repair under a later footer turns a body note into a footer.
Reapply the template-owned skills and title workflow with `--adopt`. See
[Upgrading](upgrading.md#upgrading-to-the-next-release).

## Generated agent instructions (2026-12-27)

[#362](https://github.com/bydradev/gh-repo-bootstrapper/pull/362) updates
the shared review gates for
[#361](https://github.com/bydradev/gh-repo-bootstrapper/issues/361).
See [Reviews](agent-layout.md#reviews) for independent review and local kit
coverage, and [Upgrading](upgrading.md#upgrading-to-the-next-release) for adoption.

## Release-As validation (2026-12-28)

The generated title check follows Release Please 17.13.1's strict
`Release-As:` footer parsing. All release workflow templates pin
release-please-action v5.0.4. See
[Release-As validation](upgrading.md#release-as-validation) for rollout
guidance for repositories with an older action pin.

## Rule inventory of the embedded scripts (2026-12-08)

Issue #307: the templates' two embedded Python programs (the title check's
user-visible line and the pyproject reader) are mutation-checked rule by rule.
The inventory, the method and the reasons for the rules no test catches are in
[the `embedded-script-rules` skill](../.agents/skills/embedded-script-rules/SKILL.md);
17 tests were added to `tests/test_user_visible_line.py` for the title check's
rules that no test caught.

## gh-agent-kit (2026-12-12)

The `ref` field in [the lock file](../.github/gh-agent-kit.lock) identifies
the installed [gh-agent-kit](https://github.com/bydradev/gh-agent-kit) commit.
This repository keeps its own issue forms (`--issue-forms=own`).

[The settings file](../.github/gh-agent-kit.yml) enables `pr-review` in `push`
mode, `security-scan` in `open` mode, `issue-triage` and the weekly
[`kit-update-check`](../.github/workflows/kit-update-check.yml).
Review and scan both run when a PR opens ready for review
or leaves draft. Review also runs on subsequent pushes. The update check opens
or updates one notice for release changes, local differences from the locked
kit ref, missing or changed Claude Code skill links, or an unavailable locked
ref. It also reports a missing or changed Work tracking block in `AGENTS.md`
when the lock is at or behind the latest release. A successful comparison
with nothing to report closes the notice after removing any `in-progress`
label. Both the settings file and repository variables leave
`KIT_ISSUE_LINK_CHECK` unset, so `pr-issue-link` stays off: since v0.12.0
its one job still starts on each pull request it would check (not a
Dependabot or Release Please one) and only says the check is off, and a
repository variable set to `off` would skip it before it takes a runner.
Since v0.12.0,
[`rerun-on-runner-shutdown`](../.github/workflows/rerun-on-runner-shutdown.yml)
re-runs, once, the failed jobs of a review, scan or triage run whose
runner shut down, when the run is still current (for a pull request, its
head unchanged and the pull request open), and `validate_templates.py`
lists it in `KIT_WORKFLOWS`. The kit workflows
are advisory and run alongside Codex Cloud reviews. The kit checks its
model-generated posts with the repository's public-content checker.

Review, scan and triage use OpenCode Go and the kit's Go default model,
`deepseek-v4.1-flash`, through the OpenCode CLI. No repository variables
override the provider, model or CLI for these workflows. The settings file
sets the review turn limit to 120. The `OPENCODE_API_KEY` and
`ANTHROPIC_API_KEY` secrets are both set. The
[review](https://github.com/bydradev/gh-repo-bootstrapper/actions/runs/46244125662),
[scan](https://github.com/bydradev/gh-repo-bootstrapper/actions/runs/46244125608)
and [triage](https://github.com/bydradev/gh-repo-bootstrapper/actions/runs/46234993031)
runs on 2026-11-29 confirm the provider, model and CLI.

The automated reviewer has no standing permission to file unrelated
findings here. For an issue already opened by `github-actions[bot]`,
the operator adds `needs-triage` to vouch for its current text.
The [triage workflow](../.github/workflows/issue-triage.yml) checks that the
label was added by someone with write access after any edit, retitle or
reopen. Once triage posts a current plan, the operator can apply
`agent:approved` under the usual
[`github-issue-e2e` checks](../.agents/skills/github-issue-e2e/SKILL.md#1-check-approval).
The kit added this path for [gh-agent-kit #80](https://github.com/bydradev/gh-agent-kit/issues/80),
which closed on 2026-11-25.

## Actions minutes default (2026-11-30)

[#323](https://github.com/bydradev/gh-repo-bootstrapper/issues/323) makes the
shared Actions minutes rules the default for every repository type.
[Upgrading](upgrading.md) records how to adopt
the section or leave it out with `--no-actions-minutes-rules`.

## Public-content compatibility (2026-11-30)

[#317](https://github.com/bydradev/gh-repo-bootstrapper/issues/317) compares
the pinned Python and JavaScript checkers and records their shared rules and
intentional differences in [the compatibility notes](public-content-compatibility.md).
[gh-agent-kit #124](https://github.com/bydradev/gh-agent-kit/issues/124)
tracks the JavaScript follow-up.

## Releases and adoption (2026-11-22)

[v0.25.1](https://github.com/bydradev/gh-repo-bootstrapper/releases/tag/v0.25.1)
fixed a partial-adoption case in which a hub could refer to a commit skill
that was not installed. Its templates match v0.25.0.
[v0.25.0](https://github.com/bydradev/gh-repo-bootstrapper/releases/tag/v0.25.0)
shortened the generated agent hub and review guidance. See
[Upgrading](upgrading.md) and the [changelog](../CHANGELOG.md) for the
release history.

The v0.25.0 shared agent instructions were selectively rolled out to seven
downstream repositories, preserving each repository's own instructions and
leaving other template drift for audit. The rollout also updated installations
of gh-agent-kit to v0.7.0.

As of 2026-11-22, audit follow-up pull requests in private repositories
include 11 merged, 17 open and ready for review, and one closed without
merging after a slower runner trial. A further repository's audit is pending.
In the public gh-agent-kit repository,
[#79](https://github.com/bydradev/gh-agent-kit/pull/79) is open and ready
for review.

## Documentation (2026-10-24)

The README is the landing page; the reference that used to follow it lives
in `docs/`, one page per topic, reviewed in pull requests with the code it
describes. The actionlint exceptions this file used to track, with their
evidence from 2026-10-09 to 2026-10-16, are now in
[Existing repositories](existing-repositories.md#prettier-and-actionlint),
since they still apply to every repository that runs actionlint.

## 2026-12-30 · Agent tooling refresh

The rollout updates the repository's [gh-agent-kit installation](../.github/gh-agent-kit.lock) to [v0.14.0](https://github.com/bydradev/gh-agent-kit/releases/tag/v0.14.0).
