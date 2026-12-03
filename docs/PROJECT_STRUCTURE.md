# Project structure

| Path | Purpose |
|---|---|
| skills/README.md | First-party skill catalog, selection guidance, and invocation names |
| skills/execution-first/SKILL.md | General strategic execution and deterministic decision-making skill |
| skills/gauntletqa/SKILL.md | Small routing entrypoint for the reusable QA skill |
| skills/gauntletqa-github-repository/ | GitHub repository structure, community health, collaboration and governance |
| skills/gauntletqa-github-releases/ | SemVer, changelog, release title/body, tag and deployment provenance |
| skills/gauntletqa-github-actions/ | Actions workflow design, reuse, CI/CD and supply-chain security |
| skills/<skill>/agents/ | Optional client-specific skill interface metadata |
| skills/gauntletqa/references/ | Branch-specific stack, accessibility, metrics, mutation, and integration guidance |
| integrations/ | Opt-in capability registry and portable adapter contracts |
| docs/ | User and contributor workflows, configuration, procedures, and examples |
| docs/GITHUB_OPERATING_STANDARD.md | Canonical GitHub policy for projects using these skills |
| docs/research/ | Dated source synthesis, evidence and research decisions |
| website/ | Static, accessible project landing page |
| scripts/ | Deterministic skill-catalog and Markdown-link contract checks |
| tests/ | Unit tests for catalog, link, adapter, and CLI contracts |
| .github/workflows/ | Repository-local checks aligned with the active required-status rules |

Each skill is independently installable. The skill entrypoint is the source of truth for its agent workflow; the catalog explains selection, and docs explain operation and integration. Avoid duplicating long procedures across skills or always-loaded instructions. Keep focused reference material beside the skill that owns it.

GitHub community and automation files use GitHub-recognized locations under .github/ where appropriate. Product documents such as README, LICENSE, changelog, and third-party notices remain at the repository root. See the [GitHub Operating Standard](GITHUB_OPERATING_STANDARD.md).
