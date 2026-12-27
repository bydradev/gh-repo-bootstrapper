---
name: pull-requests
description: Use before committing or preparing, opening, editing, readying, unblocking or merging a PR. Covers attribution and Release Please.
---
<!-- gh-repo-bootstrapper: template-owned; sha256=fc6e230ba3fa4c1d1a54ca9b16a9748ff8c5122e4d2bb49c37bf066798109d17 -->

# Commits and pull requests

Commit coherent steps with [Conventional Commits](https://www.conventionalcommits.org).
Use `type(scope): subject`, with optional scope and a lowercase imperative
without a trailing period.

## When to open

- Before opening any PR, including a draft, require passing local tests and checks,
  clean independent local review and, if gh-agent-kit is installed on the
  trusted base, clean local kit review and scan. Follow `fresh-eyes-review`
  and recheck fixes.
- Push for backup or handover only after the repository's pre-push checks.
- After opening a PR, verify posted Markdown. Before marking a draft ready,
  recheck these gates and the Markdown. For a bot draft, apply
  `fresh-eyes-review` to the current head. Only a verified routine Release
  Please PR limited to generated release metadata skips independent review.
  All other gates still apply. Run hosted checks and reviews that need a
  ready PR. Apply *Definition of done* to the current head and use
  `docs/branch-protection-runbook.md` for blocked required checks.

## Standard PRs

Use one Conventional Commit title for the main change. It sets the squash
subject, changelog entry and version signal. Split distinct changes or list
extras in the body. Based on the full diff, put exactly one line at column zero.

| Body line | Meaning | Title type |
| --- | --- | --- |
| `User-visible: yes` | Changes what the project ships, does or outputs, including help | `feat`, `fix`, `perf`, `revert` or a breaking change |
| `User-visible: no` | Docs available on merge, CI, tests, internal tooling or refactoring | `docs`, `ci`, `test`, `chore`, `build` or `refactor` |

Keep the answer tied to the diff. Mark breaking changes with `!` or a
descriptive `BREAKING CHANGE:` footer. Give `Release-As:` a numeric version.
Keep `BEGIN_COMMIT_OVERRIDE` out of prose. Follow title-check diagnostics.
Body edits rerun the check. Release Please and Dependabot are exempt.

Follow the PR template. After prose, add extra entries at column zero with
bare types, short imperatives and blank lines between them. Omit bullets
and repeats. Put details underneath. The default preset renders only `feat`
(or `feature`), `fix`, `perf` and `revert` and defines no `deps` type.

With `gh`, send multiline bodies using `--body-file` and verify with
`gh pr view <n> --json body --jq .body`.

## Attribution

Credit the actual provider and model for material AI contributions.

- **Commit.** Keep an accurate harness trailer with both details or use
  `Co-Authored-By: <Tool> (<provider> <model>) <address>`.
- **Standard PR body.** Replace the harness footer with a `---` rule and one
  `*Prepared with the assistance of <Tool> (<provider> <model>).*` line.
  Keep commit trailers in commits.
- **Standard squash.** Preserve the commits' trailers and addresses. Add a
  trailer only for material contributions to the change.

Use an attribution address for the tool or a personal noreply address for
your own sign-off (`ID+login@users.noreply.github.com`). Never take the
address from the merge account. Resolve privacy conflicts before publishing.

Tool addresses are Codex `noreply@openai.com`, Antigravity CLI
`224641728+gemini-cli-robot@users.noreply.github.com`, OpenCode
`noreply@opencode.ai`, OMP `noreply@omp.sh` and OMO `noreply@omo.dev`.

## Squash merges

Apply *GitHub operations* and, for bot PRs, `fresh-eyes-review`. Check
required checks, reviews, conversations and operator conditions on the
current head. Reverify if it moves.

- **Standard.** Use the PR title as subject and supply a nonempty message
  with PR prose, extra entries at column zero separated by blank lines,
  release footers and trailers, one per line. Preserve extra entries,
  breaking notes and `Release-As:` exactly. Release Please reads the squash
  commit unless the PR body contains a `BEGIN_COMMIT_OVERRIDE` block. Keep any
  override intact there. Use a one-line message only without extra entries,
  release or breaking notes, or trailers. With `gh pr merge <n> --squash`,
  pass `--subject` and `--body-file`. With `merge_pull_request`, pass
  `merge_method: squash` and `commit_message` explicitly.
- **Release Please.** Leave the generated PR title and body alone. Use
  GitHub's default squash title and body with no custom message or added
  co-author trailer.

Verify the remote message at the squash SHA. Fetch before reading it with
`git show -s --format=%B <sha>`. Report discrepancies immediately.

## Sources

- Which entries render and release, and how a squash body and override block
  are read: release-please v17.6.0 and v17.11.2 with
  conventional-changelog-conventionalcommits 6.1.0, checked 2026-10-18 and
  2026-10-23.
- How a release PR body is read back: release-please v17.6.0 with
  node-html-parser 6.1.11 and 6.1.13, checked 2026-10-22.
- GitHub's default squash message (dashes, then trailers): 24 squash commits
  on gh-repo-bootstrapper's `main`, checked 2026-10-23.
- `merge_pull_request` parameters: the `github/github-mcp-server` README,
  checked 2026-10-16.
