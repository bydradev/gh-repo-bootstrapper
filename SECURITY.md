# Security policy

## Reporting a vulnerability

Use GitHub private vulnerability reporting. On the repository’s security page, choose **Report a vulnerability**. If the option is missing, ask a maintainer for a private channel without sharing details.

Describe the affected version or component, the impact and how to reproduce the problem safely. Omit secrets and personal data. Keep reports out of issues, pull requests, discussions and commits. Coordinate disclosure with the maintainer before publishing any details.

## Supported versions

Security fixes land on `main` and ship in the next release; earlier releases
get no backports. A repository the bootstrapper created or adopted keeps the
template files it was given, so it has a fixed template only once it runs
`bootstrap.py --check` and `--adopt` from a copy checked out at that
release's tag, as [`docs/upgrading.md`](docs/upgrading.md) describes. The advisory for a fixed
vulnerability is published with the release that fixes it and names that
release.

## Handling reports

Include a proof of concept in the private advisory only when needed to
reproduce and confirm the report. Suggested fixes are welcome there.
A merged fix follows [CONTRIBUTING.md](CONTRIBUTING.md). The maintainer
provides updates in the advisory until the report is fixed or declined,
with no guaranteed response time.

## Scope

`bootstrap.py` runs locally, on the machine of whoever runs it, under their
own authenticated `gh` CLI session. It has no server component and stores no
credentials. It reads GitHub App secrets from prompts
or environment variables and passes them to `gh` over stdin (never as
command-line arguments, so they stay out of the process list).

The most useful things to report:

- A path where a secret is written to disk, logged, or passed as an argv element.
- A generated workflow that grants more `GITHUB_TOKEN` scope than it needs, is
  triggerable by an untrusted fork PR, or interpolates untrusted input into a
  `run:` block.
- Repository configuration applied by `configure_repo()` that is weaker than
  [GitHub settings](docs/github-settings.md) describes.

Findings in the *generated* templates matter as much as findings in the
bootstrapper: those files are copied into every repository this tool creates.
