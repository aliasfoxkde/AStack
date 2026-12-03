# Strict Linting

The target is the strictest useful set of checks supported by the repository's actual toolchain. Detect versions and package boundaries first; reuse existing tools and pin versions consistently between local use and CI.

## Baseline profile

- Deterministic, non-mutating formatter check in CI.
- Lint, type and static analysis on changed packages and full workspace where practical.
- Fail on first-party warnings; any exception is narrow, justified and time-bounded.
- Enable supported security, dependency, dead-code and unsafe-API checks.
- Keep suppressions line/path-scoped with a reason and expiry/removal condition.

## Stack references

- **TypeScript/JavaScript:** existing package manager; formatter; ESLint with type-aware rules; strict TypeScript; compiler/build; browser tests for user-facing behavior; accessibility linting.
- **Rust:** `cargo fmt --check`; workspace Clippy with warnings denied; rustdoc warnings; tests with project concurrency settings; unsafe-code documentation and workspace lints.
- **Python:** pinned Ruff format/lint; strict type checker; pytest with project warnings treated as errors; branch coverage on critical logic.
- **Go:** gofmt/goimports; vet; tests and race checks where supported; pinned golangci-lint; staticcheck and module vulnerability checks where supported.
- **Other/mixed:** consult official tool docs after identifying the exact runtime and version. Document compatibility before creating a profile.

Do not copy commands for a stack into an unrelated repository, overlap existing formatter ownership, or invent a stack when discovery is incomplete. See the full [strict linting reference](https://github.com/aliasfoxkde/GauntletQA/blob/main/skills/gauntletqa/references/strict-linting.md).
