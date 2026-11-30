# Conventions

- Use lowercase hyphenated skill and package names; the skill directory and YAML `name` must match.
- Use Markdown for procedure/reference documents, YAML for human-edited configuration, and Python standard library for catalog contract checks.
- Keep integrations opt-in and adapter-specific. Missing adapters must leave the base workflow usable.
- Record third-party provenance before adoption: repository, immutable revision, review date, local changes, required tools/capabilities, and fallback.
- Treat a failing QA gate as evidence requiring diagnosis. Retrying does not erase the first failure.
- Use evidence statuses consistently: `supported` means an observed runnable path; `partial` means a demonstrated but bounded path; `unknown` means not verified; `not supported` means an explicit boundary.
- Keep web accessibility findings criterion-specific and separate automated results from human review.
