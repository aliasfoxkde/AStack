# GitHub Best Practices Research

**Research date:** 2026-12-03
**Scope:** GitHub repository governance, community files, versioning/releases, changelogs, GitHub Actions, dependency automation, and deployment provenance.
**Output:** The three GitHub skills and [GitHub Operating Standard](../GITHUB_OPERATING_STANDARD.md).

## Executive findings

1. GitHub supports conventional repository metadata paths, but not every file in .github/ is a native GitHub feature. Workflows, issue templates, Dependabot and release-note configuration have defined paths. A labeler YAML file is only configuration for a particular action, not an automatic GitHub facility.
2. Community-health files and CODEOWNERS can exist in more than one location. GitHub applies precedence; duplicate files create shadowing and ambiguity. The selected standard prefers .github/ for new GitHub governance files, while product documents (README, LICENSE, CHANGELOG, third-party notices) remain at the root.
3. GitHub Wiki content is stored separately from the normal source repository. A checked-in wiki/ directory needs an explicit sync/publish process; .github/wiki/ is not a native Wiki location.
4. SemVer defines numeric version semantics but does not prescribe a project's first release. The project-specific rule is intentionally stricter: first published release v0.1.0; v1.0.0 only for a working, relatively polished MVP.
5. GitHub releases are Git-tag-backed records. The tag must identify the tested source commit. The release title is kept to the version alone; the body is deliberately minimal and points to the exact changelog section, deployment URL when applicable, and full source commit SHA.
6. Cloudflare Pages hash URLs are deployment-specific aliases, unlike moving branch aliases/custom domains. They are not necessarily permanent; Cloudflare documents deletion/retention rules for old previews. The exact source SHA must be recorded alongside the deployment URL.
7. GitHub Actions security depends on explicit token permission boundaries, pinned/locked action dependencies, safe handling of untrusted PR content, environment separation, and credential hygiene—not merely a successful YAML parse.
8. Required status checks and branch/ruleset settings live in GitHub settings. Checked-in policy files are intent/documentation unless a running tool consumes them and enforcement is confirmed.

## Research method and source ranking

Sources were ranked in this order: current GitHub documentation for GitHub-specific behavior; SemVer and Keep a Changelog for version/changelog semantics; Cloudflare docs for Pages deployment identity; Conventional Commits and OpenSSF guidance as optional process references. Official product docs are mutable, so future agents should re-check behavior before changing host settings or relying on feature availability.

## Findings and applied decisions

### Community files and repository layout

- GitHub's documentation describes supported community health files and fallback lookup across the repository, root, and docs/ paths, including the precedence of .github/ where duplicates exist. This supports a single canonical file and no shadow copies.
- The CODEOWNERS file can live in .github/, root, or docs/; lookup uses that order. Paths are case-sensitive, some gitignore syntax is unsupported, owner users/teams need write access, and the last matching rule has precedence.
- GitHub issue templates/forms belong in .github/ISSUE_TEMPLATE/; configuration can route contributors to external contacts and control blank issue access.
- GitHub Wikis are managed through the repository Wiki feature, locally using a separate wiki repository. A tracked directory in the source tree is not automatically published there.
- The project convention puts .github/ first for new GitHub collaboration/configuration files but retains README/LICENSE/CHANGELOG/THIRD-PARTY-NOTICES at root for user and distribution discoverability. Existing valid root community files are not moved solely for style.
- A code of conduct should be selected intentionally and backed by a reporting/enforcement path. It should not be inserted as empty boilerplate.

### Releases and version semantics

- SemVer 2.0.0 defines MAJOR for incompatible public API changes, MINOR for backwards-compatible functionality, PATCH for backwards-compatible fixes, and optional pre-release/build metadata. The v prefix is a common Git tag convention; it is not part of the SemVer core number.
- GitHub releases are based on Git tags that identify repository history. The release date may differ from the tag date. A release is not just a title; its tag target and assets must be checked.
- GitHub-generated release notes can include merged PRs, contributors and a full changelog link, and can be categorized with .github/release.yml. That output can be useful but should not be published blindly when the project requires minimal release details.
- Keep a human-curated changelog. The Keep a Changelog guide explicitly discourages dumping raw Git logs and recommends categorizing changes.
- The policy v0.1.0 first, version-only release titles, and withholding v1.0.0 for the polished MVP are project conventions layered on top of SemVer; they are not claims made by GitHub or SemVer.
- The minimal release body links the exact tag's changelog heading, a provider-specific deployment URL where relevant, and the actual full source commit SHA. It omits app links for non-deployed projects.

### GitHub Actions and supply chain

- GitHub's secure-use documentation recommends least privilege and identifies a read-only contents token as a good default. Workflow syntax allows permissions to be scoped per workflow/job; once specific permissions are provided, unspecified scopes become none.
- GitHub's secure-use reference recommends pinning actions to full-length commit SHAs when no stronger supported dependency lock mechanism is used. The human-readable version comment improves reviewability; updates should be reviewed as supply-chain changes.
- GitHub specifically warns that pull_request_target becomes dangerous when workflows check out/build/execute fork-controlled code in a privileged context. Use pull_request for normal PR validation and isolate privileged metadata/deploy operations.
- Reusable workflows compose jobs/pipelines; composite actions package steps within a job. They are not interchangeable.
- The workflow standard therefore requires explicit permissions, SHAs or an enforced dependency lock, safe event design, OIDC/short-lived cloud credentials when available, protected deployment environments, timeouts, concurrency, and actual run verification.
- GitHub's current reference for pull_request_target identifies a policy change dated 2026-12-02 for affected public repositories. The precise effective policy can depend on repository/organization settings; check live policy insights rather than inferring status from the article wording.

### Dependency and branch governance

- Dependabot configuration is required at .github/dependabot.yml, uses version 2, and needs real package ecosystem/directory entries. Current documentation describes grouping and cooldown controls to reduce review noise; cooldown applies to version updates, not security updates.
- GitHub rulesets can require status checks and constrain branches/tags. Required status-check names and their source matter; CI names must remain stable, and settings should be verified in GitHub.
- OpenSSF Best Practices offers useful project hygiene prompts including unique versions/releases, changelog quality, public contribution paths, architecture/security documentation, and HTTPS. It is a voluntary checklist, not a mandatory GitHub setting.

### Cloudflare Pages version-specific links

- Cloudflare Pages creates hash-based preview URLs. The hash URL is a deployment-specific alias that stays associated with that deployment until deletion; branch aliases update as commits change.
- Old previews are subject to provider retention/deletion rules. Do not promise indefinite lifetime.
- Release notes should use the deployment URL copied from the deployment record and record the exact Git commit SHA verified in that record. Do not try to construct the URL by replacing the hash with the Git SHA.

## Source register

All sources below were checked on 2026-12-03 unless noted by their own page metadata.

| Source | What it supports |
|---|---|
| [GitHub: Creating a default community health file](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file) | Supported community health files, location and lookup precedence |
| [GitHub: Setting guidelines for repository contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors) | CONTRIBUTING file locations and GitHub UI entry points |
| [GitHub: About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) | CODEOWNERS locations, syntax, access, precedence and limits |
| [GitHub: Configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) | Issue templates and forms |
| [GitHub: Adding a code of conduct](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-code-of-conduct-to-your-project) | Adopt a policy that can be enforced; locations and attribution |
| [GitHub: Adding support resources](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-support-resources-to-your-project) | SUPPORT file and help links |
| [GitHub: Adding or editing Wiki pages](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages) | Wiki feature and local editing workflow |
| [GitHub: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) | Releases are based on Git tags |
| [GitHub: Managing releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) | Create and publish a release from a tag |
| [GitHub: Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes) | Generated note contents and .github/release.yml categories/exclusions |
| [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) | MAJOR/MINOR/PATCH, prerelease and build metadata semantics |
| [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) | Human-curated change categories; avoid raw Git log dumps |
| [GitHub: Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) | Least privilege, token and action dependency security |
| [GitHub: Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) | Explicit GITHUB_TOKEN permission scopes |
| [GitHub: Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) | Untrusted PR execution risks and current policy context |
| [GitHub: Reusing workflow configurations](https://docs.github.com/en/actions/concepts/workflows-and-actions/reusing-workflow-configurations) | Reusable workflow vs composite action |
| [GitHub: Dependabot configuration options](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) | Ecosystems, grouping, schedule and cooldown |
| [GitHub: Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) | Required check policies |
| [Cloudflare: Pages preview deployments](https://developers.cloudflare.com/pages/configuration/preview-deployments/) | Hash deployment URL vs mutable branch aliases and retention |
| [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) | Optional structured commit messages |
| [OpenSSF Best Practices](https://bestpractices.coreinfrastructure.org/en) | Voluntary open-source project governance prompts |

## Limitations and maintenance

- This is a point-in-time synthesis, not an exhaustive audit of every GitHub feature, plan entitlement, repository setting, or third-party action.
- GitHub features and UI/API behavior change. Check current official docs and the target repository's live settings before implementing controls.
- The user-specific release naming rule and v1.0.0 maturity gate are AStack conventions, introduced while the project was named GauntletQA before its 2026-12-04 rename; adapt them only through a user/maintainer decision.
- Search-result excerpts and checked-in YAML are not runtime evidence. Verify exact live behavior through GitHub and provider deployment records.
