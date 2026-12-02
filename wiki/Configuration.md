# Configuration

`gauntletqa.yaml` is an optional project-owned selection contract. It identifies stack profiles, gates, risk thresholds, and enabled adapters. It does not install tools, authorize network access, or guarantee a configured service is reachable.

```yaml
version: 1
profiles:
  - typescript-web
gates:
  smoke: required
  unit: required
  integration: changed-boundaries
  e2e: critical-journeys
  mutation: risk-based
accessibility:
  target: WCAG-2.2-AAA
  manual-review: required-for-claims
integrations: []
```

Select the example profile that matches the stack detected from manifests, lockfiles, build files and CI. A mixed repository can select multiple profiles. Configure exact commands, CI budgets and paths using the package manager and versions already supported by the project.

## Risk levels

- **Critical:** authorization, secrets, money, destructive operations, safety, persistent data, or external contracts.
- **High:** core user workflows, retries, concurrency, significant availability or privacy effects.
- **Standard:** bounded internal behavior with straightforward recovery.

A router/model suggestion can help classify work but cannot waive deterministic checks. Project policy and human review remain authoritative.

## Stack profiles

Read [[Strict Linting|Strict-Linting]] and load only profiles relevant to the repository. Unknown stacks receive a discovery report: identify formatter, compiler/type checker, linter, test runner and security analyzer from project configuration and primary docs before prescribing commands.
