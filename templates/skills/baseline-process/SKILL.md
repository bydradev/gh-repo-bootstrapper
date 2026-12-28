---
name: baseline-process
description: "Use before adding an inline suppression, accepting an advisory, dismissing a Dependabot alert or editing either baseline."
---

# Baseline process

Follow the [lint baseline](../../../docs/lint-baseline.md) for suppression
acceptance and the [advisory baseline](../../../docs/advisory-baseline.md) for
the row format and re-check triggers.

Fix the issue or upgrade first. Document unavoidable suppressions and accepted
advisories before landing. Dismiss a Dependabot alert only after its matching
row is on `main`. Check that the row still matches the alert and its scope,
and cite the row and its re-check trigger in the dismissal comment. Keep the
low-impact development alert auto-dismiss preset off. Record unfixable
advisories even when GitHub has auto-dismissed them.

For ESLint configuration and coverage, see `local-validation-nextjs`.

GitHub Docs, *Dependabot auto-triage rules*, checked 2026-10-21, documents
that changes in dependency scope can reopen auto-dismissed alerts.

| Check | What it checks |
| --- | --- |
| `npm run audit:production` | Blocks test CI when a runtime advisory at any severity lacks a matching runtime row. |
| `npm run verify:baselines` | Blocks test CI on missing or orphaned suppression rows, malformed baseline rows or invalid ISO review dates. |
| `npm run review:baselines` | Weekly **Baseline review** reports upcoming and overdue reviews, orphaned advisories, Dependabot alert discrepancies, release pipeline health and expiry of `public/.well-known/security.txt` when present. Review-date expiry never blocks a PR. |
