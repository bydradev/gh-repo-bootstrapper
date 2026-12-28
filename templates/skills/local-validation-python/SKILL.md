---
name: local-validation-python
description: "Use before Python dependency setup, worktree setup or local checks with ruff, mypy or pytest."
---

# Local validation for Python

If `## Project specifics` in `AGENTS.md` names a repository-owned validation
skill, load it first; where it is narrower, it governs.

For pre-push commands, see `## Tooling` in `AGENTS.md`.

## Dependencies

Check the repository-owned `.github/workflows/test.yml`. The generated workflow
requires a cache manifest (`uv.lock`, `pyproject.toml` or `requirements*.txt`).
An empty root `requirements-dev.txt` is enough when there are no dependencies.
The install step reads root files in this order:

1. `uv.lock` → `uv sync --locked`, explicitly selecting any declared `dev` extra
   and group. If the lockfile is stale, run `uv lock` and commit it.
2. `requirements-dev.txt`, then `requirements.txt` if the dev file is absent.
3. `pyproject.toml` or `setup.py` → editable install for a package. Otherwise,
   CI installs the dependencies declared in `pyproject.toml` after checking
   `requires-python`. CI includes the declared `dev` extra and group in both cases.

A manifest in a subdirectory or with a name such as `requirements-test.txt`
can satisfy the cache without supplying dependencies. A lone `setup.py`
does not satisfy the cache. A `[build-system]` table identifies a package
unless `[tool.uv] package` overrides it. Legacy `setup.py` or a `setup.cfg`
with setuptools metadata next to `pyproject.toml` can also identify a package.
Use `requirements-dev.txt` when CI cannot read the dev set, for example from
Poetry's tool-specific metadata.

## Dependabot

As generated, `.github/dependabot.yml` covers GitHub Actions only: a new
repository has no manifest, and a `pip` entry would fail on every run until one
exists. Once the manifest is committed, add this entry under `updates:` if the
file has none. It holds the core tools at their current major, since a major
bump needs deliberate adoption, and groups their updates. Use
`package-ecosystem: uv` rather than `pip` once `uv.lock` is committed, so
Dependabot updates the lockfile too.

```yaml
  - package-ecosystem: pip
    directory: "/"
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
    open-pull-requests-limit: 10
    ignore:
      - dependency-name: ruff
        update-types: ["version-update:semver-major"]
      - dependency-name: mypy
        update-types: ["version-update:semver-major"]
      - dependency-name: pytest
        update-types: ["version-update:semver-major"]
    groups:
      dev-dependencies:
        patterns:
          - ruff
          - mypy
          - pytest
          - pytest-*
```

## Worktrees

A worktree needs its own virtual environment: create it inside that worktree
and remove it with the worktree. Never copy `.venv/` or tool caches
(`.mypy_cache/`, `.ruff_cache/`, `.pytest_cache/`) into a verification copy.

## Sources

- When uv builds a project: uv's "Configuring projects" docs, checked
  2026-10-15.
- What `uv init` writes: uv's "Creating projects" docs, checked 2026-10-15.
- Which files the pip cache hashes, and that it stops when none exists:
  `actions/setup-python` v7.0.0, `src/cache-distributions/pip-cache.ts`,
  `cache-distributor.ts` and `constants.ts`, checked 2026-10-21.
- Why a `pip` entry fails without a manifest: GitHub's Dependabot options
  reference (`package-ecosystem`) and dependabot-core's
  `python/lib/dependabot/python/file_fetcher.rb`, checked 2026-10-21.
