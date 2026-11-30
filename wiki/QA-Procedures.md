# QA Procedures

## Test layers

| Layer | Proves | Typical gate |
|---|---|---|
| Smoke/sanity | Executable starts and a critical route or command responds semantically | Every shipped executable or surface |
| Unit | A local deterministic rule behaves at boundaries | Changed logic |
| Integration | Real modules, services, storage or queues collaborate | Changed boundary plus relevant failure path |
| End to end | A user-visible workflow completes across the product | Critical journeys on PR; broader coverage nightly/release |
| Exploratory/manual | Human usability, assistive technology, visual clarity, or recovery | Required where automation cannot prove the criterion |

Health alone is not semantic completion. Assert expected content/state and at least one relevant failure or recovery path. A mock can test local handling; label it as simulated when the claim depends on a live service.

## Risk selection

Increase verification for authorization, secrets, money, destructive operations, persistent data, concurrency, retries, privacy, and external contracts. Choose checks for impact and recovery cost, not model confidence. Use the smallest check set that proves each changed boundary; avoid duplicating identical assertions at every layer.

## Failure and recovery

Where supported, examine retry/idempotency, timeout, cancellation, restart, stale job identifiers, and recovery ownership. Record each failure class, visible symptom, recovery owner, and evidence. Do not invent operational guarantees from a mock.

## Atomic task record

```text
Task: <one observable result>
Scope: <files or boundary>
Depends on: <task IDs or none>
Acceptance: <command/assertion and expected result>
Risk: <impact and failure/recovery case>
Status: todo | active | passed | failed | blocked
Evidence: <run/report/commit or named blocker and owner>
```

## Gherkin contract

Keep scenarios declarative and operator/user visible. Map each scenario to a step binding or test ID and preserve the execution result. A `.feature` file without a runner and binding is a specification, not a passing test.

```gherkin
Feature: Release readiness
  Scenario: A required integration check fails
    Given a release candidate has a required integration check
    When that check reports failure
    Then the candidate is not ready
    And the report identifies the check and commit
```

## QA record

For non-trivial changes, record scope, profile, atomic tasks, checks run, exact outcomes, mutation denominator/survivors, accessibility findings and manual-review boundaries, metrics, and deferred checks with an owner.
