# Integration status

All adapters are opt-in. The repository currently contains contracts and examples, not verified live integrations. Status changes only after a positive run and a relevant failure-path run are recorded.

| System | Intended role | Status | Required evidence to claim support |
|---|---|---|---|
| GitForge | Run portable QA stages in pipeline/runner | unknown | Actual pipeline run, artifacts, failure propagation, and runner resource bounds |
| Aegis | Security/policy scan stage | unknown | Scanner version/policy, observed JSON/SARIF result, exit-code handling |
| Amortyx | Optional model/service route for generation or analysis | unknown | Real configured request, privacy boundary, outage/abstain fallback, reproducible check outcome |
| OpenCodifier | Optional local typed task/adapter selection | unknown | Deterministic choice, abstain behavior, and proof it cannot waive checks |
| PStack / TStack / Matt Pocock skills | Optional workflow adapters | unknown | Exact upstream repository and commit, source review, trigger tests |
| Google Modern Web Guidance | Retrieve topic-specific web platform guidance | unknown | Pinned source revision, retrieval test, and no stale duplicated content |
| Awesome Design Skills | Select task-specific UI design skill | unknown | Pinned source revision, provenance review, and successful opt-in load |

See the [adapter contract](../skills/gauntletqa/references/integrations.md), the [capability registry](../integrations/registry.toml), and the [resolver](../scripts/resolve_adapter.py). Current external catalog entries are references only; no upstream skill text is vendored.

## GitForge

The root [`.gitforce.yml`](../.gitforce.yml) runs the repository's formatter,
strict lint and type checks, unit/smoke tests, coverage floor, Gherkin suite,
and syntax/catalog checks. A consuming repository can copy the stages that
match its own language profile. The configuration is a runnable example;
this project has not yet recorded a GitForge pipeline run.

## Aegis

Install Aegis on the selected runner and run
`scripts/aegis_scan.sh <path> [report-path]`. The wrapper emits JSON, defaults
to Aegis' `pipeline` profile, keeps the report even when findings make the
scanner return nonzero, and propagates the scanner exit status. Set
`AEGIS_CONFIG` to select another reviewed profile. The wrapper's contract is
unit-tested with a fake scanner; a real Aegis scan has not yet been recorded.

## Amortyx and OpenCodifier

The Amortyx adapter is a design contract for optional model-assisted analysis
through an operator-configured compatible endpoint; it is not a router plugin.
Keep task context minimized and credentials in the consuming service config.
OpenCodifier can classify among the explicitly enabled adapter IDs and return
an abstention. Both remain optional, and neither may waive deterministic
checks. See the evidence requirements in the status table before claiming a
live integration.
