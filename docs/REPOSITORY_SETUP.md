# GitHub repository setup

Repository identity verified for `aliasfoxkde/AStack` on 2026-12-04. The settings and controls below were last checked on 2026-12-02 unless a later date is stated.

## Enabled and verified

- Public repository on `main`; MIT-licensed.
- Issues, Discussions, Sponsorships, and Wiki enabled. No funding destinations are configured.
- PR auto-merge, branch update suggestions, and delete-head-branch-on-merge enabled.
- Immutable releases enabled through the repository API.
- GitHub Pages uses the pinned workflow in `.github/workflows/pages.yml` and the `website/` directory.
- CodeQL default setup is configured for Python with the extended query suite. The initial analysis completed with zero alerts.
- Dependabot vulnerability alerts and automated security fixes were enabled through the repository REST API on 2026-12-02. The API accepted both enablement requests; alert enumeration returned zero alerts at the time checked.
- GitHub Actions quality workflow is configured for Python 3.12 and 3.13, link checking, 99% combined statement/branch coverage, Gherkin scenarios, and mutation testing. Check results for the new candidate commit are required before merge.
- The equivalent GitForge pipeline contract is in `.gitforce.yml`; no live GitForge run is recorded yet.
- The active `Safeguards` ruleset is derived from `config/Safeguards.json`. It protects the default, stable, and release branches with deletion/force-push prevention, linear history, PR rules, required CodeQL analysis, Python 3.12/3.13 checks, and documentation link checking. These job names were observed on PR #1 and are applied through the repository ruleset API.

## Deliberate template differences

The workspace `Safeguards` template includes automatic Copilot code review, GitHub Code Quality, and Code Quality coverage rules. The Copilot rule can consume billed AI credits; Code Quality is a separately billed feature. Neither was enabled because no usage budget was authorized. The associated Code Quality/coverage rules were left out; project-level combined statement/branch coverage is measured by the CI workflow at a 99% minimum. The live result is reported in each successful CI run.

## Not verifiable through the available API

GitHub's repository REST API does not expose the “automatically close issues linked to merged pull requests” setting. It remains unverified and must not be claimed as enabled. Verify it in **Settings → General → Issues** when an authenticated web session is available.
