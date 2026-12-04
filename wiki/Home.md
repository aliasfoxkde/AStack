# AStack

**AStack (Aliasfox Stack)** provides evidence-backed quality gates for software changes. It helps an agent and its reviewer turn a request into small tasks, select checks for the actual stack and risk, and report what the evidence proves.

## Pick a starting point

| If you want to… | Start here |
|---|---|
| Install and run the skill | [[Getting Started|Getting-Started]] |
| Choose an optional workflow skill | [[Skill Catalog|Skills]] |
| Plan and verify a code change | [[Core Workflow|Core-Workflow]] |
| Configure strict checks | [[Configuration|Configuration]] |
| Connect GitForge, Aegis, Amortyx or skill sources | [[Integrations|Integrations]] |
| Measure a run | [[Quality Metrics|Quality-Metrics]] and [[Benchmarks|Benchmarks]] |
| Evaluate a web app | [[Web Accessibility|Web-Accessibility]] |

## Documentation levels

1. **Start:** install instructions and one practical workflow.
2. **Operate:** QA procedures, evidence records and benchmarks.
3. **Configure:** stack profiles, gates and opt-in integrations.
4. **Reference:** metrics, linting, mutation analysis, accessibility, contribution and repository policy.

## What AStack does

- Breaks work into bounded tasks with observable acceptance checks.
- Uses the repository's stack and tools to select strict lint, types, tests and build checks.
- Uses smoke, unit, integration and end-to-end tests at the boundaries they can prove.
- Adds Gherkin when it clarifies an observable contract; links scenarios to executable tests.
- Applies mutation testing to risk-bearing logic and reports the denominator and survivors.
- Targets WCAG 2.2 AAA for web apps, combining automated checks with human review.
- Loads optional adapters only when selected, and requires provenance before third-party skill content can load.

AStack does not turn a linter, accessibility score, model route, or benchmark number into proof of overall correctness. The operator reviews the evidence and unresolved risks.

## Project status

This is an open-source project in active development. Check the [integration status register](https://github.com/aliasfoxkde/AStack/blob/main/docs/INTEGRATIONS.md) before relying on any service adapter. Unknown means unverified.
