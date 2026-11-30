# Configuration

`gauntletqa.yaml` is the project-owned selection contract. It identifies stack profiles, gates, risk thresholds, and enabled adapters; it does not install tools or grant permission.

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

Replace `typescript-web` with profiles that match actual project manifests. A mixed repository can list multiple profiles. Configure exact command names and CI budgets in the consuming project; GauntletQA does not guess a monorepo's package manager or deployment boundary.

Risk levels should describe impact and recovery cost, not model confidence:

- **Critical:** authorization, secrets, money, destructive operations, safety, persistent data, or external contracts.
- **High:** user workflows, retries, concurrency, significant availability or privacy effects.
- **Standard:** bounded internal behavior with straightforward recovery.

Do not use an OpenCodifier decision as proof of risk or as a gate waiver. A human/project policy can override a suggested classification.
