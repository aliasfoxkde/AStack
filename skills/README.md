# Skill catalog

AStack ships independently invocable, condition-loaded skills. Install only the skills relevant to the agent or workflow; each skill folder is self-contained.

| Skill | Purpose | Invoke |
|---|---|---|
| [execution-first](execution-first/SKILL.md) | Strategic, deterministic execution; first-principles decisions; stable direction; verified completion | `$execution-first` |
| [qa](qa/SKILL.md) | Project-specific risk-based QA planning, implementation checks, and evidence | `$qa` |
| [doc-structure](doc-structure/SKILL.md) | Audit documentation, navigation, file placement, and lifecycle | `$doc-structure` |
| [baseline-audit](baseline-audit/SKILL.md) | Establish a measured project baseline and execute phased remediation | `$baseline-audit` |
| [memory-curation](memory-curation/SKILL.md) | Turn verified recurring session lessons into durable project docs | `$memory-curation` |
| [repo-hygiene](repo-hygiene/SKILL.md) | Audit repository identity, layout, policies, lifecycle, and quality gates | `$repo-hygiene` |
| [context-routing](context-routing/SKILL.md) | Select only eligible skills and services for a task, with deterministic fallback | `$context-routing` |
| [remote-ci](remote-ci/SKILL.md) | Run checks on configured remote CI runners and verify their evidence | `$remote-ci` |
| [pattern-scan](pattern-scan/SKILL.md) | Run and triage configured source pattern scanners safely | `$pattern-scan` |

## Selection

- Use **execution-first** as a general operating skill for authorized multi-step work, whether or not the task is software-related.
- Use **qa** when establishing, implementing, or reviewing a project's QA process.
- Use **repo-hygiene** for repository-wide inventories; use **doc-structure** for documentation-only audits.
- Use **context-routing** when deciding which optional skill, model service, or scanner to load.
- Use **remote-ci** for configured remote runner workflows; use **pattern-scan** for scanner runs and finding triage.
- Use a companion skill for its focused repository concern; its shared workflow remains in `SKILL.md` and supporting references load only when applicable.
- Execution First governs work reasoning and delivery; AStack defines quality and verification practices. They can be used together or separately.
- Skills are optional and portable. Client discovery, installation paths, and invocation syntax depend on the agent runtime.
