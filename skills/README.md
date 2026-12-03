# Skill catalog

GauntletQA ships independently invocable, condition-loaded skills. Install only the skills relevant to the agent or workflow; each skill folder is self-contained.

| Skill | Purpose | Invoke |
|---|---|---|
| [execution-first](execution-first/SKILL.md) | Strategic, deterministic execution; first-principles decisions; stable direction; verified completion | `$execution-first` |
| [gauntletqa](gauntletqa/SKILL.md) | Project-specific risk-based QA planning, implementation checks, and evidence | `$gauntletqa` |
| [gauntletqa-doc-structure](gauntletqa-doc-structure/SKILL.md) | Audit documentation, navigation, file placement, and lifecycle | `$gauntletqa-doc-structure` |
| [gauntletqa-baseline-audit](gauntletqa-baseline-audit/SKILL.md) | Establish a measured project baseline and execute phased remediation | `$gauntletqa-baseline-audit` |
| [gauntletqa-memory-curation](gauntletqa-memory-curation/SKILL.md) | Turn verified recurring session lessons into durable project docs | `$gauntletqa-memory-curation` |

## Selection

- Use **execution-first** as a general operating skill for authorized multi-step work, whether or not the task is software-related.
- Use **gauntletqa** when establishing, implementing, or reviewing a project's QA process.
- Use a companion skill for its focused repository concern; its shared workflow remains in `SKILL.md` and supporting references load only when applicable.
- Execution First governs work reasoning and delivery; GauntletQA defines quality and verification practices. They can be used together or separately.
- Skills are optional and portable. Client discovery, installation paths, and invocation syntax depend on the agent runtime.
