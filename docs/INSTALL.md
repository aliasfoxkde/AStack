# Install the skills

AStack includes portable first-party skills. The recommended starting set is:

- **[Execution First](../skills/execution-first/SKILL.md)** — general operating guidance for strategic reasoning, first-principles decisions, deterministic validation, stable direction, and execution of authorized work.
- **[QA skill](../skills/qa/SKILL.md) (`$qa`)** — a project-specific quality workflow for planning and verifying software changes.

## Install core skills and optional companions

Copy or link the selected skill folder into the skill directory used by your agent client. Preserve the folder name and its contents, including optional `agents/openai.yaml` metadata. For example, install:

- `skills/execution-first` to use `$execution-first`.
- `skills/qa` to use `$qa`.

Install companion skills from the [catalog](../skills/README.md) only when their task applies. Client discovery paths, installation commands, and invocation syntax differ; follow the client's documented skill mechanism.

## Usage

Invoke `$execution-first` for authorized multi-step tasks where disciplined strategy, evidence-based decisions, and delivery matter. Invoke `$qa` when establishing or improving a project's QA process. They complement one another and do not require a specific model, router, or CI host.

No integrations are required. Enable individual adapters only after configuring and reviewing their source, tools, permissions, and fallback. Never put provider credentials in a skill or repository.
