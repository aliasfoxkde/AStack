# Contributing

1. Open an issue or discussion for a behavior change that affects the skill or adapter contract.
2. Keep each pull request focused and atomic. Include user-visible acceptance, affected adapters, and evidence.
3. Run `uv sync --locked`, `uv run ruff format --check`, `uv run ruff check scripts tests features/steps`, `uv run mypy scripts tests`, `uv run python -m unittest discover -s tests -v`, and `uv run behave features`.
4. For skill changes, update relevant references and verify the trigger boundary. For third-party intake, record immutable provenance and local deviations.
5. For web-facing changes, include keyboard and responsive checks; distinguish automated results from manual WCAG evidence.

Do not submit secrets, private scan reports, generated third-party skill copies, or unreviewed permission changes.
