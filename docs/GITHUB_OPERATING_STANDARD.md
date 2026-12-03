# GitHub Operating Standard

**Status:** Project convention for repositories using GauntletQA  
**Reviewed:** 2026-12-03  
**Canonical skills:** [GitHub Repository](../skills/gauntletqa-github-repository/SKILL.md) · [GitHub Releases](../skills/gauntletqa-github-releases/SKILL.md) · [GitHub Actions](../skills/gauntletqa-github-actions/SKILL.md)

This document is the concise policy authority. Skills provide execution procedures and references. Adapt optional controls to the target project's actual stack, maintainers, distribution model, plan, and risk.

## 1. Release naming and version policy

1. A new project with no published release starts at **v0.1.0**. Never invent an initial version, select a random number, use a build counter, or jump to v1 for convenience.
2. The Git tag and GitHub release title are identical and contain **only the version**, e.g. v0.1.0. Do not append product names, "Release", dates, build numbers, emojis, marketing text, "stable", or arbitrary qualifiers.
3. Use the vMAJOR.MINOR.PATCH tag convention. Keep the product manifest at MAJOR.MINOR.PATCH without the Git tag prefix where its ecosystem requires that form.
4. Use patch for backward-compatible fixes and minor for backward-compatible feature sets. Before 1.0, remain on 0.x and document compatibility; SemVer itself does not promise stable compatibility during 0.y.z.
5. Use pre-release identifiers only for actual preview channels, such as v0.2.0-beta.1; set GitHub's pre-release flag. Do not create ad hoc suffixes for build time, CI run, branch, or random values.
6. **v1.0.0 is reserved for a working, relatively polished MVP.** Require evidence for primary user journeys, stated MVP scope, critical bug/security/data-loss status, usable installation/operation/upgrade docs, reviewed public interfaces, repeatable CI/release, tested packaging/deployment, relevant accessibility/privacy/performance/recovery checks, support/security reporting, and current licensing/notices. A project may stay 0.x until ready.
7. Never re-point a published version tag. Correct a released defect with a new version.

## 2. Release details: minimal and traceable

Release descriptions must not be a pasted commit log or a verbose AI-generated essay. Use this sequence:

- **Changelog:** direct link to the exact version section in root CHANGELOG.md, resolved at the release tag (not main).
- **Deployed app:** when applicable, link the immutable/deployment-specific URL for that exact build.
- **Source:** identify the full Git commit SHA used to build/deploy the release.

Recommended body:

~~~markdown
[Changelog](https://github.com/OWNER/REPOSITORY/blob/v0.1.0/CHANGELOG.md#010---YYYY-MM-DD)

[Open deployed app](https://DEPLOYMENT-HASH.PROJECT.pages.dev)

Commit: FULL_40_CHARACTER_COMMIT_SHA
~~~

Omit the deployed-app line for a project without a deployed app. Include only essential migration, breaking-change, security, limitation, or asset information beyond these links.

For Cloudflare Pages, use the hash-specific deployment URL shown in the deployment record and confirm its source commit. Branch aliases and custom domains are mutable; they are not historical version identifiers. Cloudflare may delete old preview deployments, so do not promise permanent retention. Link the stable production domain separately only when useful and label it as the current endpoint.

## 3. Changelog and third-party notices

- Maintain root CHANGELOG.md with an [Unreleased] section and dated, curated version entries.
- Describe user-visible changes under useful headings (Added, Changed, Deprecated, Removed, Fixed, Security).
- Never dump raw Git history as a changelog.
- Keep root THIRD-PARTY-NOTICES.md when redistributed components require notices. Link it from root README.md.
- Record actual third-party component name, upstream, version/commit, license, attribution, modifications, and distribution scope. Do not invent inventory entries.

## 4. Repository layout

Use the root for user-facing product documents: README.md, LICENSE, CHANGELOG.md, and THIRD-PARTY-NOTICES.md.

Use .github/ by default for GitHub-specific collaboration and automation files:

~~~text
.github/
├── ISSUE_TEMPLATE/
│   ├── bug_report.yml
│   ├── feature_request.yml
│   └── config.yml
├── PULL_REQUEST_TEMPLATE.md
├── CODEOWNERS
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── SECURITY.md
├── SUPPORT.md
├── FUNDING.yml
├── dependabot.yml
├── labeler.yml
├── release.yml
├── workflows/
└── actions/
~~~

This is a menu, not a mandatory inventory. Add only files that have a real consumer and verified content. Labeler config requires an action to read it; release.yml is for GitHub generated release notes. CODE_OF_CONDUCT.md, CONTRIBUTING.md, SECURITY.md, SUPPORT.md, and CODEOWNERS can also be in supported root/docs locations. GitHub applies location precedence; keep one canonical file. Preserve valid existing locations unless there is a functional reason to move them.

A GitHub Wiki is separate from the source tree. A wiki/ or .github/wiki/ folder is ordinary content unless a reviewed publish/sync process copies it to the repository's Wiki feature.

## 5. Repository collaboration and governance

- Keep main as the default integration branch unless a product-specific model is documented.
- Use short-lived task branches and reviewable pull requests.
- Document actual contribution steps, supported environments, quality commands, review expectations, and release process.
- Keep issue forms and PR templates short, helpful, and aligned with real workflows.
- Keep a small label taxonomy; do not add labels that no person/process consumes.
- Use .github/CODEOWNERS only with valid users/teams that have write access. Specific rules appear after broad rules; the last match wins.
- Use GitHub rulesets/branch protection for enforcement: required PRs, verified status checks, optional code-owner reviews, no force pushes/deletion on protected branches/tags, and a deliberate merge strategy.
- Branch protection/rulesets are host-side settings, not implied by checked-in YAML.
- Enable security/dependency controls when supported; document plan/access limitations and actual evidence.

## 6. GitHub Actions

- Keep workflow files in .github/workflows/; put local action definitions in .github/actions/<name>/action.yml.
- Use reusable workflows for multi-job pipeline reuse; composite actions for reusable steps inside one job.
- Set explicit least-privilege permissions, timeouts and appropriate concurrency.
- Prefer enforced workflow dependency lockfiles or pin external actions/workflows to verified full commit SHAs.
- Treat fork PR data as untrusted. Do not run PR head code in privileged pull_request_target workflows.
- Prefer OIDC/short-lived credentials; protect production deployments with environments.
- Align stable CI job names with required check rulesets and verify actual workflow runs.
- Keep deployment/release generation tied to a tested tag/commit, not a random counter or moving branch alias.

## 7. Required evidence before declaring completion

A GitHub hygiene task is complete only when relevant files parse, local references resolve, identities/paths are valid, and GitHub settings/runs have been read back where the claim depends on them.

A release is complete only when the tag, title, package version, changelog section, candidate commit, assets, deployment URL, and source SHA agree—and the published GitHub record and deployment have been verified.

An Actions change is complete only when static validation passes and the intended event path has an observed run or the exact missing live verification is recorded.

## 8. Skills

- [Repository standards and community files](../skills/gauntletqa-github-repository/SKILL.md)
- [Versioning and releases](../skills/gauntletqa-github-releases/SKILL.md)
- [Secure GitHub Actions](../skills/gauntletqa-github-actions/SKILL.md)
