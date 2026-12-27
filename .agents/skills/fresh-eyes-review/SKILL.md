---
name: fresh-eyes-review
description: Use before completing substantial work, readying a branch or PR for review, or handling review findings.
---
<!-- gh-repo-bootstrapper: template-owned; sha256=9261ddd1151a84edf5b59384868b0d1f0ad8cfbe184596ae05d716ee0fb00186 -->

# Independent fresh-eyes review

## When review is required

Treat behaviour, interfaces, data, migrations, dependencies, permissions,
CI, releases, generated output and agent rules as substantial. Include
cross-cutting edits and any change with uncertain impact.

- Dependabot PRs always require independent review.
- For Release Please, verify the bot author and full diff. Check the
  proposed version, changelog, scope and release consequences yourself.
  Only routine Release Please PRs containing exclusively generated release
  metadata are exempt from independent review. Require review if unsure.
  All other checks and authorization requirements still apply.
- Before opening any PR, including a draft, require clean independent local
  review. Outside PR work, only isolated, low-risk edits may skip independent
  review where repository rules allow it.

Use another agent or person. A separate agent may use the same harness
and model. Prefer stronger reasoning and another model family when available.

Review each substantial phase and the whole change before completion. One
review covers both for the same outcome, base and head. Follow up on material
changes, including fixes. For rebases and immaterial edits apply
`review-guidelines`. Obtain missing coverage or report a blocker.

The required independent fresh-eyes review checks the operator request,
requirements, linked issue, PR metadata, validation evidence and all prior
review findings. Hand over these sources, the diff, base and head commits,
base review rules and any commits since earlier reports. The reviewer
independently applies `review-guidelines` to the full handoff. Native local
kit checks take the committed diff as their review input.

Use the trusted base to verify whether gh-agent-kit is installed and to
determine its criteria and native local checks for the selected runtime.
If the base verifiably has no installed kit, including on first-install PRs,
run standard checks and independent fresh-eyes review without running the
proposed head kit. If base kit information is unreadable or incomplete,
obtain verified coverage or report a blocker.

With gh-agent-kit installed on the trusted base, also complete its local review
and security scan before opening a PR. Follow the trusted repository and kit
launch instructions for which command to use, where to obtain it and where to
run it. Run each native check on all supported inputs, using supported
partitions when the whole change exceeds a documented input limit.
Before running a check, classify unsupported inputs or runtimes only by
the trusted base kit's documented support boundaries.

Assign a separate read-only local agent for each check with a documented
support gap, an explicit unsupported-input result from the trusted kit, or
multiple native partitions. Keep the review and scan agents independent of
each other and of fresh-eyes review. Each applies the trusted base's installed
kit criteria and repository rules to the listed coverage gaps, including any
unreviewed prior findings, and to behaviour that crosses coverage boundaries.
For every partitioned check, review interactions between partitions even when
every path is natively supported. Complete any required specialist visual and
privacy checks. Verify scan candidates independently as the kit requires.

Record coverage, findings and limits for every run on the same base and head.
Before reporting clean, verify complete coverage for each check across the
full change. Missing coverage blocks readiness. This fallback cannot replace
a failed native run or any hosted check.

## Handling findings

Reproduce or trace each finding on the current code before changing anything.
Apply this to every reviewer, including bots.

- **Valid and in scope.** Fix the cause regardless of severity and check
  sibling sites. Add a regression test that fails before the fix or explain
  why it cannot be automated. Reply by ID with commit and evidence.
- **Unfounded.** Reply by ID with the guard, test or documented trade-off.
  Never change code solely to satisfy a reviewer.
- **Disputed.** Resolve with evidence and explain severity changes. Ask the
  operator to decide unresolved disputes over blockers and any risk acceptance
  or deferral. Handle out-of-scope findings through repository rules.

After fixes, rerun affected local tests, reviews and scans on the revision
to be opened. Repeat until all required coverage is complete and clean.
Local rounds have no fixed limit and do not count as hosted rounds.
Apply the hosted verdicts and three-round cap for open blockers in
`review-guidelines`. For a genuine blocker or operator decision, give the
findings, changes per round, options and recommendation. Recover from
reviewer failures using permitted tools and permissions.

## Optional cross-family review recipe

Use `worktrees-and-scratch`. Save the handoff and prompt there, telling
the reviewer to follow the saved rules instead of the worktree's. Use the
base commit's copy. Only confirmed absence permits the head copy.
Stop on read errors. Set `base` and `head` to the reviewed commits and
`scratch` to the scratch directory.

```sh
(
  set -e
  rules=.agents/skills/review-guidelines/SKILL.md
  git diff "$base...$head" > "$scratch/review.diff"
  entry=$(git ls-tree --full-tree "$base" -- "$rules")
  revision=$base
  if [ -z "$entry" ]; then revision=$head; fi
  git show "$revision:$rules" > "$scratch/review-guidelines.md"
  test -s "$scratch/review-guidelines.md"
)
```

Only after success, run the reviewer read-only inside a worktree.
Assess the report as above and remove the scratch files.
