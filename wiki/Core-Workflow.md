# Core Workflow

## Inputs

Read project instructions, status, manifests, CI, and relevant contracts. Establish the requested outcome, stack, available commands, existing changes, and external boundaries before editing.

## Run the workflow

1. **Scope:** identify user-visible behavior and risk. Inspect existing project policy and avoid overwriting unrelated work.
2. **Plan atomic tasks:** each task states an outcome, bounded scope, dependencies, acceptance check, and completion state.
3. **Select profile:** use the strict-lint reference for the detected stack only. Retain project tools and pinned versions.
4. **Specify behavior:** write or update Gherkin when it helps define a shared acceptance contract. Bind every scenario to executable evidence.
5. **Test the change:** choose unit tests for local rules, integration tests at changed boundaries, and smoke/E2E checks for critical user journeys.
6. **Handle regressions:** reproduce a reported bug with a focused test; observe it fail for the reported reason, fix it, then observe it pass and check the nearest failure mode. If reproduction is impossible, record why.
7. **Assess risk:** use mutation testing for decision logic and risky branches. For web apps, evaluate the applicable WCAG 2.2 AAA criteria with automated and human checks.
8. **Run gates:** formatter, strict lint/types, relevant tests, build and configured scans. Capture exact commands and statuses.
9. **Review evidence:** each task ends passed, failed, or blocked with an artifact or named blocker.
10. **Report:** summarize changed behavior, checks and observed results, mutation/accessibility findings, deferred checks, risks, and recovery owner.

## Completion rule

The change is complete when every in-scope task has an observed acceptance result or a named blocker. Do not call planned, mocked, or unavailable service checks successful live integration evidence.

## References

See [[QA Procedures|QA-Procedures]] for test layers, risk matrix, and the task record. See [[Quality Metrics|Quality-Metrics]] for denominators and thresholds.
