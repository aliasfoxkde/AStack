# Integrations

## Design

Adapters are opt-in. The default selection loads no external skill content. A router filters configured adapter IDs by the requested capability; it returns references and provenance for the selected adapter only. Model-assisted classification can suggest an adapter or abstain, but cannot set test, scan, accessibility, or release gates to pass.

Third-party skill content is loadable only after recording an immutable commit SHA, valid review date, source reference, declared tools, and local deviations. Review changes on update. Never load an unpinned branch or tag as trusted instructions.

## Status register

| System | Intended role | Status | Evidence required |
|---|---|---|---|
| GitForge | Run QA stages in a pipeline | Unverified | Pipeline run, artifacts, failure propagation, resource limits |
| Aegis | Security/policy scan | Unverified | Scanner and policy version, report, exit handling |
| Amortyx | Optional model/service route | Unverified | Configured request, privacy boundary, outage/abstain behavior |
| OpenCodifier | Optional task/adapter routing | Unverified | Deterministic selection, abstention, proof it cannot waive gates |
| PStack, TStack, Matt Pocock | Optional workflow skills | Unverified | Exact source commit, provenance review, trigger test |
| Google Modern Web Guidance | Topic-specific web guidance | Unverified | Pinned revision, retrieval test, update policy |
| Awesome Design Skills | Task-specific design profile | Unverified | Pinned revision, provenance review, selected-load test |

“Unverified” means a contract or example exists without both a positive live-path run and a relevant failure-path run. Check the [repository status register](https://github.com/aliasfoxkde/GauntletQA/blob/main/docs/INTEGRATIONS.md) for current evidence.

## Amortyx, OpenCodifier and routers

Amortyx can be configured as a service adapter by the consuming operator; no native plugin is implied. Minimize task context and keep credentials in service configuration. OpenCodifier may classify among explicitly enabled IDs and abstain when confidence/evidence is weak. The adapter resolver and registry live in [`scripts/resolve_adapter.py`](https://github.com/aliasfoxkde/GauntletQA/blob/main/scripts/resolve_adapter.py) and [`integrations/registry.toml`](https://github.com/aliasfoxkde/GauntletQA/blob/main/integrations/registry.toml).

## GitForge and Aegis

The `.gitforce.yml` pipeline is a runnable example; it has not been claimed as a verified GitForge run. `scripts/aegis_scan.sh` preserves a JSON report and propagates scanner failure. Its behavior is unit-tested with a fake scanner; the real scanner path remains unverified until allowed and observed.

## Add an adapter

1. Name one capability and the exact task branch that selects it.
2. Add an opt-in registry entry with source, revision, review date, local deviations, required tools, and reference.
3. Keep default context empty; add tests for selection, exclusion and abstention/failure behavior.
4. Record privacy, permissions, version and failure boundary.
5. Run the real positive and negative paths. Update status only with artifact links and dates.
