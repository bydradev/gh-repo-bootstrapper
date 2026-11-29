## Actions minutes

This narrows *Autonomy and escalation*. Each push to a pull request, and each
edit of its title or body, starts billed workflow runs.

- Merge `main` into a pull request branch only to resolve a conflict GitHub
  reports or to pick up a change the pull request needs. Where branch
  protection does not require branches to be up to date, a merge that only
  keeps the branch current just adds a run.
- Run the local checks before pushing, and push a batch of fixes together, not
  one push per fix. Don't push while the pull request's CI is still running
  unless the push fixes that run.
- Write the pull request's title and body in full before opening it, and don't
  edit them afterwards, except to fix something wrong, such as a review
  finding.

This never overrides a required check or a review finding: when an update must
land, push it.
