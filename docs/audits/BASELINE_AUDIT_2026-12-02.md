# AStack baseline audit

**Started:** 2026-12-02
**Starting commit:** `cb7ba17de5ea7c1f3a3f89683c4c4fac81163742`
**Branch:** `feat/third-party-provenance-gate`
**Remote at audit start:** `origin` (`aliasfoxkde/GauntletQA`; repository renamed to `aliasfoxkde/AStack` on 2026-12-04)
**Scope at audit start:** GauntletQA repository, its GitHub configuration, and integrations that can be exercised without weakening allowlists or inventing credentials. No release or deployment is authorized by this audit.

## Starting evidence

- Worktree clean; branch matched its remote at the starting commit.
- Local gates: 27/27 unit tests, 3/3 Behave scenarios, Ruff format/lint, mypy strict, Python compilation, and skill catalog validation passed.
- Coverage: 84% combined statement/branch report against a 70% minimum (`scripts`: 193 statements, 25 missed, 76 branches, 16 partial).
- GitHub PR #1 is a draft and blocked. At the starting SHA, Python quality and Python/Actions analysis passed; CodeQL was queued.
- GitHub security settings: secret scanning and push protection enabled; Dependabot alerts and security updates disabled.
- CI exercises Python 3.13 only; package metadata says Python >=3.12.
- Integration contracts/tests exist, but live GitForge, Aegis, Amortyx, and OpenCodifier paths have no recorded receipt. The managed Aegis queue has previously denied this repository by allowlist.
- The initial benchmark records 8/8 rubric cases from a single reviewer. This is guidance coverage, not measured agent task performance.
- At the starting commit there was no AAA accessibility audit, mutation run, or documentation link check. Follow-up evidence is recorded below as it is collected.

## Findings and disposition

| ID | Finding and evidence | Priority | Acceptance | Status |
|---|---|---:|---|---|
| QA-01 | CodeQL was queued on PR #1; PR remains draft/blocked. | P0 | Required jobs conclude successfully at the candidate SHA; findings are resolved and PR review is complete. | active; latest `Analyze (python)` and `Analyze (actions)` jobs are running for `afe5a8e`; PR remains draft |
| QA-02 | Dependabot alerts and security updates were disabled in repository settings. | P1 | Alerts and automated security updates are enabled via GitHub API and confirmed by read-back; resulting alerts are triaged. | complete; API accepted both enablement requests and alert enumeration returned zero |
| QA-03 | CI tests only Python 3.13 despite `requires-python >=3.12`. | P1 | CI runs the supported Python endpoints and reports each result. | complete on candidate `17f85ca`; Python 3.12 and 3.13 jobs passed |
| QA-04 | No automated Markdown/HTML link gate exists. | P1 | A pinned link checker runs on repository docs/wiki/site and local links pass; external transient failures are handled explicitly. | active; link checks passed at `a162656`; current `afe5a8e` run is in progress |
| QA-05 | Coverage gate was 70% and had no mutation evidence. | P1 | Pinned mutation tool runs against scoped production code; killed/survived/timeout/excluded counts and a raw report are retained. | active; 99% coverage gate and mutmut CI pass; 100% local coverage across 49 tests; 480/627 mutants killed (76.56%), 147 survived; 105 constant-only variants were classified and 42 behavior-sensitive survivors remain under review; no score gate |
| QA-06 | Website has no WCAG 2.2 AAA audit receipt. | P1 | A dated criterion matrix plus automated checks and keyboard/zoom/AT review records pass, non-applicability, and unresolved results. Do not claim conformance without all applicable evidence. | active; automated scans and skip-link keyboard fix recorded; manual AT/zoom review open |
| QA-07 | GitForge config has not been run on GitForge. | P1 | Actual pipeline run at candidate SHA records each job, artifacts, and failure behavior. | blocked; local API is healthy but GitForge CLI is unauthenticated and API returns 401 |
| QA-08 | Aegis contract is tested with a fake scanner only; managed scan allowlist is a known boundary. | P1 | Real scanner/profile/version and report are captured through an authorized path, or exact allowlist blocker remains recorded. | active; local Aegis 0.6.6 ran; no high/medium findings after wording fixes; low/info heuristics remain |
| QA-09 | Amortyx and OpenCodifier are described as integrations but lack native, live adapters. | P1 | Either implement and exercise opt-in adapter contracts with real success/abstain/failure paths, or narrow product claims to design references. | active; explicitly documented as contracts/references only; no native service adapter verified |
| QA-10 | Benchmark is a single-reviewer rubric audit without blind execution fixtures. | P2 | At least one deterministic fixture per advertised core workflow is executed blind, reviewed independently, and raw artifacts retained. | todo |
| QA-11 | Repository setup evidence is dated and does not record new security settings or live external runs. | P2 | Setup and integration docs link to dated authoritative receipts and distinguish configuration from execution. | active; settings and CI evidence updated; GitForge remains blocked on local authentication |

## Phases

1. **Security and candidate integrity:** finish QA-01/02; preserve PR protections and do not bypass review.
2. **Deterministic repository gates:** QA-03/04/05, run locally and in GitHub Actions; mirror supported checks in `.gitforce.yml`.
3. **Web accessibility evidence:** QA-06 for every current website route/state; fix confirmed issues and retain manual limitations.
4. **Integration qualification:** QA-07/08/09 using real configured services only. No fake response may be reported as a live receipt.
5. **Benchmark and maintenance:** QA-10/11, update documentation and rerun all applicable gates at the final SHA.

## External research

- GitHub Dependabot REST API documents separate endpoints to enable vulnerability alerts and automated security fixes; the authenticated user needs repository admin access: <https://docs.github.com/en/rest/repos/repos>.
- GitHub lists `uv` as a supported Dependabot ecosystem, so this repository can track `uv.lock` and `.github/workflows` directly: <https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference>.
- W3C WCAG 2.2 requires A, AA, and AAA criteria for an AAA claim, and cautions that AAA is not achievable for all content; conformance testing combines automated checks with human evaluation: <https://www.w3.org/TR/WCAG22/> and <https://www.w3.org/WAI/WCAG22/Understanding/conformance>.
- Mutmut documents Python 3.12 support and `pyproject.toml` configuration for source and test selection: <https://github.com/boxed/mutmut> and <https://mutmut.readthedocs.io/en/latest/>.
- Lychee supports Markdown and HTML link checks and provides a GitHub Action; use pinned tooling and inspect failures before adding narrow exceptions: <https://github.com/lycheeverse/lychee>.

## Completion receipts

Append dated checkpoint receipts here. Each receipt must name the exact commit, command/API operation, observed result, and limitations. A configuration or local mock is not a live integration result.

### 2026-12-02 working-tree checkpoint (before candidate commit)

- Python tests: `uv run coverage run -m unittest discover -s tests -v` — **46 passed**; `uv run coverage report --fail-under=99` — **100% combined statement/branch coverage** (202 executable statements, 0 missed; 84 branches, 0 partial). Ruff format/lint, mypy, Behave (3 scenarios/10 steps), byte-compilation, skill catalog validation, and `uv lock --check` passed. Standard `__main__` entrypoint guards are excluded from the coverage denominator; each CLI's exercised `main()` behavior is covered.
- Mutation testing: `uv run mutmut run && uv run mutmut export-cicd-stats` — fresh dependency-triggered report at `3fac3b6` **475 killed / 152 survived / 627 total (75.76%); 0 timeouts, no-tests, skipped, suspicious, or segfault cases**. No mutation-score gate is set while survivors remain unclassified. Raw summary: [`mutmut-post-refinement-2026-12-02`](../../benchmarks/runs/mutmut-post-refinement.json).
- Accessibility: axe-core 4.13.0 reported zero violations/incomplete items at 320 px and 1280×900. HTML_CodeSniffer 2.6.0 reported zero errors, two reviewed warnings, and 49 manual notices at 320 px. The skip-link focus defect was reproduced and fixed. The complete manual review remains open; see [`ACCESSIBILITY_AUDIT_2026-12-02.md`](ACCESSIBILITY_AUDIT_2026-12-02.md).
- Aegis: `aegis 0.6.6`; `scripts/aegis_scan.sh . .astack/aegis-report.json` exited **3**. The initial review changed incidental prose that matched five high/medium rules. Latest scan: **1,532 findings (1,483 low, 49 informational; zero high/medium)**. All 99 PII-category matches and 542 of 555 magic-number matches map to `uv.lock` heuristics; 542 of 746 long-line matches also map to the lockfile. Remaining findings include intended CLI output, documentation notices, and local endpoint examples. Raw report stays in the ignored `.astack/` directory because it is noisy and may carry matched content.
- GitForge: local API and scheduler health endpoints returned HTTP 200; `/api/pipelines` returned HTTP 401, and `gitforge auth --status` reports no active session. No pipeline was submitted and no live GitForge result is claimed.
- Benchmark scorer: `uv run python scripts/run_benchmarks.py --results benchmarks/runs/improved-v0.2.json` reproduced the recorded rubric result **8/8 cases, 33/33 checks**. This is reviewer-scored instruction coverage, not blind agent execution performance.
- GitHub CI: push run `46955195826` and PR run `46955210698` passed at `17f85ca` for Python 3.12, Python 3.13, and documentation links. CodeQL analysis jobs for Python and Actions also passed. The separate Advanced Security `CodeQL` check still reported `queued` when checked; code-scanning alert enumeration returned zero.
- Repository settings: authenticated GitHub REST `PUT` operations enabled vulnerability alerts and automated security fixes; alert enumeration returned zero. Ruleset `Safeguards` (`28425965`) was updated and read back with required contexts `python (3.12)`, `python (3.13)`, and `documentation links`; the CodeQL scanning rule and all other existing protections were preserved.

### 2026-12-02 mutation-refinement checkpoint (`afe5a8e`)

- Added regression tests for valid-shape documents with an unsupported benchmark schema, frontmatter parsing after malformed lines, link validation continuing after external links, evidence counts across multiple/missing benchmark cases, and empty adapter IDs even when explicitly selected. These closed three surviving behavioral mutants.
- Local verification at `afe5a8e`: 49 unittest cases passed; statement and branch coverage both **100%** (202 statements, 84 branches); Ruff lint/format, strict mypy, Behave (3 scenarios/10 steps), skill catalog validation, lock check, and Python byte compilation passed.
- Mutation evidence: `mutmut 3.8.1`, **480 killed / 147 survived / 627 total (76.56%)**, zero timeouts/no-tests/skipped/suspicious/segfault. AST comparison classified 105 survivors as constant-only variants (diagnostics, equivalent encoding/default values, and output formatting); 42 behavior-sensitive survivors remain under review. No mutation threshold is configured. Receipt: [`mutmut-post-refinement`](../../benchmarks/runs/mutmut-post-refinement.json).
- GitHub Actions for the candidate commit are still running at the time of this checkpoint: Python 3.12, Python 3.13, documentation links, and Python/Actions CodeQL analysis. PR #1 remains a draft. Do not treat this checkpoint as final CI success.
