
## Tooling

Run the checks your change affects before pushing:

```sh
ruff format --check .  # check formatting
ruff check .           # lint
mypy .                 # type check
python -m pytest       # tests
```

Install dependencies the way CI does (`uv sync --locked` with the dev group or
extra when `uv.lock` exists); `local-validation-python` gives the full order.
