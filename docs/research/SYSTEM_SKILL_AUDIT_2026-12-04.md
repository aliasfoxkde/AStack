# AStack skill and source audit

**Reviewed:** 2026-12-04
**Purpose:** Normalize the first-party skill set, identify reusable procedures from the connected engineering stack, and avoid copying machine-specific instructions into a public skill repository.

## Scope and evidence

The audit reviewed every first-party AStack skill and its catalog, the repository's integration registry and CI contract, plus these focused source documents:

| Source | Revision observed | Reusable evidence |
|---|---|---|
| Platform-Architecture hygiene handoff (`docs/handoffs/PLATFORM_WIDE_REPOSITORY_HYGIENE_AUDIT.md`) | `756cc5f3b`; checkout had unrelated modifications; source is in the local GitForge workspace and is not publicly linkable | Identity-based inventory, source-of-truth mapping, lifecycle separation, reference checks before moves, active/deferred rollout policy, and evidence-based gates |
| Platform-Architecture repository documentation and structure standards (`docs/reference/repository-{documentation,structure}-standard.md`) | same checkout; source is not publicly linkable | Root-file exceptions, GitHub-native community files, docs indexes, and purpose-based directories |
| [GitForge agent guidance](https://github.com/aliasfoxkde/GitForge/blob/main/AGENTS.md) | `430e27ff`; checkout had one untracked local host note | Bounded remote jobs, runner/resource limits, artifact verification, and separation of coordinator from execution workloads |
| Amortyx integration contract (`docs/compatibility/INTEGRATIONS.md`) and agent guidance | `e6495e5a`; checkout had unrelated modifications; source is not publicly linkable | Eligible-candidate filtering, minimized routing context, explicit opt-in, abstain/fallback behavior, and privacy boundaries |
| [Atheon-Enhanced agent guidance](https://github.com/aliasfoxkde/Atheon-Enhanced/blob/main/AGENTS.md) | `bc42edf`; checkout had unrelated modifications | Scanner versioning, bounded scan/test execution, redacted results, and policy-aware pattern validation |
| Installed skill inventory | 110 Codex skill entrypoints reviewed by name and description; selected local GitForge, Atheon, and Amortyx skill bodies inspected | Existing machine-bound skills remain the tool-specific source; AStack should publish portable contracts and avoid copying personal paths or credentials |
| Session memory index | 1,268 context records; no AStack/GauntletQA match for this skill audit | No additional durable project decision was available to incorporate |

Repository checkouts with unrelated modifications were treated as source snapshots, not clean canonical revisions. This audit does not assert that each snapshot matches its remote branch. The system skill inventory was compared by metadata, not by reading all 110 bodies. The wider repository estate was not exhaustively scanned.

## Normalization decisions

- The repository and product are now **AStack (Aliasfox Stack)**. The primary QA invocation is `$qa`; companion skill names describe their task and do not carry a `gauntletqa-` prefix.
- The original `$execution-first`, `$qa`, `$doc-structure`, `$baseline-audit`, and `$memory-curation` remain focused and portable. The QA skill owns test planning; documentation structure owns docs-only placement/index audits; baseline audit owns broad measured remediation; memory curation owns durable lessons.
- Added `$repo-hygiene` for repository identity/layout/lifecycle/CI review. It routes docs-only work to `$doc-structure` and deep architecture review to the consuming project's architecture skill.
- Added `$context-routing` for selecting an eligible capability from metadata and loading only that entrypoint. It complements context-window principles by governing capability choice and provenance, rather than general prompt-size management.
- Added `$remote-ci` as a provider-neutral runner workflow and `$pattern-scan` as a provider-neutral scanner workflow. GitForge, Aegis, and Atheon remain opt-in tools with separate status and evidence requirements.
- Added `$github-repository`, `$github-releases`, and `$github-actions` from the repository's existing `main` branch additions. They were normalized into the unprefixed skill catalog and retained with their focused governance, release, and workflow references.
- Did not vendor the local `local-gitforge`, `local-atheon`, or `local-amortyx` skill bodies. Their paths, server names, credentials, and machine configuration are not portable project policy.

## Limits and follow-up

The source projects were not modified. External adapter implementations remain unverified unless [the integration register](../INTEGRATIONS.md) records both a positive path and a relevant failure path. Future review should test the new skills against isolated representative repositories and refine them from observed failures rather than expanding them with speculative universal rules.
