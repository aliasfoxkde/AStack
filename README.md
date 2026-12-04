# AStack (Aliasfox Stack)

**A risk-based quality gate for AI-assisted software work.** AStack turns a change into atomic tasks, stack-specific strict linting, layered tests, Gherkin acceptance scenarios, mutation analysis, and reviewable quality evidence. Web projects target WCAG 2.2 AAA with automated and human checks.

AStack is a portable agent skill with optional CI and service adapters. It does not require a particular model, router, scanner, or CI host.

## Start here

- [Skill catalog](skills/README.md)
- [Install the skills](docs/INSTALL.md)
- [QA procedures](docs/QA_PROCEDURES.md)
- [Project configuration](docs/CONFIGURATION.md)
- [Integration model](docs/INTEGRATIONS.md)
- [GitHub operating standard](docs/GITHUB_OPERATING_STANDARD.md)
- [GitHub best-practices research](docs/research/GITHUB_BEST_PRACTICES_2026-12-03.md)
- [GitHub setup and protections](docs/REPOSITORY_SETUP.md)
- [Contributing](.github/CONTRIBUTING.md) · [Security policy](.github/SECURITY.md)
- [Quality metrics](skills/qa/references/quality-metrics.md)
- [WCAG 2.2 AAA workflow](skills/qa/references/web-accessibility.md)

## Included

- **Execution First** — a general-purpose operating skill for strategic reasoning, first-principles decisions, deterministic validation, stable direction, and verified execution.
- **`$qa`** — a reusable project QA skill with progressive disclosure.
- Companion skills cover repository hygiene, context routing, remote CI, pattern scanning, GitHub governance/releases/Actions, documentation structure, baseline audits, and memory curation; see the [skill catalog](skills/README.md).
- Strict profiles for TypeScript/JavaScript web, Rust, Python, and Go; unknown stacks are discovered before commands are prescribed.
- A QA lifecycle covering smoke/sanity, unit, integration, end-to-end, Gherkin, mutation testing, accessibility, and CI evidence.
- Opt-in integrations for GitForge, Aegis, Amortyx, OpenCodifier, and external skill collections.
- A lightweight static website under [website/](website/).

## Status

Greenfield project. Adapter interfaces and workflows are documented; a service/CI adapter is supported only after its positive path and failure behavior have been exercised and recorded. See the [integration status register](docs/INTEGRATIONS.md).

## License

MIT. See [LICENSE](LICENSE).
