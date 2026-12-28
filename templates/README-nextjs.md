# __REPOSITORY_NAME__

> A Next.js project bootstrapped with GitHub Actions, Release Please, and
> Dependabot. Replace this sentence with the product’s purpose and intended users.

| Detail | Value |
|---|---|
| Status | Initial setup |
| Repository type | Next.js |

## Start here

The bootstrapper supplies repository automation but does not create or patch
`package.json`. Add the application scaffold and its project-specific setup
instructions before shipping.

The scaffold's `lint` script must run `eslint --max-warnings=0` and ESLint must report unused disable directives.
Match the [lint baseline's file coverage](docs/lint-baseline.md#lint-policy).

## Local development

Once the application scaffold is in place, install its locked dependencies:

```sh
npm ci
```

On macOS, start the development server with a temporary limit in the current
shell to avoid Watchpack `EMFILE` errors. Keep shell profiles and system
settings unchanged.

```sh
ulimit -n 10240 && npm run dev
```

On other platforms, start the server with `npm run dev`.

For local browser troubleshooting, see
[local-validation-nextjs](.agents/skills/local-validation-nextjs/SKILL.md).

## Verification

Install Chromium for the local Playwright suite, plus any other browsers
required by the repository's projects. Run applicable checks before pushing:

```sh
npx playwright install chromium  # CI adds --with-deps
npm run audit:production
npm run verify:baselines
npm run lint
npm run format:check
npm run typecheck
npm test
npm run build
npm run test:e2e
```

Generated CI runs browser E2E on release merges and manual release workflow
dispatches. Run `npm run test:e2e` locally for UI or interaction changes.
See [local-validation-nextjs](.agents/skills/local-validation-nextjs/SKILL.md#ci-validation-tiers)
for both CI tiers.

`npm run lint:fix` and `npm run format` fix lint and formatting.

The generated `.prettierignore` keeps Prettier off the three workflows the
bootstrapper owns: `pr-title-check.yml`, `release-please.yml` and
`baseline-review.yml`. They must stay verbatim, because a reformatted copy
counts as a local edit and `--adopt` stops replacing it. `ci.yml` and
`test.yml` belong to this repository and stay formatted.

## Deployment

Deployment is application-owned. The generated `release-please.yml` only tests
and creates releases; add any provider-specific deployment workflow separately,
preferably as a release-triggered workflow after the application and provider
configuration have been reviewed.

## Quality baselines

The [lint baseline](docs/lint-baseline.md) records code suppressions and the
[advisory baseline](docs/advisory-baseline.md) records accepted advisories.
Test CI checks suppression parity, baseline row format and runtime advisory
coverage. The weekly Baseline review reports overdue review dates.

## Project guide

- `AGENTS.md`: branch, commit, pull-request, and validation workflow.
- `docs/branch-protection-runbook.md`: how to unblock required GitHub checks.
