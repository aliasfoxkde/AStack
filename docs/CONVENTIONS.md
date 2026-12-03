# Conventions

- Use lowercase hyphenated skill and package names; the skill directory and YAML `name` must match.
- Keep each first-party skill independently installable, with a loader-readable `SKILL.md` and optional client metadata under `agents/`.
- Keep the skill catalog in `skills/README.md`; update it whenever a first-party skill is added, renamed, or removed.
- Use Markdown for procedure/reference documents, YAML for human-edited configuration, and Python standard library for catalog contract checks.
- Keep integrations opt-in and adapter-specific. Missing adapters must leave the base workflow usable.
- Record third-party provenance before adoption: repository, immutable revision, review date, local changes, required tools/capabilities, and fallback.
- Treat a failing QA gate as evidence requiring diagnosis. Retrying does not erase the first failure.
- Prefer first-principles reasoning and deterministic validation over speculation. Do not change an established direction without material evidence, changed requirements, or a demonstrated constraint.
- When valid options are equivalent, prefer the simplest complete option that satisfies all requirements and preserves project invariants.
- Record material decisions with the choice, rationale, evidence, and condition that would justify revisiting them.
- Use evidence statuses consistently: `supported` means an observed runnable path; `partial` means a demonstrated but bounded path; `unknown` means not verified; `not supported` means an explicit boundary.
- Keep web accessibility findings criterion-specific and separate automated results from human review.
- Keep `.github/CONTRIBUTING.md` and `.github/SECURITY.md` as the single GitHub-discoverable community and security policy files; link to them instead of copying their content.
- Keep `docs/README.md` as the one documentation map. Link every maintained document from it, group dated evidence under `docs/audits/`, and label historical findings by their observation date.
