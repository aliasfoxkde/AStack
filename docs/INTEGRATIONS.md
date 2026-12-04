# Integration status

All adapters are opt-in. The repository currently contains contracts and examples, not verified live integrations. Status changes only after a positive run and a relevant failure-path run are recorded.

| System | Intended role | Status | Required evidence to claim support |
|---|---|---|---|
| GitForge | Run portable QA stages in pipeline/runner | Last local attempt on 2026-12-02 was unauthenticated; not rechecked | Actual pipeline run, artifacts, failure propagation, and runner resource bounds |
| Aegis | Security/policy scan stage | local scan verified; report exited 3 | Scanner version/profile, observed JSON result, exit-code handling, and resolved high/medium findings |
| Atheon | Optional source pattern scan | unknown; documented as a separate scanner from Aegis | Configured version/profile, positive and relevant negative runs, redacted report, and exit-code handling |
| Amortyx | Optional model/service route for generation or analysis | unknown | Real configured request, privacy boundary, outage/abstain fallback, reproducible check outcome |
| OpenCodifier | Optional local typed task/adapter selection | unknown | Deterministic choice, abstain behavior, and proof it cannot waive checks |
| PStack / TStack / Matt Pocock skills | Optional workflow adapters | unknown | Exact upstream repository and commit, source review, trigger tests |
| Google Modern Web Guidance | Retrieve topic-specific web platform guidance | unknown | Pinned source revision, retrieval test, and no stale duplicated content |
| Awesome Design Skills | Select task-specific UI design skill | unknown | Pinned source revision, provenance review, and successful opt-in load |

See the [adapter contract](../skills/qa/references/integrations.md), the [capability registry](../integrations/registry.toml), and the [resolver](../scripts/resolve_adapter.py). Current external catalog entries are references only; no upstream skill text is vendored.

The shipped [`context-routing`](../skills/context-routing/SKILL.md), [`remote-ci`](../skills/remote-ci/SKILL.md), and [`pattern-scan`](../skills/pattern-scan/SKILL.md) skills describe portable procedures. Their presence does not mark a service adapter as enabled or live-verified.

## GitForge

The root [`.gitforce.yml`](../.gitforce.yml) runs the repository's formatter,
strict lint and type checks, unit/smoke tests, coverage floor, Gherkin suite,
and syntax/catalog checks. A consuming repository can copy the stages that
match its own language profile. The configuration is a runnable example;
this project has not yet recorded a GitForge pipeline run.

The last recorded local GitForge check on 2026-12-02 found API and scheduler
health endpoints returned HTTP 200, while the unauthenticated pipeline API
returned HTTP 401 and `gitforge auth --status` reported no token. No pipeline
was submitted in that check. This is dated evidence, not a current authentication
probe; a config file or local test is not represented as a live GitForge run.

## Aegis

Install Aegis on the selected runner and run
`scripts/aegis_scan.sh <path> [report-path]`. The wrapper emits JSON, defaults
to Aegis' `pipeline` profile, keeps the report even when findings make the
scanner return nonzero, and propagates the scanner exit status. On
2026-12-02, Aegis 0.6.6 scanned the repository with this wrapper. After
reviewing incidental phrase matches, the final scan reported zero high/medium,
1,483 low, and 49 informational findings, with exit status 3. The remaining
heuristic matches were reviewed and are summarized in the dated audit receipt;
they are not blanket-suppressed.
Set
`AEGIS_CONFIG` to select another reviewed profile. The wrapper's contract is
unit-tested with a fake scanner. This verifies the local scanner path only; it
does not establish a managed Aegis service or allowlist integration.

## Amortyx and OpenCodifier

AStack currently has no native Amortyx or OpenCodifier client. The catalog
entries are references, not working service adapters. Amortyx may be used by a
consuming router for provider economics and dispatch; OpenCodifier may be used
for typed semantic decisions. They have separate responsibilities and must not
be treated as interchangeable.

A future opt-in OpenCodifier route should first filter candidates by the
project's explicit allowlist, declared capability, and provenance. It should
send only a minimized task summary and those eligible adapter IDs to the
loopback `/v1/decide` API, then accept only an eligible result at the project's
confidence threshold. Abstain, low confidence, timeout, or unavailable service
must fall back to deterministic selection. AStack must never transmit full
skill bodies, source code, repository paths, credentials, or user prompts by
default. This route is a design proposal; it has not been implemented or live
tested here.

The Amortyx adapter likewise remains a design contract for optional
model-assisted analysis through an operator-configured endpoint, not a native
AStack router plugin. Keep task context minimized and credentials in the consuming
service config. Neither system may waive deterministic checks. See the evidence
requirements in the status table before claiming a live integration.
