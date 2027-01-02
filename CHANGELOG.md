# Changelog

## [0.31.8](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.7...v0.31.8) (2027-01-02)


### Bug Fixes

* preserve migration guidance when a continuation repeats ([8ed2be8](https://github.com/bydradev/gh-repo-bootstrapper/commit/8ed2be8c85a1a745e5281951a3e74ab04109c74e))

## [0.31.7](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.6...v0.31.7) (2026-12-29)


### Bug Fixes

* **templates:** preserve migration guidance across blank lines ([f2a4c4d](https://github.com/bydradev/gh-repo-bootstrapper/commit/f2a4c4db7071cb92bc38498bab0b3ffd93c0f018))

## [0.31.6](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.5...v0.31.6) (2026-12-29)


### Bug Fixes

* **templates:** check which migration instructions survive scope recovery ([c8f5f1a](https://github.com/bydradev/gh-repo-bootstrapper/commit/c8f5f1a87390d0d04485a1df39bb11a964db9b16))

## [0.31.5](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.4...v0.31.5) (2026-12-29)


### Bug Fixes

* **templates:** check every recovered breaking-note continuation ([cdf7c25](https://github.com/bydradev/gh-repo-bootstrapper/commit/cdf7c255b301aa9751d5b80da4b90264dd7ab996))

## [0.31.4](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.3...v0.31.4) (2026-12-29)


### Bug Fixes

* **templates:** preserve earlier migration notes during scope recovery ([40a7dbf](https://github.com/bydradev/gh-repo-bootstrapper/commit/40a7dbff0c04e3ad7c5032c16cd4c054dd6b7519))

## [0.31.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.2...v0.31.3) (2026-12-29)


### Bug Fixes

* **templates:** check release changes for each squash layout ([feb0e13](https://github.com/bydradev/gh-repo-bootstrapper/commit/feb0e1366059c906028e8cdf5ff1c948d0fca7c2))

## [0.31.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.1...v0.31.2) (2026-12-29)


### Bug Fixes

* **templates:** catch changelog errors in squash commits and footers ([bee0321](https://github.com/bydradev/gh-repo-bootstrapper/commit/bee03215164a1c59484ca672641408599c54ab38))

## [0.31.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.31.0...v0.31.1) (2026-12-29)


### Bug Fixes

* **templates:** correct release detection and pre-merge checks ([339b52c](https://github.com/bydradev/gh-repo-bootstrapper/commit/339b52cdbffebce9a432fa3459d3fff7cc5e4878))

## [0.31.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.30.0...v0.31.0) (2026-12-28)


### Features

* **templates:** apply the seven-day release wait to every dependency change ([b98f9b8](https://github.com/bydradev/gh-repo-bootstrapper/commit/b98f9b86b48915bb827c174c6bc9a8e037d6b949))
* **templates:** apply the seven-day release wait to every dependency change ([b98f9b8](https://github.com/bydradev/gh-repo-bootstrapper/commit/b98f9b86b48915bb827c174c6bc9a8e037d6b949))
* **templates:** require clean local reviews and simplify agent instructions ([d8c5d70](https://github.com/bydradev/gh-repo-bootstrapper/commit/d8c5d70c24eb1e22ed028017386fbb1ce3082227))
* **templates:** shorten agent skills and clarify validation steps ([dfbaa70](https://github.com/bydradev/gh-repo-bootstrapper/commit/dfbaa7020bbdb30e9fac9463034a94cf74966c11))
* **templates:** shorten generated tooling instructions ([ad35c9d](https://github.com/bydradev/gh-repo-bootstrapper/commit/ad35c9d1bef16ec3c1c7af41a4e327d47c93dd7f))


### Bug Fixes

* keep generated review rules aligned during partial adoption ([8c61f84](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c61f840f40993b7bbad47ff611d1ad783acc10a))
* **templates:** ignore Wrangler .dev.vars secrets files ([89d249d](https://github.com/bydradev/gh-repo-bootstrapper/commit/89d249d6428453d17456c4ab42eba79ce8238e4d))
* **templates:** ignore Wrangler .dev.vars secrets files ([89d249d](https://github.com/bydradev/gh-repo-bootstrapper/commit/89d249d6428453d17456c4ab42eba79ce8238e4d))
* **templates:** scope the release wait to third-party code and define early approval ([5e2a006](https://github.com/bydradev/gh-repo-bootstrapper/commit/5e2a006d3826df036905008b7475e5d2628aac0a))
* **templates:** scope the release wait to third-party code and define early approval ([5e2a006](https://github.com/bydradev/gh-repo-bootstrapper/commit/5e2a006d3826df036905008b7475e5d2628aac0a))
* validate complete Release-As versions before merging ([034ec4b](https://github.com/bydradev/gh-repo-bootstrapper/commit/034ec4b80421fdc29d27160016d22230cd70e0e2))

## [0.30.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.29.3...v0.30.0) (2026-12-14)


### Features

* generate security policies by repository visibility ([142e6f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/142e6f53eb1ca28b504bc9970e35a6e10e39fafb))
* respect the repository's weekly baseline runner during adoption ([47c086b](https://github.com/bydradev/gh-repo-bootstrapper/commit/47c086bda643cce76b05c1010b9ee49b61fe9622))


### Bug Fixes

* align setup-node pins in generated Next.js workflows ([d34e43c](https://github.com/bydradev/gh-repo-bootstrapper/commit/d34e43c833f381a3c9afafb40aad7a141271c52c))

## [0.29.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.29.2...v0.29.3) (2026-12-13)


### Bug Fixes

* allow independent reviewers to use the same harness and model ([cb608c3](https://github.com/bydradev/gh-repo-bootstrapper/commit/cb608c3ae2afd477f84c7ca185da77aa7ae961cb))

## [0.29.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.29.1...v0.29.2) (2026-12-12)


### Bug Fixes

* exempt routine Release Please metadata from independent review ([6940ea2](https://github.com/bydradev/gh-repo-bootstrapper/commit/6940ea24b8f4cd55b2c3158fb7bd5778b8fa139f))

## [0.29.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.29.0...v0.29.1) (2026-12-12)


### Bug Fixes

* separate PR readiness from merge authority in generated agent rules ([41bfdbe](https://github.com/bydradev/gh-repo-bootstrapper/commit/41bfdbe295f251dffd4e10cbfc3c7e5c4739803b))

## [0.29.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.28.1...v0.29.0) (2026-11-30)


### ⚠ BREAKING CHANGES

* Without `--no-actions-minutes-rules`, `--check` now reports drift and exits 1 for a previously aligned hub without the shared Actions minutes section. Run `--adopt` to add it, or pass `--no-actions-minutes-rules` to both commands to keep it absent. If the released v0.28.0 section is already installed, review the wording diff and run `--adopt --replace-generated-sections` to update it.

### Features

* include Actions minutes rules by default ([d2a42cb](https://github.com/bydradev/gh-repo-bootstrapper/commit/d2a42cb466a5ceffeac5b53be7a015ee9caade32)), closes [#323](https://github.com/bydradev/gh-repo-bootstrapper/issues/323)

## [0.28.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.28.0...v0.28.1) (2026-11-30)


### Bug Fixes

* detect drift in shared workflow action pins ([#320](https://github.com/bydradev/gh-repo-bootstrapper/issues/320)) ([99cc21f](https://github.com/bydradev/gh-repo-bootstrapper/commit/99cc21faf2afd75fb366db7cc0f24f70a931c208))
* synchronize shared action pins in workflow templates ([#318](https://github.com/bydradev/gh-repo-bootstrapper/issues/318)) ([140e2bc](https://github.com/bydradev/gh-repo-bootstrapper/commit/140e2bc4fe6925bbc490e5c83a2cc22f952a1fc0))

## [0.28.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.27.1...v0.28.0) (2026-11-29)


### Features

* add shared actions minutes rules ([#311](https://github.com/bydradev/gh-repo-bootstrapper/issues/311)) ([3f73585](https://github.com/bydradev/gh-repo-bootstrapper/commit/3f73585c159ec5d4cec78d69851ea4f0485c036c))
* generate up-front authorization guidance ([3f73585](https://github.com/bydradev/gh-repo-bootstrapper/commit/3f73585c159ec5d4cec78d69851ea4f0485c036c))
* **nextjs:** extend Cloudflare deployment rules ([#309](https://github.com/bydradev/gh-repo-bootstrapper/issues/309)) ([68633e9](https://github.com/bydradev/gh-repo-bootstrapper/commit/68633e91ac9074d090238bae79fd50729465895c))


### Bug Fixes

* recognise generated stop-and-ask sections in vendored skill guidance ([68633e9](https://github.com/bydradev/gh-repo-bootstrapper/commit/68633e91ac9074d090238bae79fd50729465895c))

## [0.27.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.27.0...v0.27.1) (2026-11-24)


### Bug Fixes

* let a draft PR become ready on the checks that can run locally ([#295](https://github.com/bydradev/gh-repo-bootstrapper/issues/295)) ([9f3c91c](https://github.com/bydradev/gh-repo-bootstrapper/commit/9f3c91c6b2febf1fc72a915856c932a9ff82d8b2))

## [0.27.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.26.0...v0.27.0) (2026-11-24)


### Features

* say when to open a PR and how to size commits in the pull-requests skill ([#293](https://github.com/bydradev/gh-repo-bootstrapper/issues/293)) ([4e661b2](https://github.com/bydradev/gh-repo-bootstrapper/commit/4e661b2dead82d06cf5d58964c98167026d0ae8f))

## [0.26.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.25.1...v0.26.0) (2026-11-23)


### Features

* generate .claude/settings.json with session links off ([fe1047d](https://github.com/bydradev/gh-repo-bootstrapper/commit/fe1047df3efeca665a13f29992bd5945de011dc7))
* **nextjs:** add opt-in Cloudflare deployment rules and app directory ([737d243](https://github.com/bydradev/gh-repo-bootstrapper/commit/737d24381b12ed60ac49d6555739b479e79f8438))

## [0.25.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.25.0...v0.25.1) (2026-11-20)


### Bug Fixes

* preserve partial agent hubs until the commit skill is ready ([92b9e11](https://github.com/bydradev/gh-repo-bootstrapper/commit/92b9e11bb185c6b2f0f697f05cc0dcc72f8434da))

## [0.25.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.6...v0.25.0) (2026-11-20)


### Features

* shorten the generated agent hub ([50bac57](https://github.com/bydradev/gh-repo-bootstrapper/commit/50bac577055cab19df5cdbfc0bbd2a5dbde40aed))
* shorten the generated review checklist and sample report ([f144a83](https://github.com/bydradev/gh-repo-bootstrapper/commit/f144a83c79cacffe9379f6ea71766af3089f1f22))


### Bug Fixes

* **android:** consolidate validation guidance ([c30ba5c](https://github.com/bydradev/gh-repo-bootstrapper/commit/c30ba5c1008c0288a2a8a26de0a48718c07aaf63))
* **android:** keep subtasks within their operation ([aa29528](https://github.com/bydradev/gh-repo-bootstrapper/commit/aa2952862f24f8d4db005d3648e845d2ca3ed45f))
* clarify when a rebased change needs another review ([11be32b](https://github.com/bydradev/gh-repo-bootstrapper/commit/11be32b64348773f4600aeb417a2b8e8f54719e8))
* clarify when one independent review covers both gates ([1dd5dae](https://github.com/bydradev/gh-repo-bootstrapper/commit/1dd5dae4614fad37cf7557a1cdb07ef984798424))
* **nextjs:** simplify local validation guidance ([0d9052c](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d9052c7026063999e00fd21710b55e5791d0a92))
* require complete review coverage before a rebase addendum ([7e62625](https://github.com/bydradev/gh-repo-bootstrapper/commit/7e626251e9598e9997fd4cfeb9471e1aba3bdbf6))
* withhold a new agent hub until its commit skill is ready ([2420b10](https://github.com/bydradev/gh-repo-bootstrapper/commit/2420b1063507184eff14bfe9bf0789b67c9e5791))

## [0.24.6](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.5...v0.24.6) (2026-11-17)


### Bug Fixes

* fail an extra entry that the squash block drops ([#250](https://github.com/bydradev/gh-repo-bootstrapper/issues/250)) ([6cc1277](https://github.com/bydradev/gh-repo-bootstrapper/commit/6cc127718daf85d85fa108bad3bef7cf688c6928))

## [0.24.5](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.4...v0.24.5) (2026-11-17)


### Bug Fixes

* fail a breaking change that the squash block makes a plain one ([#247](https://github.com/bydradev/gh-repo-bootstrapper/issues/247)) ([87a0a3b](https://github.com/bydradev/gh-repo-bootstrapper/commit/87a0a3be2a525082271db972548b5c7c7c454133))

## [0.24.4](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.3...v0.24.4) (2026-11-17)


### Bug Fixes

* fail a bare breaking-change marker under a releasing title ([#244](https://github.com/bydradev/gh-repo-bootstrapper/issues/244)) ([e160ff6](https://github.com/bydradev/gh-repo-bootstrapper/commit/e160ff6a0969ad9a22fee4eff1d9cf320c5259ec))
* name both breaking-change markers in the empty-footer exception ([#241](https://github.com/bydradev/gh-repo-bootstrapper/issues/241)) ([5a79456](https://github.com/bydradev/gh-repo-bootstrapper/commit/5a794565cea7f1d07654359370616c151d29c8ec))
* read a cancelled run's jobs before the weekly review looks past it ([7b360f8](https://github.com/bydradev/gh-repo-bootstrapper/commit/7b360f8f9aa33e0965bbd6b4340590014f22af3b))
* refuse to tag a release merge tested without the full suite ([#245](https://github.com/bydradev/gh-repo-bootstrapper/issues/245)) ([7b360f8](https://github.com/bydradev/gh-repo-bootstrapper/commit/7b360f8f9aa33e0965bbd6b4340590014f22af3b))

## [0.24.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.2...v0.24.3) (2026-11-16)


### Bug Fixes

* name the empty breaking-change footer in the user-visible rule ([#236](https://github.com/bydradev/gh-repo-bootstrapper/issues/236)) ([5c8f47d](https://github.com/bydradev/gh-repo-bootstrapper/commit/5c8f47d424ae4cb5040eb9a1ffa1cee4038d50d5))

## [0.24.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.1...v0.24.2) (2026-11-16)


### Bug Fixes

* correct what the nextjs release workflow says a main push runs ([#233](https://github.com/bydradev/gh-repo-bootstrapper/issues/233)) ([85721a8](https://github.com/bydradev/gh-repo-bootstrapper/commit/85721a84d9164a5899be2c3a2809f89de3a6e60f))

## [0.24.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.24.0...v0.24.1) (2026-11-16)


### Performance Improvements

* run the title check, release job and baseline review on ubuntu-slim ([#231](https://github.com/bydradev/gh-repo-bootstrapper/issues/231)) ([1186f0f](https://github.com/bydradev/gh-repo-bootstrapper/commit/1186f0f20d6ab78e556718d44acc157397b8626e))

## [0.24.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.23.3...v0.24.0) (2026-11-13)


### Features

* cancel superseded main runs and skip e2e on ordinary pushes ([#227](https://github.com/bydradev/gh-repo-bootstrapper/issues/227)) ([44fcc5f](https://github.com/bydradev/gh-repo-bootstrapper/commit/44fcc5f327c7e30b2d9aa359c814b4b8ca20d915))

## [0.23.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.23.2...v0.23.3) (2026-11-12)


### Bug Fixes

* **templates:** validate the android gradle wrapper and cache gradle ([#224](https://github.com/bydradev/gh-repo-bootstrapper/issues/224)) ([fc2f8b2](https://github.com/bydradev/gh-repo-bootstrapper/commit/fc2f8b216ddc019a5f4d09dc77f53841241eaa2d))

## [0.23.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.23.1...v0.23.2) (2026-11-12)


### Bug Fixes

* **templates:** fit the android guidance to any app ([#221](https://github.com/bydradev/gh-repo-bootstrapper/issues/221)) ([d7931f3](https://github.com/bydradev/gh-repo-bootstrapper/commit/d7931f355eb84e82fe4d73cbf2d0f6077f119f29))

## [0.23.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.23.0...v0.23.1) (2026-11-12)


### Bug Fixes

* **templates:** stop android pr checks clearly when spotless is missing ([#219](https://github.com/bydradev/gh-repo-bootstrapper/issues/219)) ([417d7fc](https://github.com/bydradev/gh-repo-bootstrapper/commit/417d7fcb170f001a5ac4bdc331c484f835b6aa01))

## [0.23.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.22.0...v0.23.0) (2026-11-11)


### Features

* add android repository type ([#216](https://github.com/bydradev/gh-repo-bootstrapper/issues/216)) ([3019b5b](https://github.com/bydradev/gh-repo-bootstrapper/commit/3019b5b9b98dc4a494f4efa19220987777fa553f))
* add android validation and review support ([#218](https://github.com/bydradev/gh-repo-bootstrapper/issues/218)) ([757c10f](https://github.com/bydradev/gh-repo-bootstrapper/commit/757c10f21edefe19a9cd7623a7bb302024bdf272))

## [0.22.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.21.3...v0.22.0) (2026-10-28)


### Features

* trim the generated agent skills ([#208](https://github.com/bydradev/gh-repo-bootstrapper/issues/208)) ([2016503](https://github.com/bydradev/gh-repo-bootstrapper/commit/20165036f0014f0cddd1fb2cb4e9f91c23ba4765))

## [0.21.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.21.2...v0.21.3) (2026-10-27)


### Bug Fixes

* **templates:** explain when dependabot capitalises its pr titles ([#199](https://github.com/bydradev/gh-repo-bootstrapper/issues/199)) ([2f349b3](https://github.com/bydradev/gh-repo-bootstrapper/commit/2f349b30aebf6c3c557b26eac5e809c82c9448fb))

## [0.21.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.21.1...v0.21.2) (2026-10-27)


### Bug Fixes

* **templates:** have reviewers read event text from the event file ([#194](https://github.com/bydradev/gh-repo-bootstrapper/issues/194)) ([9603611](https://github.com/bydradev/gh-repo-bootstrapper/commit/9603611926b2f5b3cc4e872612577f7879c67d2a))
* **templates:** keep the account's email address out of merge messages ([#195](https://github.com/bydradev/gh-repo-bootstrapper/issues/195)) ([b927984](https://github.com/bydradev/gh-repo-bootstrapper/commit/b9279846f050b02971b84c733aea965d5c2076d5))

## [0.21.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.21.0...v0.21.1) (2026-10-26)


### Bug Fixes

* **templates:** read the pull request from the event file in the title check ([#191](https://github.com/bydradev/gh-repo-bootstrapper/issues/191)) ([085d662](https://github.com/bydradev/gh-repo-bootstrapper/commit/085d66213a1723b29d8547237579890473aa4057))

## [0.21.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.20.1...v0.21.0) (2026-10-25)


### Features

* keep a managed block of .gitignore and .prettierignore in step on adopt ([#190](https://github.com/bydradev/gh-repo-bootstrapper/issues/190)) ([159af34](https://github.com/bydradev/gh-repo-bootstrapper/commit/159af34eb7d2604e0d88736cc520d81d0d926b8c))
* review the security.txt expiry in the weekly baseline review ([#189](https://github.com/bydradev/gh-repo-bootstrapper/issues/189)) ([f95f45c](https://github.com/bydradev/gh-repo-bootstrapper/commit/f95f45c1445c7a5322dbb023401bb29fc0e71f03))
* turn on secret scanning, CodeQL and fork-run approval for public repositories ([#187](https://github.com/bydradev/gh-repo-bootstrapper/issues/187)) ([41acd8c](https://github.com/bydradev/gh-repo-bootstrapper/commit/41acd8c27d8bbf79aa6ee3864a45600510a4c3d7)), closes [#183](https://github.com/bydradev/gh-repo-bootstrapper/issues/183)

## [0.20.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.20.0...v0.20.1) (2026-10-24)


### Bug Fixes

* point messages that cite the readme at the new docs pages ([339110a](https://github.com/bydradev/gh-repo-bootstrapper/commit/339110a7ef5541469fbd9dafdb12dd4d8c776e9b))

## [0.20.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.19.2...v0.20.0) (2026-10-23)


### Features

* **configure-only:** ask before changing pr creation and dependabot alerts ([2f6c0c6](https://github.com/bydradev/gh-repo-bootstrapper/commit/2f6c0c6381873049ce49f5d9f1973db06df0584a))
* limit pull requests to collaborators and require conversation resolution on new repositories ([#177](https://github.com/bydradev/gh-repo-bootstrapper/issues/177)) ([2f6c0c6](https://github.com/bydradev/gh-repo-bootstrapper/commit/2f6c0c6381873049ce49f5d9f1973db06df0584a))
* list the github settings that have no api after creation ([2f6c0c6](https://github.com/bydradev/gh-repo-bootstrapper/commit/2f6c0c6381873049ce49f5d9f1973db06df0584a))
* turn on dependabot alerts on new repositories ([2f6c0c6](https://github.com/bydradev/gh-repo-bootstrapper/commit/2f6c0c6381873049ce49f5d9f1973db06df0584a))

## [0.19.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.19.1...v0.19.2) (2026-10-23)


### Bug Fixes

* read the releases for the seed digest table with a timeout and no lazy fetch ([#175](https://github.com/bydradev/gh-repo-bootstrapper/issues/175)) ([f7a810e](https://github.com/bydradev/gh-repo-bootstrapper/commit/f7a810e6b4623cf41ba6d40cd51269f018ef247b))

## [0.19.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.19.0...v0.19.1) (2026-10-23)


### Bug Fixes

* check the target folder before the prompts and default the destination ([#159](https://github.com/bydradev/gh-repo-bootstrapper/issues/159)) ([e1309fc](https://github.com/bydradev/gh-repo-bootstrapper/commit/e1309fc15672dd8e3c009a3c10aa79e1b53e696f))
* keep git show from fetching missing objects in a partial clone ([#174](https://github.com/bydradev/gh-repo-bootstrapper/issues/174)) ([e1f2957](https://github.com/bydradev/gh-repo-bootstrapper/commit/e1f29571ec61c381de4d9ea74486783ff67b9e98))
* name the real cause when git or the file system refuses a read ([#158](https://github.com/bydradev/gh-repo-bootstrapper/issues/158)) ([0931cf8](https://github.com/bydradev/gh-repo-bootstrapper/commit/0931cf88db0f29e2e313d1f939d3b77327514aa1))
* pin create-github-app-token v3.3.0 in the release templates ([#171](https://github.com/bydradev/gh-repo-bootstrapper/issues/171)) ([ac6e22c](https://github.com/bydradev/gh-repo-bootstrapper/commit/ac6e22cd39e2fa29d28fbd482557b2e9fc312ca0))
* read the body with github's squash trailers in the user-visible check ([#168](https://github.com/bydradev/gh-repo-bootstrapper/issues/168)) ([5f8f4e1](https://github.com/bydradev/gh-repo-bootstrapper/commit/5f8f4e1b17aed8ff009f52fe0b2e03a0ae096b5d))
* refuse an agents file with an early duplicate project specifics heading ([#164](https://github.com/bydradev/gh-repo-bootstrapper/issues/164)) ([590317c](https://github.com/bydradev/gh-repo-bootstrapper/commit/590317ce3b4bbc484dc819e5d78f223a6af0c422))
* reject an empty dash item in a flow sequence ([#167](https://github.com/bydradev/gh-repo-bootstrapper/issues/167)) ([4c058b2](https://github.com/bydradev/gh-repo-bootstrapper/commit/4c058b26e86567e5c426d5faf827bff97eedcd39))
* say that a footer-only release needs the override block ([#172](https://github.com/bydradev/gh-repo-bootstrapper/issues/172)) ([67667cc](https://github.com/bydradev/gh-repo-bootstrapper/commit/67667cca554e5be47540b219a13128835777ecbb))
* skip the workflow diff when no release tag holds a bootstrapper template ([#163](https://github.com/bydradev/gh-repo-bootstrapper/issues/163)) ([05a3fb8](https://github.com/bydradev/gh-repo-bootstrapper/commit/05a3fb8374c3bd35b5ac70a264ccdaec4d04cfab))
* stop waiting on a hung git show when building diff bases ([#160](https://github.com/bydradev/gh-repo-bootstrapper/issues/160)) ([fc58636](https://github.com/bydradev/gh-repo-bootstrapper/commit/fc58636e6b815dca9a6741249a16cb11eca757ac))

## [0.19.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.18.0...v0.19.0) (2026-10-23)


### Features

* show whether test.yml carries the postgres block in the check report ([#165](https://github.com/bydradev/gh-repo-bootstrapper/issues/165)) ([8310ff9](https://github.com/bydradev/gh-repo-bootstrapper/commit/8310ff95cf711fd46c9633eb3d6ad10e0380bc73))


### Bug Fixes

* add the other-type state and align the check report columns ([#155](https://github.com/bydradev/gh-repo-bootstrapper/issues/155)) ([8ecbfb0](https://github.com/bydradev/gh-repo-bootstrapper/commit/8ecbfb060b81cafc7e8a7478d766d492a7d58bfd))
* refresh dated tool and harness citations ([#161](https://github.com/bydradev/gh-repo-bootstrapper/issues/161)) ([994bda2](https://github.com/bydradev/gh-repo-bootstrapper/commit/994bda2fd8915ba3f79137dddd8280bdc1d32ca9))

## [0.18.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.17.2...v0.18.0) (2026-10-22)


### Features

* point nextjs agents at the playwright cli for browser checks ([#153](https://github.com/bydradev/gh-repo-bootstrapper/issues/153)) ([9912928](https://github.com/bydradev/gh-repo-bootstrapper/commit/99129288671b31f0565154df7924b565aa00cdbe))

## [0.17.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.17.1...v0.17.2) (2026-10-22)


### Bug Fixes

* check the pr body as github wraps it for the squash commit ([#151](https://github.com/bydradev/gh-repo-bootstrapper/issues/151)) ([198b36f](https://github.com/bydradev/gh-repo-bootstrapper/commit/198b36fce798287fbc0889dbdd46ee6a83843b16))

## [0.17.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.17.0...v0.17.1) (2026-10-22)


### Bug Fixes

* cite the open opencode issue and add the shell permission key ([#149](https://github.com/bydradev/gh-repo-bootstrapper/issues/149)) ([f8f984e](https://github.com/bydradev/gh-repo-bootstrapper/commit/f8f984e286baa00670c7ff1ffa55ab7005046b2c))
* make the opencode reviewer ask before reading outside the project ([f8f984e](https://github.com/bydradev/gh-repo-bootstrapper/commit/f8f984e286baa00670c7ff1ffa55ab7005046b2c))

## [0.17.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.16.1...v0.17.0) (2026-10-22)


### Features

* set bump-minor-pre-major in generated release please configs ([#144](https://github.com/bydradev/gh-repo-bootstrapper/issues/144)) ([e89dab3](https://github.com/bydradev/gh-repo-bootstrapper/commit/e89dab32d1bbcba0f347d9e5aef9dc3f48dcd7d9))


### Bug Fixes

* keep template-owned workflows out of prettier in next.js repositories ([#142](https://github.com/bydradev/gh-repo-bootstrapper/issues/142)) ([b1c4ddc](https://github.com/bydradev/gh-repo-bootstrapper/commit/b1c4ddcdcf68ae8b9ecef573e012f15294dd2502))
* make the lint baseline's max-warnings gate a scaffold requirement ([#143](https://github.com/bydradev/gh-repo-bootstrapper/issues/143)) ([4a360ac](https://github.com/bydradev/gh-repo-bootstrapper/commit/4a360ac041821e12fda59296472764693cb7f96c))
* require a dependency manifest before setup-python in the python test lane ([#147](https://github.com/bydradev/gh-repo-bootstrapper/issues/147)) ([d4e4947](https://github.com/bydradev/gh-repo-bootstrapper/commit/d4e494724a4d391baf3aaf1ad8861e6fccf99027))
* run the release guard with the workflow token ([#145](https://github.com/bydradev/gh-repo-bootstrapper/issues/145)) ([9d37b52](https://github.com/bydradev/gh-repo-bootstrapper/commit/9d37b5273245fe0ea86f7c1462639b7ed4c07b57))
* track the next.js 16.4 heading in the agent block ([#146](https://github.com/bydradev/gh-repo-bootstrapper/issues/146)) ([25b8f7d](https://github.com/bydradev/gh-repo-bootstrapper/commit/25b8f7d3646bd53e44512a1d0c3b1ce39c2855be))

## [0.16.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.16.0...v0.16.1) (2026-10-21)


### Bug Fixes

* accept quoted items in flow sequences and name the line the yaml reader refuses ([#140](https://github.com/bydradev/gh-repo-bootstrapper/issues/140)) ([015d4ef](https://github.com/bydradev/gh-repo-bootstrapper/commit/015d4ef77e713e11326fc5e9ac6de1be8d388261))
* diff a local-modified workflow against the nearest release after v0.8.1 too ([#136](https://github.com/bydradev/gh-repo-bootstrapper/issues/136)) ([75b99ee](https://github.com/bydradev/gh-repo-bootstrapper/commit/75b99ee7fd7c8ae4193f6e6679661a97fdf76ae3))
* name the cause in four adopt and check refusals ([#138](https://github.com/bydradev/gh-repo-bootstrapper/issues/138)) ([ebcc92d](https://github.com/bydradev/gh-repo-bootstrapper/commit/ebcc92d907c959b5abec5a447e37c2ee74dfbdf4))
* refuse the agents.md rebuild when a generated heading is duplicated ([#135](https://github.com/bydradev/gh-repo-bootstrapper/issues/135)) ([66fe1e8](https://github.com/bydradev/gh-repo-bootstrapper/commit/66fe1e82f270320e4d0d5ead15de291a93b9da67))
* refuse to delete an orphaned template file git does not track ([#137](https://github.com/bydradev/gh-repo-bootstrapper/issues/137)) ([268f5b5](https://github.com/bydradev/gh-repo-bootstrapper/commit/268f5b54e25e097bf0738b83e3e57c872808e25c))
* report an unsearchable directory as unreadable instead of crashing ([#139](https://github.com/bydradev/gh-repo-bootstrapper/issues/139)) ([030ec3b](https://github.com/bydradev/gh-repo-bootstrapper/commit/030ec3bbd44842829db76b04703369bc9b4f67f8))

## [0.16.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.15.3...v0.16.0) (2026-10-21)


### Features

* bring unedited nextjs baseline scripts up to date with --adopt ([#131](https://github.com/bydradev/gh-repo-bootstrapper/issues/131)) ([a41a172](https://github.com/bydradev/gh-repo-bootstrapper/commit/a41a172fa0f58cbef1ad957948470a6bbda353b8))
* record shared vendored-skill corrections in every repository that vendors the skill ([#133](https://github.com/bydradev/gh-repo-bootstrapper/issues/133)) ([125275a](https://github.com/bydradev/gh-repo-bootstrapper/commit/125275a175d6cb7f61b6f9649aec5db42d93a9a7))


### Bug Fixes

* tell the baseline review to reassess a row before dismissing its open alert ([#134](https://github.com/bydradev/gh-repo-bootstrapper/issues/134)) ([ebc637b](https://github.com/bydradev/gh-repo-bootstrapper/commit/ebc637b965b6e371858e18826ead81ef8dda2dd0))

## [0.15.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.15.2...v0.15.3) (2026-10-20)


### Bug Fixes

* stop failing the baseline review for advisory rows with no alert to dismiss ([#129](https://github.com/bydradev/gh-repo-bootstrapper/issues/129)) ([eea669a](https://github.com/bydradev/gh-repo-bootstrapper/commit/eea669a9607322d474906c2c94e1ffcb1f12b633))

## [0.15.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.15.1...v0.15.2) (2026-10-20)


### Bug Fixes

* keep skill files that ship inside a dependency out of the vendored-skill rules ([#127](https://github.com/bydradev/gh-repo-bootstrapper/issues/127)) ([1952e0d](https://github.com/bydradev/gh-repo-bootstrapper/commit/1952e0d64a94185621faa5842f5aee27b7eaf0a6))
* send agents to verify-external-claims before they add or update a third-party skill ([1952e0d](https://github.com/bydradev/gh-repo-bootstrapper/commit/1952e0d64a94185621faa5842f5aee27b7eaf0a6))

## [0.15.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.15.0...v0.15.1) (2026-10-20)


### Bug Fixes

* cite the source for the skills 1.7.4 ref-pinning example ([bb6cf9c](https://github.com/bydradev/gh-repo-bootstrapper/commit/bb6cf9c418a6902b8b7f78c1504aec45f88f790d))
* keep a vendored-skill correction until a refresh brings in the upstream fix ([bb6cf9c](https://github.com/bydradev/gh-repo-bootstrapper/commit/bb6cf9c418a6902b8b7f78c1504aec45f88f790d))
* limit the vendored-skill rules to skills installed in the repository ([#125](https://github.com/bydradev/gh-repo-bootstrapper/issues/125)) ([bb6cf9c](https://github.com/bydradev/gh-repo-bootstrapper/commit/bb6cf9c418a6902b8b7f78c1504aec45f88f790d))

## [0.15.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.14.1...v0.15.0) (2026-10-20)


### Features

* tell agents to keep vendored third-party skills under review ([#123](https://github.com/bydradev/gh-repo-bootstrapper/issues/123)) ([8318cb4](https://github.com/bydradev/gh-repo-bootstrapper/commit/8318cb4538f3436e053e763626d45fd886fc52bb))

## [0.14.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.14.0...v0.14.1) (2026-10-19)


### Bug Fixes

* report a details tag that Release Please cannot read back ([#121](https://github.com/bydradev/gh-repo-bootstrapper/issues/121)) ([4ca4b92](https://github.com/bydradev/gh-repo-bootstrapper/commit/4ca4b928e43abcd49eabdd79a7c3d6dd9308d5c2))
* report an entry scope that Release Please cannot parse ([4ca4b92](https://github.com/bydradev/gh-repo-bootstrapper/commit/4ca4b928e43abcd49eabdd79a7c3d6dd9308d5c2))

## [0.14.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.13.2...v0.14.0) (2026-10-19)


### Features

* generate a pull request template that asks for the user-visible line ([#120](https://github.com/bydradev/gh-repo-bootstrapper/issues/120)) ([b9cce50](https://github.com/bydradev/gh-repo-bootstrapper/commit/b9cce5066486faf2cab2d9e9e07454f8736fe480))
* require a user-visible yes/no line in pull request bodies ([#118](https://github.com/bydradev/gh-repo-bootstrapper/issues/118)) ([02d8777](https://github.com/bydradev/gh-repo-bootstrapper/commit/02d87773d52e8dab6efce6cc525a729238585d2d))

## [0.13.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.13.1...v0.13.2) (2026-10-18)


### Bug Fixes

* have reviewers re-check another reviewer's open blocking findings ([#115](https://github.com/bydradev/gh-repo-bootstrapper/issues/115)) ([8dfbb1a](https://github.com/bydradev/gh-repo-bootstrapper/commit/8dfbb1a51b8aad656e0d74e9cdd441045cd80779))

## [0.13.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.13.0...v0.13.1) (2026-10-18)


### Bug Fixes

* have the cross-family recipe follow the base branch's review-guidelines ([#113](https://github.com/bydradev/gh-repo-bootstrapper/issues/113)) ([c20b98c](https://github.com/bydradev/gh-repo-bootstrapper/commit/c20b98c252114f09b83100d13573d20352110b3b))
* make clear that the author's evidence is what withdraws a disputed finding ([c20b98c](https://github.com/bydradev/gh-repo-bootstrapper/commit/c20b98c252114f09b83100d13573d20352110b3b))
* name xcodegen generate only for repositories that use XcodeGen ([c20b98c](https://github.com/bydradev/gh-repo-bootstrapper/commit/c20b98c252114f09b83100d13573d20352110b3b))

## [0.13.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.12.1...v0.13.0) (2026-10-18)


### Features

* add a review-guidelines skill for the reviewer agents ([#111](https://github.com/bydradev/gh-repo-bootstrapper/issues/111)) ([d4b8ff8](https://github.com/bydradev/gh-repo-bootstrapper/commit/d4b8ff87fee205b5be8154a6ed4824c5b631fd0f))
* give every skill a row in the AGENTS.md skills table ([d4b8ff8](https://github.com/bydradev/gh-repo-bootstrapper/commit/d4b8ff87fee205b5be8154a6ed4824c5b631fd0f))

## [0.12.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.12.0...v0.12.1) (2026-10-18)


### Bug Fixes

* keep the word secrets out of release please workflow comments ([dfbe3c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/dfbe3c1f1bd38302a29ff8d621394e46ce5a9f73))
* remove em dashes from the generated files ([#109](https://github.com/bydradev/gh-repo-bootstrapper/issues/109)) ([d5d9d4e](https://github.com/bydradev/gh-repo-bootstrapper/commit/d5d9d4eb71312c1c9e1bb9fa5c17a18b7f438a50))
* report a release skipped for missing credentials in the baseline review ([#106](https://github.com/bydradev/gh-repo-bootstrapper/issues/106)) ([dfbe3c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/dfbe3c1f1bd38302a29ff8d621394e46ce5a9f73))

## [0.12.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.11.1...v0.12.0) (2026-10-17)


### Features

* add a public-site-indexing skill for Next.js repositories ([54994c4](https://github.com/bydradev/gh-repo-bootstrapper/commit/54994c43febe9fff93ae92e5116ada6f556a7d28))
* add an autonomy and escalation section to the generated agents.md ([#97](https://github.com/bydradev/gh-repo-bootstrapper/issues/97)) ([abae5e2](https://github.com/bydradev/gh-repo-bootstrapper/commit/abae5e225c94496428d6d0b188bcd79ac3731a05))
* generate docs/current-work.md for dated repository status ([abae5e2](https://github.com/bydradev/gh-repo-bootstrapper/commit/abae5e225c94496428d6d0b188bcd79ac3731a05))
* generate the screenshot-review skill only with --screenshots ([#100](https://github.com/bydradev/gh-repo-bootstrapper/issues/100)) ([f7a6d76](https://github.com/bydradev/gh-repo-bootstrapper/commit/f7a6d76faf2e2671666b079fdda3c797c3d93bd3))


### Bug Fixes

* count a screenshot file with a damaged stamp as the template's copy ([#103](https://github.com/bydradev/gh-repo-bootstrapper/issues/103)) ([bef1a90](https://github.com/bydradev/gh-repo-bootstrapper/commit/bef1a90485b12e70ec7a0ffc86a269f5b247ceb9))
* remove the OpenCode reviewer's built-in edit, subagent and shell tools ([54994c4](https://github.com/bydradev/gh-repo-bootstrapper/commit/54994c43febe9fff93ae92e5116ada6f556a7d28))
* remove unedited older-template guidance from project specifics on adopt ([abae5e2](https://github.com/bydradev/gh-repo-bootstrapper/commit/abae5e225c94496428d6d0b188bcd79ac3731a05))
* rewrite the branch-protection runbook as a short procedure ([#99](https://github.com/bydradev/gh-repo-bootstrapper/issues/99)) ([ced2b21](https://github.com/bydradev/gh-repo-bootstrapper/commit/ced2b21dc1bc4b7bf0003d52f646f4970d7d489f))
* skip the release with a warning when release please credentials are missing ([#98](https://github.com/bydradev/gh-repo-bootstrapper/issues/98)) ([d2b7d82](https://github.com/bydradev/gh-repo-bootstrapper/commit/d2b7d82dfa90a193b110cf3d94f4b33806066694))
* stop template skills stating facts about repository-owned files ([#101](https://github.com/bydradev/gh-repo-bootstrapper/issues/101)) ([54994c4](https://github.com/bydradev/gh-repo-bootstrapper/commit/54994c43febe9fff93ae92e5116ada6f556a7d28))

## [0.11.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.11.0...v0.11.1) (2026-10-16)


### Bug Fixes

* keep the generated baseline scripts prettier- and eslint-clean ([#95](https://github.com/bydradev/gh-repo-bootstrapper/issues/95)) ([418ddef](https://github.com/bydradev/gh-repo-bootstrapper/commit/418ddef29d74b2240c926c1534acc18d22d180f9))

## [0.11.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.10.0...v0.11.0) (2026-10-15)


### ⚠ BREAKING CHANGES

* require python 3.11 or newer

### Features

* accept outside pull requests with a dco sign-off check ([d309606](https://github.com/bydradev/gh-repo-bootstrapper/commit/d309606d8beae66bb8d89086e22876c3242791a9))
* license templates under mit-0 so generated files need no attribution ([d309606](https://github.com/bydradev/gh-repo-bootstrapper/commit/d309606d8beae66bb8d89086e22876c3242791a9))
* require python 3.11 or newer ([d309606](https://github.com/bydradev/gh-repo-bootstrapper/commit/d309606d8beae66bb8d89086e22876c3242791a9))
* wait seven days before dependabot proposes a new release in generated repositories ([013be9c](https://github.com/bydradev/gh-repo-bootstrapper/commit/013be9cdb37f661775e6f2142ad4ff2228867de6))


### Bug Fixes

* bring the bug report form in line with current flags and types ([6181a0e](https://github.com/bydradev/gh-repo-bootstrapper/commit/6181a0eab3336631afd1ec95616321ea64f49a70))
* check merge commits for a dco sign-off ([575c5e7](https://github.com/bydradev/gh-repo-bootstrapper/commit/575c5e7bbe81faa6029409296f6c01bbefb65c08))
* clone to an absolute path so a name starting with a dash is not a flag ([d035d24](https://github.com/bydradev/gh-repo-bootstrapper/commit/d035d24949f75810dc3a3915d38dfae3a8d6bd3b))
* count every lint suppression form the baseline check missed ([d3653c7](https://github.com/bydradev/gh-repo-bootstrapper/commit/d3653c7bb5143f6bc788d97acfd0b822d28743fe))
* drop stale deployment and e2e-prod references from templates ([6181a0e](https://github.com/bydradev/gh-repo-bootstrapper/commit/6181a0eab3336631afd1ec95616321ea64f49a70))
* explain a missing git in --check and --adopt instead of crashing ([d035d24](https://github.com/bydradev/gh-repo-bootstrapper/commit/d035d24949f75810dc3a3915d38dfae3a8d6bd3b))
* install a python dev group without building a project that is not a package ([#93](https://github.com/bydradev/gh-repo-bootstrapper/issues/93)) ([7c6c44f](https://github.com/bydradev/gh-repo-bootstrapper/commit/7c6c44fa427ca90c30df7a859e66a31bf9687270))
* install generated python ci dependencies from uv.lock ([#89](https://github.com/bydradev/gh-repo-bootstrapper/issues/89)) ([d3653c7](https://github.com/bydradev/gh-repo-bootstrapper/commit/d3653c7bb5143f6bc788d97acfd0b822d28743fe))
* print stale pin warnings as github annotations ([575c5e7](https://github.com/bydradev/gh-repo-bootstrapper/commit/575c5e7bbe81faa6029409296f6c01bbefb65c08))
* queue release runs so a newer push no longer cancels a release merge's run ([013be9c](https://github.com/bydradev/gh-repo-bootstrapper/commit/013be9cdb37f661775e6f2142ad4ff2228867de6))
* read the full release please app key when prompting ([#87](https://github.com/bydradev/gh-repo-bootstrapper/issues/87)) ([6181a0e](https://github.com/bydradev/gh-repo-bootstrapper/commit/6181a0eab3336631afd1ec95616321ea64f49a70))
* refuse a release please app key whose key data is cut or damaged ([7c6c44f](https://github.com/bydradev/gh-repo-bootstrapper/commit/7c6c44fa427ca90c30df7a859e66a31bf9687270))
* refuse agents.md rebuilds around an html block ([#94](https://github.com/bydradev/gh-repo-bootstrapper/issues/94)) ([575c5e7](https://github.com/bydradev/gh-repo-bootstrapper/commit/575c5e7bbe81faa6029409296f6c01bbefb65c08))
* refuse agents.md rebuilds the section parser cannot read safely ([#90](https://github.com/bydradev/gh-repo-bootstrapper/issues/90)) ([d035d24](https://github.com/bydradev/gh-repo-bootstrapper/commit/d035d24949f75810dc3a3915d38dfae3a8d6bd3b))
* refuse wrongly cased ghsa ids in the advisory baseline ([d3653c7](https://github.com/bydradev/gh-repo-bootstrapper/commit/d3653c7bb5143f6bc788d97acfd0b822d28743fe))
* reject a dependabot cooldown that excludes everything or uses unsupported keys ([575c5e7](https://github.com/bydradev/gh-repo-bootstrapper/commit/575c5e7bbe81faa6029409296f6c01bbefb65c08))
* report which github settings were applied when configuration fails ([d035d24](https://github.com/bydradev/gh-repo-bootstrapper/commit/d035d24949f75810dc3a3915d38dfae3a8d6bd3b))
* update the pinned xcodegen to 2.46.0 ([013be9c](https://github.com/bydradev/gh-repo-bootstrapper/commit/013be9cdb37f661775e6f2142ad4ff2228867de6))

## [0.10.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.9.0...v0.10.0) (2026-10-11)


### Features

* list kept action pins that differ from the template on adopt ([#83](https://github.com/bydradev/gh-repo-bootstrapper/issues/83)) ([f897838](https://github.com/bydradev/gh-repo-bootstrapper/commit/f897838ad04ce7029fe8dec4725be2b6dbf60636))


### Bug Fixes

* reject pr titles whose subject ends with a full stop ([#84](https://github.com/bydradev/gh-repo-bootstrapper/issues/84)) ([a9a8620](https://github.com/bydradev/gh-repo-bootstrapper/commit/a9a86209912ea017b396204833f61b99be52a3ba))

## [0.9.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.8.1...v0.9.0) (2026-10-10)


### Features

* make the pr title, release and baseline review workflows template-owned ([#80](https://github.com/bydradev/gh-repo-bootstrapper/issues/80)) ([96ff736](https://github.com/bydradev/gh-repo-bootstrapper/commit/96ff73662205c5199b0cebf79cef6b425a659972))

## [0.8.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.8.0...v0.8.1) (2026-10-09)


### Bug Fixes

* add job timeouts to generated and own workflows ([8c0721c](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c0721cd4ceae23550b1701d45adb73294083a25))
* allow the rust actions the generated test workflow uses ([#70](https://github.com/bydradev/gh-repo-bootstrapper/issues/70)) ([8c0721c](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c0721cd4ceae23550b1701d45adb73294083a25))
* ask before changing an existing repository's actions policy ([fc5f25e](https://github.com/bydradev/gh-repo-bootstrapper/commit/fc5f25e46b046f6b49bdde510f0b344fd626eff0))
* check every generated skill has a row in the hub's skills table ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* check python formatting in the generated test workflow ([#77](https://github.com/bydradev/gh-repo-bootstrapper/issues/77)) ([0c3434a](https://github.com/bydradev/gh-repo-bootstrapper/commit/0c3434a2fef57b75e0203f17dc2c685ac1ed089c))
* check release-please branch titles unless the release bot opened them ([e2e6582](https://github.com/bydradev/gh-repo-bootstrapper/commit/e2e658258243aba7e832f50e85eb69ba240b915f))
* count only a real project specifics heading as the boundary ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* install every default playwright browser for the full e2e run ([8c0721c](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c0721cd4ceae23550b1701d45adb73294083a25))
* keep an existing repository's branch protection in configure-only ([#73](https://github.com/bydradev/gh-repo-bootstrapper/issues/73)) ([fc5f25e](https://github.com/bydradev/gh-repo-bootstrapper/commit/fc5f25e46b046f6b49bdde510f0b344fd626eff0))
* keep the github token out of generated workflow checkouts ([#79](https://github.com/bydradev/gh-repo-bootstrapper/issues/79)) ([e2e6582](https://github.com/bydradev/gh-repo-bootstrapper/commit/e2e658258243aba7e832f50e85eb69ba240b915f))
* list omo and shorten the hub's commit trailer examples ([0c3434a](https://github.com/bydradev/gh-repo-bootstrapper/commit/0c3434a2fef57b75e0203f17dc2c685ac1ed089c))
* pin the python ci tools in the generated test workflow ([8d83eaf](https://github.com/bydradev/gh-repo-bootstrapper/commit/8d83eaffd67fad56f6a2a78ac4330a2ef167866f))
* pin the rust toolchain action to a commit that stays on master ([e2e6582](https://github.com/bydradev/gh-repo-bootstrapper/commit/e2e658258243aba7e832f50e85eb69ba240b915f))
* read and write templates as utf-8 under any locale ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* refuse adopt rewrites hidden by skip-worktree or assume-unchanged ([#72](https://github.com/bydradev/gh-repo-bootstrapper/issues/72)) ([65c63c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/65c63c1ab30b43f70fcc212323932c0c712f154d))
* refuse adopt under a wrong type instead of deleting that type's skills ([#76](https://github.com/bydradev/gh-repo-bootstrapper/issues/76)) ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* refuse deleting an orphan with uncommitted or staged changes ([65c63c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/65c63c1ab30b43f70fcc212323932c0c712f154d))
* refuse orphan deletion when git cannot read the repository ([65c63c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/65c63c1ab30b43f70fcc212323932c0c712f154d))
* refuse to tag a release merge whose own test run failed ([fc5f25e](https://github.com/bydradev/gh-repo-bootstrapper/commit/fc5f25e46b046f6b49bdde510f0b344fd626eff0))
* report a moved or missing next dev block ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* report and remove dangling claude skill mirrors ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* report symlinked skill folders that reuse a template skill name ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))
* run creation git and gh commands without inherited repository overrides ([65c63c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/65c63c1ab30b43f70fcc212323932c0c712f154d))
* run swift-format through xcrun in the swift hub and skill ([8c0721c](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c0721cd4ceae23550b1701d45adb73294083a25))
* say nothing changed when adopt only kept or refused files ([457179e](https://github.com/bydradev/gh-repo-bootstrapper/commit/457179e4d7968cb8b8f65939f4db8be1bc368356))
* scope release-please app tokens to contents and pull requests ([8c0721c](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c0721cd4ceae23550b1701d45adb73294083a25))
* stop adopt deleting a case-renamed live file as an orphan ([65c63c1](https://github.com/bydradev/gh-repo-bootstrapper/commit/65c63c1ab30b43f70fcc212323932c0c712f154d))
* stop the legacy digest walk at v0.6.0 ([8c0721c](https://github.com/bydradev/gh-repo-bootstrapper/commit/8c0721cd4ceae23550b1701d45adb73294083a25))
* validate the github owner like the repository name ([0d589f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/0d589f5ed291dc180cc1696a2f22892dcfa7fa30))

## [0.8.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.7.0...v0.8.0) (2026-10-08)


### Features

* **templates:** add indexing guidance to the local-validation-nextjs skill ([#68](https://github.com/bydradev/gh-repo-bootstrapper/issues/68)) ([dacf40e](https://github.com/bydradev/gh-repo-bootstrapper/commit/dacf40e70d9d46407cdab555977ea81233db7bcf))

## [0.7.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.6.3...v0.7.0) (2026-10-06)


### Features

* route screenshot-review to repository skills and add the capture-lane review process ([#65](https://github.com/bydradev/gh-repo-bootstrapper/issues/65)) ([5636340](https://github.com/bydradev/gh-repo-bootstrapper/commit/563634031e7fd76e9b4fb44f1c3e82d69cb9ec70))

## [0.6.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.6.2...v0.6.3) (2026-10-05)


### Bug Fixes

* check for anchored symlink support before creating a new repo ([2281360](https://github.com/bydradev/gh-repo-bootstrapper/commit/22813602a592675e075dee14e7995bf7a286501a))
* place the template-owned stamp after BOM or CRLF frontmatter ([#61](https://github.com/bydradev/gh-repo-bootstrapper/issues/61)) ([2281360](https://github.com/bydradev/gh-repo-bootstrapper/commit/22813602a592675e075dee14e7995bf7a286501a))

## [0.6.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.6.1...v0.6.2) (2026-10-05)


### Bug Fixes

* tolerate missing git tags when diffing legacy template bodies ([#58](https://github.com/bydradev/gh-repo-bootstrapper/issues/58)) ([20cc2e8](https://github.com/bydradev/gh-repo-bootstrapper/commit/20cc2e8743a3655c44c59bae9e2bc113fd9c033c))

## [0.6.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.6.0...v0.6.1) (2026-10-05)


### Bug Fixes

* keep screenshot privacy and review gates in the AGENTS.md hub ([#56](https://github.com/bydradev/gh-repo-bootstrapper/issues/56)) ([50c9836](https://github.com/bydradev/gh-repo-bootstrapper/commit/50c98362e83d0c2c48b0ba0f855ef28598c003fc))

## [0.6.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.5.5...v0.6.0) (2026-10-03)


### Features

* generate read-only fresh-eyes reviewer agents ([59c02db](https://github.com/bydradev/gh-repo-bootstrapper/commit/59c02dbc0588bab426287bac5f2d4d525a08734a))
* split generated AGENTS.md into a hub and template-owned skills ([#54](https://github.com/bydradev/gh-repo-bootstrapper/issues/54)) ([59c02db](https://github.com/bydradev/gh-repo-bootstrapper/commit/59c02dbc0588bab426287bac5f2d4d525a08734a))
* track template-owned files with stamps in check and adopt ([59c02db](https://github.com/bydradev/gh-repo-bootstrapper/commit/59c02dbc0588bab426287bac5f2d4d525a08734a))
* validate the AGENTS.md budget, skill references and stamps ([59c02db](https://github.com/bydradev/gh-repo-bootstrapper/commit/59c02dbc0588bab426287bac5f2d4d525a08734a))


### Bug Fixes

* make generated markdown pass markdownlint ([#53](https://github.com/bydradev/gh-repo-bootstrapper/issues/53)) ([dc60eb3](https://github.com/bydradev/gh-repo-bootstrapper/commit/dc60eb39143cf99bb94d89018d8aca481b8e70f6))

## [0.5.5](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.5.4...v0.5.5) (2026-10-01)


### Bug Fixes

* read braced and comma-less eslint configuration comments ([#51](https://github.com/bydradev/gh-repo-bootstrapper/issues/51)) ([c76a9f2](https://github.com/bydradev/gh-repo-bootstrapper/commit/c76a9f28157025fa5398fcededc9d9adda750f2b))

## [0.5.4](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.5.3...v0.5.4) (2026-10-01)


### Bug Fixes

* declare shouldGroupImports in the swift-format template ([#49](https://github.com/bydradev/gh-repo-bootstrapper/issues/49)) ([2e511dd](https://github.com/bydradev/gh-repo-bootstrapper/commit/2e511dd29db021ffdcef53fb738e04435acd1c9e))
* say why the react dependabot group precedes dev-dependencies ([2e511dd](https://github.com/bydradev/gh-repo-bootstrapper/commit/2e511dd29db021ffdcef53fb738e04435acd1c9e))

## [0.5.3](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.5.2...v0.5.3) (2026-09-30)


### Bug Fixes

* stop strings from hiding eslint configuration comments ([#47](https://github.com/bydradev/gh-repo-bootstrapper/issues/47)) ([fa6e435](https://github.com/bydradev/gh-repo-bootstrapper/commit/fa6e435776d39e32c90e5142024b8ecedb0034b7))

## [0.5.2](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.5.1...v0.5.2) (2026-09-30)


### Bug Fixes

* count inline eslint rule configuration as a suppression ([#45](https://github.com/bydradev/gh-repo-bootstrapper/issues/45)) ([7cb4812](https://github.com/bydradev/gh-repo-bootstrapper/commit/7cb48124553b368967e44ee0966372ae8d1f4c5f))
* fail the production audit closed on an error response ([#44](https://github.com/bydradev/gh-repo-bootstrapper/issues/44)) ([fbe48c4](https://github.com/bydradev/gh-repo-bootstrapper/commit/fbe48c419c2bb8a27192f0345f7372b607d4f536))
* flag malformed review dates in the baseline review ([d1f7501](https://github.com/bydradev/gh-repo-bootstrapper/commit/d1f75016d2962d92aaab8eef9cc46ffaa41fffe5))
* name linked worktrees after their main checkout in --check and --adopt ([#42](https://github.com/bydradev/gh-repo-bootstrapper/issues/42)) ([5586544](https://github.com/bydradev/gh-repo-bootstrapper/commit/5586544a5a4c85be2bf4d90d1f6fd39ad82e9f92))
* treat an npm audit error as unknown in the baseline review ([#46](https://github.com/bydradev/gh-repo-bootstrapper/issues/46)) ([d1f7501](https://github.com/bydradev/gh-repo-bootstrapper/commit/d1f75016d2962d92aaab8eef9cc46ffaa41fffe5))

## [0.5.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.5.0...v0.5.1) (2026-09-30)


### Bug Fixes

* **scripts:** skip generated report directories in the baseline check ([#39](https://github.com/bydradev/gh-repo-bootstrapper/issues/39)) ([5f54b24](https://github.com/bydradev/gh-repo-bootstrapper/commit/5f54b24241b0a66acb3d85dc7ec704a25a1e464b))
* **templates:** describe the audit floor as any severity in the advisory baseline ([55e1530](https://github.com/bydradev/gh-repo-bootstrapper/commit/55e15303fe4eff0175eaeb968c537fb18b49f863))
* **templates:** document the Playwright reporter the e2e upload needs ([#37](https://github.com/bydradev/gh-repo-bootstrapper/issues/37)) ([55e1530](https://github.com/bydradev/gh-repo-bootstrapper/commit/55e15303fe4eff0175eaeb968c537fb18b49f863))

## [0.5.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.4.0...v0.5.0) (2026-09-29)


### Features

* add --check and --adopt for existing local repositories ([63ab9f5](https://github.com/bydradev/gh-repo-bootstrapper/commit/63ab9f59bcd14d79ab449805c2e181c10965262c))
* **templates:** add a rust repository type ([7202f75](https://github.com/bydradev/gh-repo-bootstrapper/commit/7202f754bf1a4e8c3514b973f1722ec3b778e036))

## [0.4.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.3.1...v0.4.0) (2026-09-21)


### Features

* **templates:** resolve the screenshot-review reference per repo type ([#23](https://github.com/bydradev/gh-repo-bootstrapper/issues/23)) ([124f3bf](https://github.com/bydradev/gh-repo-bootstrapper/commit/124f3bf50f429bc197ef74cebb8d3a2f1e3645a3))


### Bug Fixes

* **scripts:** classify a review due today as overdue, not upcoming ([#25](https://github.com/bydradev/gh-repo-bootstrapper/issues/25)) ([4283931](https://github.com/bydradev/gh-repo-bootstrapper/commit/4283931a5be7b1af7edd594a881633b020215fc9))

## [0.3.1](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.3.0...v0.3.1) (2026-08-24)


### Bug Fixes

* **gitignore:** correct xcscheme re-inclusion pattern ([0959389](https://github.com/bydradev/gh-repo-bootstrapper/commit/0959389625908f32c98c5cef161fbd96679031fa))
* **nextjs:** document macOS dev limits ([#16](https://github.com/bydradev/gh-repo-bootstrapper/issues/16)) ([d3a8c03](https://github.com/bydradev/gh-repo-bootstrapper/commit/d3a8c032305e0b6621eda0e8d0d4400db1ba0562))

## [0.3.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.2.0...v0.3.0) (2026-08-14)


### Features

* generate screenshot review guidance ([f33cdb6](https://github.com/bydradev/gh-repo-bootstrapper/commit/f33cdb6de0ebbaba18f96de52a7a72fe14d90c9b))

## [0.2.0](https://github.com/bydradev/gh-repo-bootstrapper/compare/v0.1.0...v0.2.0) (2026-08-14)


### Features

* **nextjs:** retire provider provisioning ([#3](https://github.com/bydradev/gh-repo-bootstrapper/issues/3)) ([7752548](https://github.com/bydradev/gh-repo-bootstrapper/commit/775254839d0a0d06e94782422c27777d6a72dd05))

## 0.1.0 (2026-08-09)


### Features

* initial public release ([529f31f](https://github.com/bydradev/gh-repo-bootstrapper/commit/529f31f9f5463a4224058a60f7adde17ecf79cc4))
