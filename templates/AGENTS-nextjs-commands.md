
## Tooling

Before writing code, load `local-validation-nextjs` if the installed Next.js
guides are missing. Run affected checks before pushing.

```sh
npm run lint
npm run format:check
npm run typecheck
npm test                  # unit/integration tests
npm run audit:production  # runtime advisory floor, network required
npm run verify:baselines  # lint suppression parity and advisory row format
npm run build
npm run test:e2e          # Playwright required for UI or interaction changes
```
