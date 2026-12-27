
## Tooling

Run affected CI checks before pushing.

```sh
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```

`cargo fmt --all` fixes formatting.
