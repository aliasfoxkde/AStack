# Skill catalog

GauntletQA ships independently invocable, condition-loaded skills. Install only the skills relevant to the agent or workflow; each skill folder is self-contained.

| Skill | Purpose | Invoke |
|---|---|---|
| [execution-first](execution-first/SKILL.md) | Strategic, deterministic execution; first-principles decisions; stable direction; verified completion | $execution-first |
| [gauntletqa](gauntletqa/SKILL.md) | Project-specific risk-based QA planning, implementation checks, and evidence | $gauntletqa |
| [gauntletqa-doc-structure](gauntletqa-doc-structure/SKILL.md) | Audit documentation, navigation, file placement, and lifecycle | $gauntletqa-doc-structure |
| [gauntletqa-baseline-audit](gauntletqa-baseline-audit/SKILL.md) | Establish a measured project baseline and execute phased remediation | $gauntletqa-baseline-audit |
| [gauntletqa-memory-curation](gauntletqa-memory-curation/SKILL.md) | Turn verified recurring session lessons into durable project docs | $gauntletqa-memory-curation |
| [gauntletqa-github-repository](gauntletqa-github-repository/SKILL.md) | GitHub repository structure, community files, collaboration, labels, ownership, and governance | $gauntletqa-github-repository |
| [gauntletqa-github-releases](gauntletqa-github-releases/SKILL.md) | SemVer versioning, clean release titles/details, changelog, deployment provenance, and artifacts | $gauntletqa-github-releases |
| [gauntletqa-github-actions](gauntletqa-github-actions/SKILL.md) | Secure, deterministic GitHub Actions workflows, reusable workflows, local actions, and CI/CD | $gauntletqa-github-actions |

## Selection

- Use **execution-first** as a general operating skill for authorized multi-step work, whether or not the task is software-related.
- Use **gauntletqa** when establishing, implementing, or reviewing a project's QA process.
- Use **gauntletqa-doc-structure** for general repository documentation and information architecture.
- Use the **GitHub repository** skill for community health files, templates, CODEOWNERS, Dependabot, labels, branch controls, and metadata.
- Use the **GitHub releases** skill for version selection, changelogs, tags, GitHub release details, and deployment provenance.
- Use the **GitHub Actions** skill for workflows, local/reusable actions, CI/CD, and workflow security.
- Companion skills are focused workflows; they reuse shared repository/QA standards rather than duplicating them.

Execution First governs reasoning and delivery; GauntletQA defines quality and verification practices; focused skills own their domain procedures. They can be used together or separately.

## Installation and compatibility

Skills are optional and portable. Client discovery, installation paths, and invocation syntax depend on the agent runtime. See [installation instructions](../docs/INSTALL.md).
