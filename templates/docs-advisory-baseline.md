# Advisory Baseline

Record accepted third-party dependency advisories here. Use the
[lint baseline](lint-baseline.md) for code suppressions.

## Production audit

CI enforces zero undocumented findings at any severity. `npm run audit:production`
checks the JSON report from `npm audit --omit=dev --json` against the runtime
rows below and fails if the table is missing or malformed. Severity guides
urgency. npm's `--audit-level` changes the npm exit code without filtering
the report. Development-only rows cannot satisfy the production gate.

## Accepting an advisory

Fix the source or upgrade past the advisory first. Accept it only when neither
path is currently safe or compatible. Record its GitHub advisory ID
(`GHSA-xxxx-xxxx-xxxx`), package, severity, `runtime` or `dev` scope, reason,
concrete re-check trigger and ISO review date (`YYYY-MM-DD`).

## Dependabot alerts

Dismiss an alert only once its matching advisory row is on `main`, and cite
this document and the row's re-check trigger in the dismissal comment.
Reassess the evidence and scope before dismissing an open alert. For example,
a dependency moving to runtime scope can reopen an automatically dismissed
alert. Keep the preset that dismisses low-impact development alerts off. If
it is already on, record any unfixable advisory even when it auto-dismisses.

Accepted advisories are not self-cleaning. The weekly Baseline review flags
manual dismissals without rows and rows
with open alerts. An alert that is fixed, automatically dismissed or absent
needs no dismissal. Revisit acceptance whenever its trigger occurs or its
review date arrives.

## Accepted advisories

There are currently no accepted dependency advisories.

| GHSA | Package | Severity | Scope (runtime/dev) | Why not fixed | Re-check trigger | Review date |
| ---- | ------- | -------- | ------------------- | ------------- | ---------------- | ----------- |
