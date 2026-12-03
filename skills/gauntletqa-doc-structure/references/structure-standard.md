# Documentation and Structure Reference

Use these as decision rules, not a mandatory tree. Repository instructions, language tooling, hosting behavior, and existing useful conventions take precedence.

## Root files

Keep the root README as the landing page. Preserve agent instructions, license and any required citation file. Keep manifests, lockfiles, build/lint configuration, CI, and hidden tooling where their ecosystem expects them. Put standalone documentation in `docs/` or the host-specific location only after checking consumers, package metadata, release automation, links, and scripts. GitHub recognizes some community files in `.github/`; use supported locations for CODEOWNERS, issue forms, and PR templates.

## A useful documentation map

`docs/README.md` is a concise route to authoritative material. Add categories only when there is content for them. Common purposes include:

| Purpose | Possible location | Keep distinct from |
|---|---|---|
| System boundaries and data flow | `architecture/` | Unapproved redesign proposals |
| Durable choices and consequences | `decisions/` or established ADR path | Current implementation status |
| How to use, develop, deploy, or integrate | `guides/` | Historical receipts |
| API, CLI, protocol, schema, events | `interfaces/` | Example-only snippets |
| Verified reusable findings | `knowledge/` | Raw research notes |
| Stable lessons and pitfalls | `memories/` | Raw transcripts or task histories |
| Proposed or active future work | `planning/` | The authoritative task queue |
| Executable task specs | Existing tracker or `tasks/` | A second competing backlog |
| Dated run, audit, or implementation evidence | `progress/`, `audits/`, or established equivalents | Live state claims |
| Stable technical reference | `reference/` | Tutorials |
| Superseded but valuable records | `archive/` | Unindexed deletion |

These names are suggestions. Preserve meaningful specialized categories such as `handoffs/`, `testing/`, or `benchmarking/`. Do not merge near-duplicate folders before checking references, scripts, CI, and ownership.

## Authority and freshness

Use a small authority map when readers otherwise have to guess. A repository may use a current-state page for reconciled status, a source-of-truth map for question-to-document routing, a single task ledger for work, and dated receipts for what a command or deployment actually observed. These are useful roles, not required filenames.

Every live claim must be scoped to evidence: exact commit/service, observation time, command or source, result, and limitations where relevant. A dated plan or successful old CI run describes that point in time only. Missing or inaccessible evidence is `unknown`/`blocked`, not success.

Lifecycle labels may include `draft`, `proposed`, `active`, `current`, `completed`, `superseded`, `historical`, or `archived`. Apply only the metadata the repository can maintain. Mutable status documents benefit from an owner, review date, source, and successor; historical receipts retain their original date and scope.

## README and folder navigation

The root README answers what the project is, who it serves, how to start, where details live, how to contribute/test, and its license. Keep it as an overview, not an exhaustive spec or backlog. A docs index links to the main authorities. Add a folder index when the folder has enough material that a reader needs routing; do not add empty or one-file indexes for symmetry.

## Naming, duplication, and archive

Use descriptive, predictable names for new files, following established local conventions. Prefer links to repeated content and choose a single source of truth. Keep plans, task execution, reference, and history in focused documents. Preserve valuable history: archive it with provenance and backlinks rather than deleting by age.
