## Android projects

When the repository already has an Android capture capability (such as Compose
preview tests, layout snapshot tests, or connected device captures via `adb
shell screencap -p` or Gradle connected tasks), use that capability against
local or fictional fixture data and follow its existing setup instructions.
Do not assume a particular native capture tool, command, device, or dependency:
this template does not create any of them.

- **Formatter:** Keep source formatting checks passing. Run tasks such as
  `./gradlew spotlessCheck` or `./gradlew spotlessApply` on Kotlin and Gradle
  sources without altering image assets, capture fixtures or baseline manifests.
- **Emulator selection:** For emulator captures, use a pinned, deterministic
  Android Virtual Device (AVD) that runs headless. Record the device profile,
  system image API level, dimensions, density, theme and font scale. Avoid
  unpinned or ad hoc physical devices whose system state can change between runs.
- **Fixture isolation:** Use reproducible, synthetic in-memory or sandbox data.
- **Artifact-review boundaries:** A successful capture or
  `./gradlew connectedCheck` does not grant visual or privacy approval.
  Document the project's capture commands and launch details in the application repository.
