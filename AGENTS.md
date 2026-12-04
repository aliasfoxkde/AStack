# AStack contributor instructions

AStack is a portable QA skill and integration framework. Project procedures live in `docs/`; the first-party skill catalog lives in `skills/README.md`.

- Keep the core workflow usable without network access or optional integrations.
- Load only the stack and adapter references relevant to the task.
- Preserve evidence boundaries: plans and configs are not proof of execution; a mock proves only the behavior it exercises.
- Keep third-party skill intake pinned and reviewed. Never import or update instructions silently.
- Keep changes atomic and identify an observable completion criterion for each task.
- For non-trivial decisions, reason from first principles and validate with deterministic evidence. Do not repeatedly reopen a sound decision without new facts or changed constraints.
- When multiple valid approaches are equivalent, choose the simplest complete approach that satisfies the requirements and preserves project invariants.
- Maintain strategic alignment: local tactical changes must not silently redirect architecture, scope, or established project goals.
- Keep user-facing communication concise and outcome-focused; do not expose private reasoning traces, self-talk, or false-start narration. State decisions, evidence, results, and actionable blockers.
- For a skill change, run the catalog contract checks and review both a positive trigger and a near-miss description when a target runtime is available.
- For Markdown or documentation changes, run `python3 scripts/validate_markdown_links.py` and resolve broken local references.
- For a website change, preserve semantic HTML, keyboard operation, responsive layout, and WCAG evidence. Automated checks do not prove conformance.
- For GitHub governance, release/version/tag work, or Actions changes, use the matching `github-repository`, `github-releases`, or `github-actions` skill from `skills/README.md` and follow `docs/GITHUB_OPERATING_STANDARD.md`.
- Do not commit secrets, generated reports with sensitive data, caches, or downloaded third-party skill contents.
