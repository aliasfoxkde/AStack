# GitHub repository setup

Verified for `aliasfoxkde/GauntletQA` on 2026-11-30.

## Enabled and verified

- Public repository on `main`; MIT-licensed.
- Issues, Discussions, Sponsorships, and Wiki enabled. No funding destinations are configured.
- PR auto-merge, branch update suggestions, and delete-head-branch-on-merge enabled.
- Immutable releases enabled through the repository API.
- GitHub Pages uses the pinned workflow in `.github/workflows/pages.yml` and the `website/` directory.
- CodeQL default setup is configured for Python with the extended query suite. The initial analysis completed with zero alerts.
- GitHub Actions quality workflow completed successfully; the equivalent GitForge pipeline contract is in `.gitforce.yml`, but no GitForge run is recorded yet.
- The active `Safeguards` ruleset is derived from `config/Safeguards.json`. It protects the default, stable, and release branches with deletion/force-push prevention, linear history, PR rules, the passing `Quality gates / python` check, and required CodeQL analysis.

## Deliberate template differences

The workspace `Safeguards` template includes automatic Copilot code review, GitHub Code Quality, and Code Quality coverage rules. The Copilot rule can consume billed AI credits; Code Quality is a separately billed feature. Neither was enabled because no usage budget was authorized. The associated Code Quality/coverage rules were left out; project-level branch coverage is measured by the CI workflow at a 70% minimum. The live Python coverage result is reported in each successful CI run.

## Not verifiable through the available API

GitHub's repository REST API does not expose the “automatically close issues linked to merged pull requests” setting. It remains unverified and must not be claimed as enabled. Verify it in **Settings → General → Issues** when an authenticated web session is available.
