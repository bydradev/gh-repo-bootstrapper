# Lint Baseline

Record inline code suppressions here, including `eslint-disable`,
`@ts-expect-error`, and `eslint` configuration comments that change a rule for
one file. Record accepted dependency advisories in [docs/advisory-baseline.md](advisory-baseline.md).

Lint is mostly self-cleaning when `npm run lint` meets both requirements in the policy below
and covers the files the baseline verifier scans. For ESLint directives,
without either requirement, a stale baseline row only surfaces at its review date
if its directive remains in the source.

## Lint policy

`npm run lint` must run `eslint --max-warnings=0` with unused disable directives reported.
ESLint 9 enables `reportUnusedDisableDirectives: "warn"` by default. With
ESLint 8, enable reporting explicitly, for example with
`--report-unused-disable-directives`. The application's `package.json` and ESLint
config must keep these checks enabled.

Cover every file `scripts/verify-baselines.mjs` scans: `.js`, `.jsx`, `.mjs`,
`.cjs`, `.ts`, `.tsx`, `.mts` and `.cts` files outside `.git`, `node_modules`,
`.next`, `upstream`, `coverage`, `playwright-report` and `test-results`.
For example, `eslint src` misses directives under `scripts/`.

## Accepting a suppression

1. Fix the code when possible. Never turn a rule off globally to silence one instance.
2. For an unavoidable false positive, use
   `// eslint-disable-next-line <rule> -- <reason>` and add a matching row.
   Prefer `@ts-expect-error` for TypeScript so an unused directive fails the check.
3. Use a repository-relative file path and an ISO date (`YYYY-MM-DD`).
   The review cadence is six months from acceptance.

Remove a stale directive and its row together. ESLint reports unused disable
directives when configured as above. Unused `@ts-ignore`, `@ts-nocheck` and
`eslint` configuration comments rely on review. The weekly Baseline review
flags overdue rows without blocking PRs.

## Accepted suppressions

There are currently no accepted inline suppressions.

| # | Rule | File | Why this is accepted | Review date |
| - | ---- | ---- | ------------------- | ----------- |
