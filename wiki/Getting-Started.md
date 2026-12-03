# Getting Started

## Level 1: install

The skill is portable. Copy or install `skills/gauntletqa/` into the skill directory recognized by your agent. See the repository's [install guide](https://github.com/aliasfoxkde/GauntletQA/blob/main/docs/INSTALL.md) for supported layouts. The skill itself has no runtime dependency.

## Level 2: invoke

Ask the agent to apply GauntletQA to a concrete change, for example:

> Add pagination to the events endpoint. Use GauntletQA to scope the work, identify the repository's test and lint commands, implement the change, and report the evidence and any checks you could not run.

For a web change:

> Add an inline validation message to this form. Use GauntletQA, preserve keyboard behavior, and evaluate the applicable WCAG 2.2 AAA criteria.

The skill first reads the repository's instructions, manifests, working tree, and CI. It loads only the stack profile and references needed for the task.

## Level 3: review the outcome

Expect a short task list, selected checks, results, and gaps. For substantial changes, require a QA record. Confirm commands actually ran and reports exist; a planned check is not a passed check. Preserve the repository's own policy and toolchain.

## Add project configuration

Create a `gauntletqa.yaml` in the repository root when the project needs durable profile and gate choices. Start from [Configuration](Configuration.md), then adapt profiles to the manifests and tools actually present. Configuration selects checks; it does not install tools or authorize external services.

## Next steps

- Follow [[Core Workflow|Core-Workflow]] for the lifecycle.
- Read [[QA Procedures|QA-Procedures]] for layer selection and evidence.
- Add integrations only after reviewing [[Integrations|Integrations]].
- Run [[Benchmarks|Benchmarks]] to compare instruction or agent changes.
