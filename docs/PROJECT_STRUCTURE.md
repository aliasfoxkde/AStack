# Project structure

| Path | Purpose |
|---|---|
| `skills/gauntletqa/SKILL.md` | Small routing entrypoint for the reusable skill |
| `skills/gauntletqa/references/` | Branch-specific stack, accessibility, metrics, mutation, and integration guidance |
| `integrations/` | Opt-in capability registry and portable adapter contracts |
| `docs/` | User and contributor workflows, configuration, procedures, and examples |
| `website/` | Static, accessible project landing page |
| `scripts/` | Deterministic catalog contract checks |
| `.github/workflows/` | Repository-local checks; platform adapters are documented separately |

The skill is the source of truth for agent workflow. The docs explain operation and integration. Avoid copying long stack recipes into the root skill or always-loaded instructions.
