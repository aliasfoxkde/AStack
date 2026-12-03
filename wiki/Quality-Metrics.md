# Quality Metrics

Metrics compare a project to its own baseline; no single number proves quality.

| Metric | Report | Guardrail |
|---|---|---|
| Test pass rate | Passed / executed, plus skipped and blocked | Keep suite identity and commit; explain skips |
| Coverage | Line and branch coverage for changed/high-risk code | Keep denominator; do not use coverage as correctness |
| Mutation | Killed, survived, timeout, excluded, equivalent | Review survivors; justify exclusions; state tool and scope |
| Lint/type/build | Warnings, errors, packages and tool versions | Zero unexplained warnings in changed code |
| Defect escape | Reopened/regression defects over a stated period | Define source, period and severity |
| Accessibility | Applicable criteria tested, failures, manual checks | Never convert tool score into conformance claim |
| Evidence completeness | Required checks with observed artifact / total | Missing and blocked evidence stays visible |
| Cycle time | Time to verified change, with rework | Compare like-for-like risk and task sizes |

## Baselines and thresholds

Capture a stable baseline before ratcheting. Set thresholds for risk-bearing packages and changed boundaries; state the owner and remediation condition for existing debt. Report raw counts and denominators alongside percentages. Avoid thresholds that reward shrinking tested scope or excluding known weak areas.

See the full [quality metrics reference](https://github.com/aliasfoxkde/GauntletQA/blob/main/skills/gauntletqa/references/quality-metrics.md).
