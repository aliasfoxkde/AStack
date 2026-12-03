# Install the skills

GauntletQA includes two independent, portable first-party skills:

- **[Execution First](../skills/execution-first/SKILL.md)** — general operating guidance for strategic reasoning, first-principles decisions, deterministic validation, stable direction, and execution of authorized work.
- **[GauntletQA](../skills/gauntletqa/SKILL.md)** — a project-specific quality workflow for planning and verifying software changes.

## Install one or both

Copy or link the selected skill folder into the skill directory used by your agent client. Preserve the folder name and its contents, including optional `agents/openai.yaml` metadata. For example, install:

- `skills/execution-first` to use `$execution-first`.
- `skills/gauntletqa` to use `$gauntletqa`.

Install both when the agent should apply execution-first behavior while also using GauntletQA for software quality work. Client discovery paths, installation commands, and invocation syntax differ; follow the client's documented skill mechanism.

## Usage

Invoke `$execution-first` for authorized multi-step tasks where disciplined strategy, evidence-based decisions, and delivery matter. Invoke `$gauntletqa` when establishing or improving a project's QA process. They complement one another and do not require a specific model, router, or CI host.

No integrations are required. Enable individual adapters only after configuring and reviewing their source, tools, permissions, and fallback. Never put provider credentials in a skill or repository.
