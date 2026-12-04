# AStack skills

AStack packages focused skills that load only when their task applies. Install the smallest useful set in your agent client; portable skills do not require the local machine-specific tools used during development.

| Invoke | Use it for |
|---|---|
| `$qa` | Plan and verify a bounded software change with stack-specific quality gates. |
| `$baseline-audit` | Establish a measured baseline and work through a phased repository quality plan. |
| `$repo-hygiene` | Review repository identity, structure, docs lifecycle, CI, and quality controls. |
| `$doc-structure` | Audit documentation placement, authority, navigation, and lifecycle. |
| `$memory-curation` | Turn verified recurring lessons into short, maintained project guidance. |
| `$context-routing` | Select only enabled, provenance-reviewed skills or services for a task. |
| `$remote-ci` | Run and verify checks on a configured remote runner such as GitForge. |
| `$pattern-scan` | Run and triage a configured Aegis, Atheon, or compatible scanner. |
| `$execution-first` | Apply general strategic execution guidance to authorized multi-step work. |
| `$github-repository` | Set up GitHub community files, collaboration defaults, and repository governance. |
| `$github-releases` | Manage versioning, release notes, tags, and deployment provenance. |
| `$github-actions` | Design secure, deterministic GitHub Actions workflows and CI/CD. |

Use `$qa` for a feature or bug's verification plan; use `$baseline-audit` for broad remediation. `$repo-hygiene` covers the repository as a whole, while `$doc-structure` stays focused on docs. `$context-routing` handles capability selection and provenance; it does not implement a router or authorize external calls. `$remote-ci` and `$pattern-scan` require configured services and never imply a live integration by their presence alone.

See the [source audit](https://github.com/aliasfoxkde/AStack/blob/main/docs/research/SYSTEM_SKILL_AUDIT_2026-12-04.md) for provenance and boundaries, and [installation](https://github.com/aliasfoxkde/AStack/blob/main/docs/INSTALL.md) for portable install guidance.

For GitHub-hosted repositories, read the [GitHub operating standard](https://github.com/aliasfoxkde/AStack/blob/main/docs/GITHUB_OPERATING_STANDARD.md). The three GitHub skills divide governance, releases, and Actions into independently loadable workflows.
