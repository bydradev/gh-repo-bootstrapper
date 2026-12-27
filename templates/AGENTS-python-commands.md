
## Tooling

Run affected checks before pushing.

```sh
ruff format --check .
ruff check .
mypy .
python -m pytest
```

Install dependencies as CI does (`uv sync --locked` with the dev group or
extra when `uv.lock` exists). `local-validation-python` gives the full order.
