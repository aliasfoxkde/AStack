# Project structure

| Path | Purpose |
|---|---|
| `.github/CONTRIBUTING.md` | GitHub-discoverable contribution guidance and the canonical repository copy |
| `.github/SECURITY.md` | GitHub-discoverable vulnerability reporting policy and the canonical repository copy |
| `docs/README.md` | Documentation index linking maintained guides, references, audits, and research |
| `skills/README.md` | First-party skill catalog, selection guidance, and invocation names |
| `skills/execution-first/SKILL.md` | General strategic execution and deterministic decision-making skill |
| `skills/qa/SKILL.md` | Small routing entrypoint for the reusable QA skill |
| `skills/<focused-skill>/SKILL.md` | Optional repo hygiene, context routing, remote CI, pattern scanning, baseline, docs, and memory workflows |
| `skills/repo-hygiene/` | Repository identity, layout, lifecycle, and quality-gate audit |
| `skills/codebase-review/` | Evidence-based code correctness, architecture, simplification, and duplication review |
| `skills/context-routing/` | Metadata-first optional skill and service selection |
| `skills/remote-ci/` | Configured remote runner execution and evidence checks |
| `skills/pattern-scan/` | Configured source-policy scanner runs and triage |
| `skills/github-repository/` | GitHub community files, collaboration, metadata, and governance |
| `skills/github-releases/` | Versioning, release notes, tags, and deployment provenance |
| `skills/github-actions/` | Workflow design, CI/CD, and Actions security |
| `skills/baseline-audit/`, `skills/doc-structure/`, `skills/memory-curation/` | Focused quality-baseline, documentation, and durable-lesson workflows |
| `skills/<skill>/agents/` | Optional client-specific skill interface metadata |
| `skills/qa/references/` | Branch-specific stack, accessibility, metrics, mutation, and integration guidance |
| `integrations/` | Opt-in capability registry and portable adapter contracts |
| `docs/` | User and contributor workflows, configuration, procedures, and examples |
| `docs/audits/` | Dated audit evidence, kept distinct from current instructions and status |
| `docs/research/` | Source synthesis and research notes with provenance |
| `website/` | Static, accessible project landing page |
| `scripts/` | Deterministic skill-catalog and Markdown-link contract checks |
| `tests/` | Unit tests for catalog, link, adapter, and CLI contracts |
| `.github/workflows/` | Repository-local checks aligned with the active required-status rules |

Each skill is independently installable. The skill entrypoint is the source of truth for its agent workflow; the catalog explains selection, and docs explain operation and integration. Avoid duplicating long procedures across skills or always-loaded instructions. Keep focused reference material beside the skill that owns it.

Keep GitHub-native contribution and security files in `.github/` when that is the repository's chosen canonical location. GitHub also recognizes these files in the root and `docs/`; remove duplicate copies after moving and update links. Keep dated audits under `docs/audits/`, then link them from the documentation index without presenting historical findings as current status.
