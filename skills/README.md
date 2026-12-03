# Skill catalog

GauntletQA ships small, independently invocable skills. Install only the skills relevant to the agent or workflow; each skill folder is self-contained.

| Skill | Purpose | Invoke |
|---|---|---|
| [execution-first](execution-first/SKILL.md) | Strategic, deterministic execution; first-principles decisions; stable direction; verified completion | $execution-first |
| [gauntletqa](gauntletqa/SKILL.md) | Project-specific risk-based QA planning, implementation checks, and evidence | $gauntletqa |

## Selection

- Use **execution-first** as a general operating skill for authorized multi-step work, whether or not the task is software-related.
- Use **gauntletqa** when establishing, implementing, or reviewing a project's QA process.
- They are complementary: execution-first governs how work is reasoned about and delivered; GauntletQA defines the project's quality and verification workflow.
- Skills are optional and portable. Client discovery, installation paths, and invocation syntax depend on the agent runtime.
