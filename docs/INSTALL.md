# Install the skill

Copy or link `skills/gauntletqa` into the skill directory used by your agent client. The folder contains loader-compatible `SKILL.md` and optional interface metadata at `agents/openai.yaml`. Client discovery and installation paths differ; use the client's documented skill mechanism.

Invoke it explicitly with `$gauntletqa` or ask for a project QA plan. Automatic invocation is enabled. The skill stays concise and loads only the applicable reference files.

No integrations are required. Enable individual adapters in `integrations/registry.yaml` only after configuring and reviewing their source, tools, permissions, and fallback. Never put provider credentials in the skill or repository.
