# GauntletQA

**A risk-based quality gate for AI-assisted software work.** GauntletQA turns a change into atomic tasks, stack-specific strict linting, layered tests, Gherkin acceptance scenarios, mutation analysis, and reviewable quality evidence. Web projects target WCAG 2.2 AAA with both automated and human checks.

GauntletQA is a portable agent skill with optional CI and service adapters. It does not require a particular model, router, scanner, or CI host.

## Start here

- [Install the skill](docs/INSTALL.md)
- [QA procedures](docs/QA_PROCEDURES.md)
- [Project configuration](docs/CONFIGURATION.md)
- [Integration model](docs/INTEGRATIONS.md)
- [GitHub setup and protections](docs/REPOSITORY_SETUP.md)
- [Quality metrics](skills/gauntletqa/references/quality-metrics.md)
- [WCAG 2.2 AAA workflow](skills/gauntletqa/references/web-accessibility.md)

## Included

- A reusable `skills/gauntletqa` agent skill with progressive disclosure.
- Strict profiles for TypeScript/JavaScript web, Rust, Python, and Go; unknown stacks are discovered before commands are prescribed.
- A QA lifecycle covering smoke/sanity, unit, integration, end-to-end, Gherkin, mutation testing, accessibility, and CI evidence.
- Opt-in integrations for GitForge, Aegis, Amortyx, OpenCodifier, and external skill collections.
- A lightweight static website under [`website/`](website/).

## Status

Greenfield project. Adapter interfaces and workflows are documented; a service/CI adapter is supported only after its positive path and failure behavior have been exercised and recorded. See the [integration status register](docs/INTEGRATIONS.md).

## License

MIT. See [LICENSE](LICENSE).
