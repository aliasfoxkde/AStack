# QA procedures

## Change lifecycle

1. **Scope:** read project instructions, working-tree state, contracts, CI, and manifests. Name the user outcome and affected boundaries.
2. **Atomic tasks:** for each task write outcome, scope, dependencies, acceptance check, and owner/status. Keep a task small enough for one focused review and rollback. Do not split an invariant across tasks without a contract test.
3. **Risk plan:** classify changed behavior by user impact, data/security boundary, novelty, and recovery cost. Select test layers and required evidence proportionally.
4. **Specify:** express externally observable behavior as Gherkin when it improves shared understanding. Link each scenario to its executable binding and expected state.
5. **Implement:** add the narrowest useful test at the owning layer. Keep fast deterministic checks near the change; reserve real service/browser flows for boundaries where mocks cannot provide evidence.
6. **Validate:** run formatter, strict lint/type checks, unit, integration, and relevant smoke/E2E checks. Add mutation and accessibility checks for applicable risk. Preserve first failure and diagnosis.
7. **Review evidence:** verify every task has an observed pass, a specific failure, or a named blocker. Review changed files, generated artifacts, and risk regressions.
8. **Report:** state exact commands/job identifiers, results, coverage and mutation denominators, manual accessibility evidence, deferred boundaries, and recovery owner.

## Test layers

| Layer | Purpose | Examples | Gate |
|---|---|---|---|
| Sanity/smoke | Fast proof that the built application starts and its critical path responds | CLI help and version; health plus a semantic request; web route load and primary action | PR gate for every shipped executable/surface |
| Unit | Local deterministic rules in isolation | parser boundaries, policy selection, formatter, state transition | PR gate for changed logic |
| Integration | Real collaboration across module/service/storage boundaries | API plus DB, queue retry, router plus permitted test provider, filesystem permissions | PR gate for changed boundary and nearby failure case |
| End-to-end | User-visible workflow across the product | sign-in to completed task, create/update flow, navigation and persistence | Critical journeys on PR; broader suite nightly/release |
| Exploratory/manual | Human judgment where automation has limited signal | keyboard usability, AT, visual clarity, complex recovery | Required where criteria or risk cannot be automated |

Health alone is not semantic completion. Assert expected content/state and at least one relevant failure/recovery path. Use a real provider or deployment only when the claim depends on that boundary and a permitted safe operation is available; otherwise label the boundary unverified.

## Failure and recovery matrix

For every changed boundary identify the failure class, visible symptom, recovery owner, and evidence. Where the product supports these behaviors, test restart, retry/idempotency, stale task/job identifiers, timeout, and cancellation. A mock can test local handling; operational claims require evidence from the real permitted boundary.

## Atomic task record template

```text
Task: <one observable result>
Scope: <files or boundary>
Depends on: <task IDs or none>
Acceptance: <command/assertion and expected result>
Risk: <impact and failure/recovery case>
Status: todo | active | passed | blocked
Evidence: <run/report/commit or blocker owner>
```

## Gherkin example

```gherkin
Feature: Release verification
  Scenario: A failed required check blocks release readiness
    Given a release candidate has a required integration check
    When that check reports a failure
    Then the candidate is marked not ready
    And the failure report identifies the check and commit
```

Keep scenarios declarative and user- or operator-visible. Bind them to executable tests; do not treat a `.feature` file without a runner/binding as a passing test. See [configuration](CONFIGURATION.md) for selecting the repository's Gherkin runner.
