# Cross-CLI Skill and Code Quality Audit — 2026-12-05

## Executive summary

The six requested skill sources were already reviewed in the shared harness intake recorded in the source audit at `/home/mkinney/repos/backend-fixed/docs/planning/AGENT_SKILL_SOURCE_AUDIT_2026-11.md`. Five selected upstream skills are present in `~/.agents/skills`; Cursor, Claude, Codex, OpenCode, Pi, and TaskWizer have documented or locally configured discovery routes, but actual skill activation has not been proven in every client. The material gap was a portable, unified codebase review workflow and consistent ownership for architecture review. This audit adds an AStack-owned `codebase-review` skill and installs it through the shared skill directory.

The code audit was targeted rather than exhaustive. It yielded four actionable findings across backend-fixed and oh-my-pi, plus two architecture investigations. No oh-my-pi code changes are made in this audit; its worktree already contains unrelated user changes. Findings below are ready to become bounded tickets with acceptance criteria.

## Scope and baseline

- AStack: `/nas/Temp/repos/AStack`, baseline `dfc150d`; was clean before this audit. This audit adds the skill, catalog/docs entries, report, and append-only evidence log.
- backend-fixed: `/home/mkinney/repos/backend-fixed`, baseline `cf16867e`; pre-existing changes in `AGENTS.md`, the source audit, and five untracked skill directories were preserved.
- oh-my-pi: `/nas/Temp/repos/oh-my-pi`, baseline `fbac17db52`; pre-existing modifications span TypeScript, Python, install scripts, and tests, plus untracked `.audit/`, operations docs, and workflow/test paths. No changes from this audit were made there.
- Review methods: source and targeted symbol inspection by specialist reviewers; current local skill-path inventory; official client documentation checks. This is not a full source scan or a runtime activation test in each CLI.

## Source intake and disposition

The source revisions and initial decisions below are inherited from the verified 2026-12-05 intake in backend-fixed's `docs/planning/AGENT_SKILL_SOURCE_AUDIT_2026-11.md`. Upstream content was selectively adapted; no third-party skill body is vendored into AStack.

| Source | Reviewed revision | Disposition |
|---|---|---|
| [Anthropic Claude plugins](https://github.com/anthropics/claude-plugins-official/tree/0222014ee4c005916dd3662a736fa3d0409b89ab) | `0222014ee4c005916dd3662a736fa3d0409b89ab` | No wholesale import. Plugin hooks, Claude-only tools, and bundled report workflows do not transfer directly. The requested code-simplifier agent was reviewed and its general simplification discipline is synthesized in `codebase-review`. |
| [Addy Osmani agent skills](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) | `57d90c8b288b6d87787e6451f24af6e095ef4488` | Installed `api-and-interface-design`, `code-simplification`, `deprecation-and-migration`, `observability-and-instrumentation` in `~/.agents/skills`. Other skills were skipped where an existing skill owns the workflow or the domain is too specific. |
| [AStack](https://github.com/aliasfoxkde/AStack/tree/dfc150d80afd067ea2983df3b2f452e1d782be88) | `dfc150d80afd067ea2983df3b2f452e1d782be88` | Existing portable skills were already installed selectively. This audit adds `codebase-review` as a first-party skill rather than importing a vendor copy. |
| [Cursor plugins / pstack](https://github.com/cursor/plugins/tree/a19705b938adff9da71d626b13e8c7901370f8ef) | `a19705b938adff9da71d626b13e8c7901370f8ef` | pstack was reviewed; no broad import due to overlap and client-specific assumptions. `cli-for-agents` from the sibling CLI plugin is installed in `~/.agents/skills`. |
| [Matt Pocock skills](https://github.com/mattpocock/skills/tree/4536c43243015826ff5a107fa6379f3f2419ae6c) | `4536c43243015826ff5a107fa6379f3f2419ae6c` | No new vendor copy. Requested architecture and review practices inform the AStack synthesis; existing skills overlap much of the remaining collection. |
| [tstack](https://github.com/t3dotgg/tstack/tree/680a65b151827c0844366a1aa03ef419d977dacf) | `680a65b151827c0844366a1aa03ef419d977dacf` | No new shared import. Existing client-specific workflows overlap; merge, force-push, watcher, and posting actions remain subject to target-specific authorization. |
| [Lars Artmann deduplicate-code](https://github.com/LarsArtmann/SKILLS/blob/master/deduplicate-code/SKILL.md) | Branch URL reviewed; immutable revision not recorded in the intake | Its duplicate-semantics review principles are synthesized in `codebase-review`. Pin an immutable commit before any future direct import. |

## Shared library coverage

Canonical source is `~/.agents/skills`. The five selected skills above are present there. `~/.cursor/skills` is a directory symlink into the shared library; Claude has per-skill links for those five. Codex and OpenCode support `~/.agents/skills`; Pi's discovery code searches the shared home skill location. TaskWizer's `skills --verbose` listed the five existing additions through Claude links. Official discovery references: [Codex skills](https://developers.openai.com/codex/skills), [Claude Code skills](https://code.claude.com/docs/en/skills), and [OpenCode skills](https://opencode.ai/docs/skills). These establish discovery paths, not successful model invocation in every configured CLI.

Before this change, AStack did not contain a code review, architecture review, simplification, or deduplication skill. Claude had separate `code-review` and `improve-codebase-architecture` directories; Codex had its own `improve-codebase-architecture` copy; the architecture copies differ in workflow and authorization language. This creates drift and means some clients cannot discover the same capability. The new AStack `codebase-review` is a shared, provider-neutral synthesis. Existing client-specific copies were left untouched; migration and de-duplication are a separate planned step after comparing their consumers and metadata.

## Findings

Severity indicates impact if confirmed; confidence describes evidence strength. Paths are relative to their repository.

| ID | Severity / confidence | Finding and evidence | Acceptance condition |
|---|---|---|---|
| H-01 | Medium / high | `backend-fixed/scripts/harnessctl.py:116`: MCP discovery can accept a valid response without consistently requiring a successful process exit. The legacy initialize path checks the process return code first (`:151–159`). A server that emits a valid discovery response and exits nonzero may therefore be reported healthy. | Add a regression fixture for valid discovery output plus nonzero exit; doctor reports failure consistently across discovery and initialize paths; existing healthy-server behavior remains passing. |
| H-02 | Low / high | `backend-fixed/scripts/codex_build_admission.py:455`: duplicate `first in NO_EXEC_COMMANDS` guard is unreachable because the same case returns earlier (`:449–450`). | Remove the dead guard; focused admission tests and the script's lint/type checks remain unchanged. |
| O-01 | Medium / high | `packages/coding-agent/src/ui/overlays/plugins/settings.tsx:124` defines a local `shortenPath`; `packages/coding-agent/src/utils/render-utils.ts:372` already provides a central helper with home handling and path-boundary behavior. | Replace the local helper only after verifying call-site output/error behavior against the central contract; add a focused assertion only if a real consumer-visible regression edge exists; run the relevant package check. |
| O-02 | High investigation / high confidence | `packages/coding-agent/src/session/agent-session.ts` is about 17,380 lines; `AgentSession` starts near line 1,057 and owns state, persistence, model/thinking configuration, compaction, bash, switching, and branching. `agent-session-empty-stop-guard.test.ts` assembles many dependencies to test stop behavior. This is an architecture/testability risk, not proof that a single extraction is correct. | Trace change history, callers, state ownership, and representative tests; propose one cohesive seam with unchanged external behavior and a contract-level test plan before extracting. |
| O-03 | Medium investigation / medium confidence | `packages/coding-agent/package.json:55` exposes a wildcard package export and `src/index.ts:44–90` re-exports many internals. README identifies primary SDK constructs (`README.md:535–538`). The breadth may expose unstable internals to consumers. | Inventory real package consumers and supported API commitments; preserve used public paths, narrow only proven accidental exports, and validate SDK/build consumers. |

Intentional boundary: `packages/coding-agent/src/export/html/template.js` is a standalone HTML output artifact. Similar-looking helpers should not be centralized absent evidence that the artifact contract permits the dependency and behavior change.

## Remediation plan

### Phase 0 — Shared skill source (completed in this audit)

- Add AStack-owned `skills/codebase-review/SKILL.md`, catalog entry, structure entry, and report link.
- Link it into `~/.agents/skills/codebase-review` and `~/.claude/skills/codebase-review`; Cursor inherits it through the existing directory link, and clients that search `.agents` can discover it.
- Validate skill catalog and Markdown links; confirm shared and Claude paths resolve to the AStack source; check TaskWizer listing if available.

### Phase 1 — Correctness and low-risk cleanup (next)

1. H-01: add failing regression coverage for MCP valid-response/nonzero-exit behavior, correct the health decision, then run the focused harness tests.
2. H-02: remove the unreachable guard and run focused admission tests/lint.
3. O-01: replace local path shortening with central utility after call-site contract review, then run package-local checks.

### Phase 2 — Architecture evidence and bounded design

4. O-02: use history/call graph and representative change flows to identify one ownership seam; document a before/after dependency sketch, migration steps, and stateful behavior invariants. Split into small extractions; do not rewrite the class wholesale.
5. O-03: identify internal and external package consumers (workspace, SDK examples, published package users where evidence is available). Decide whether wildcard exports are intentional compatibility surface; record a public API policy before editing exports.

### Phase 3 — Cross-client skill maintenance

6. Compare Claude/Codex architecture copies and existing `code-review` against the new AStack workflow. Keep client-specific adapters only where syntax/tools require them; route shared procedure to one canonical source. Preserve client invocation metadata and avoid changing user-local behavior without a tested migration.
7. Add a client matrix check for discovery paths and a positive/near-miss skill selection probe where each runtime supports deterministic testing. Track actual invocation separately from path visibility.
8. Record immutable revisions and license/disposition for any future direct imports; the Lars source requires a pinned revision before any copy.

## Validation performed for this audit

- Confirmed the five selected vendor-derived skills exist under `~/.agents/skills` and Claude's five links resolve back to that directory.
- Confirmed the architecture review copies differ in instructions and that Codex and Claude have different local copies; did not overwrite either.
- Confirmed AStack was clean before the audit except for the audit ledger created for this task.
- `uv run python scripts/validate_skill_catalog.py`: passed; validated 13 skills.
- `python3 scripts/validate_markdown_links.py`: passed; validated local Markdown links in 69 files.
- `taskwizer skills --verbose`: listed `/codebase-review` at `/home/mkinney/.claude/skills/codebase-review`; the installed links resolve to the AStack source. Cursor's `~/.cursor/skills` directory link resolves to the shared library.
- Positive metadata discovery is verified by TaskWizer listing the skill. A near-miss selection and actual model invocation were not testable through this listing command; they remain runtime-specific validation work.
- The OMP and backend findings were static targeted reviews. No code tests were run for them as part of this audit.

## Review limits

The audit inspected requested skill sources and selected code areas, not every file, runtime, host, or external consumer. Package API compatibility cannot be concluded from workspace source alone. Global skill directory visibility does not prove automatic selection or successful invocation in each CLI. Dirty worktrees prevented treating repository-wide test results as a clean baseline.
