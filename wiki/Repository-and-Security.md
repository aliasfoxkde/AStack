# Repository and Security

GauntletQA uses protected branches, pull requests, automated quality gates and CodeQL. The checked-in `config/Safeguards.json` records the repository's branch-protection intent; current host settings and documented exceptions are in [`docs/REPOSITORY_SETUP.md`](https://github.com/aliasfoxkde/GauntletQA/blob/main/docs/REPOSITORY_SETUP.md).

## Report a vulnerability

Do not publish sensitive exploit details in a public issue. Follow the private reporting instructions in [SECURITY.md](https://github.com/aliasfoxkde/GauntletQA/blob/main/.github/SECURITY.md). Include affected commit/version, impact, reproduction, and a safe mitigation if known.

## Supply chain and adapter trust

Third-party skill text is executable guidance and must be reviewed as an input. Require immutable revision, source reference, review date, declared tools, and deviations before loading. Store credentials outside the skill catalog. Limit scans and adapters to the permissions they need; a router never grants permissions or waives required checks.
