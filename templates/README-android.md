# __REPOSITORY_NAME__

> An Android project bootstrapped with GitHub Actions, Release Please, and
> Dependabot. Replace this sentence with the project's purpose and intended users.

| Detail | Value |
|---|---|
| Status | Initial setup |
| Toolchain | Android SDK (the app's own `compileSdk`, `targetSdk` and `minSdk`), JDK 17, the Gradle version the app's AGP needs |

## Start here

The bootstrapper supplies repository infrastructure, but deliberately leaves
application source, Gradle build files, and wrapper files under application ownership.
Add the Android application scaffold and Gradle wrapper before shipping:

1. Initialise the application scaffold with a compatible Gradle wrapper (`gradlew`).
2. Add your application build configuration (`settings.gradle.kts`, `build.gradle.kts`).
3. Ensure JDK 17 is configured for Gradle builds and local verification.
4. Apply the [Spotless](https://plugins.gradle.org/plugin/com.diffplug.spotless)
   Gradle plugin (`com.diffplug.spotless`) with a Kotlin formatter such as
   ktfmt. CI runs `./gradlew spotlessCheck` on every pull request and stops
   with an error until the task exists.

## Local development

Configure your Android SDK location in `local.properties` (kept uncommitted):

```properties
sdk.dir=/path/to/android/sdk
```

## Verification

Run the fast checks locally through the Gradle wrapper:

```sh
./gradlew spotlessCheck lintDebug testDebugUnitTest
```

CI runs fast checks on pull requests and ordinary pushes to `main`. Full
validation (`./gradlew check`) runs before releases. For device testing
and the AGP 9.5.1 Compose Preview workaround, see
[local-validation-android](.agents/skills/local-validation-android/SKILL.md).

## Project guide

- `AGENTS.md`: branch, commit, pull-request, and validation workflow.
- `docs/branch-protection-runbook.md`: how to unblock required GitHub checks.
