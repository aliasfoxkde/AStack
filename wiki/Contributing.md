# Contributing

## Propose a change

Open an issue for a broader proposal or a pull request for a bounded fix. Explain the user problem, affected behavior, risks, acceptance criteria and evidence. Keep changes atomic and preserve unrelated work.

## Validate

Use the repository's pinned environment:

```sh
uv sync --locked
uv run ruff format --check .
uv run ruff check .
uv run mypy scripts tests
uv run coverage run -m unittest discover -s tests -v
uv run coverage report --fail-under=99
uv run behave
uv run python scripts/run_benchmarks.py --list
```

For documentation, check links, commands, claims and integration status against the current repo. For benchmark changes, update case contracts, add scorer tests where needed, and preserve comparable historical runs.

## Contribution standards

- Keep skill instructions actionable and progressive: core workflow first, detailed material behind a condition-triggered reference.
- Add integrations as opt-in with pinned provenance and positive/failure-path evidence.
- Never claim checks, scans, accessibility conformance or external support that were not observed.
- Keep changes reviewable, tests deterministic, and reports clear about limitations.

See [CONTRIBUTING.md](https://github.com/aliasfoxkde/GauntletQA/blob/main/.github/CONTRIBUTING.md) for repository-specific details.
