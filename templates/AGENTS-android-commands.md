
## Tooling

Run affected checks before pushing.

```sh
./gradlew spotlessCheck  # fix with ./gradlew spotlessApply
./gradlew lintDebug
./gradlew test           # host unit tests
./gradlew assembleDebug
```

The application scaffold and wrapper are repository-owned. Keep local SDK
paths in `local.properties` (uncommitted) and run via `./gradlew`.
When Compose Preview is used under AGP 9.5.1, see `README.md` and
`local-validation-android` for local testing workaround settings.
