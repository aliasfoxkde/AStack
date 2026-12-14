# AStack Follow-up Audit — 2026-12-13

## Summary

AStack has a passing portable quality-gate baseline and active GitHub safeguards. The remaining work is primarily evidence and release hygiene: the latest codebase-review skill/audit is not on `main`, the published wiki does not include that skill, benchmark scores measure instruction coverage rather than model execution, and several integration/accessibility receipts are dated or explicitly unverified.

This is a bounded repository and delivery audit, not a new exhaustive source review. Do not interpret the external-repository findings in the [cross-CLI audit](CROSS_CLI_SKILL_AND_CODE_QUALITY_AUDIT_2026-12-05.md) as freshly reproduced.

## Scope and evidence

- Current checkout: `audit/cross-cli-codebase-review-2026-12-12` at `e6dd4827138965029020a94a6ccdc6f03d8299a6`.
- Current `origin/main` after merging PR #9: `5750b620f6fe1d44060616bc5991fc2b6a3129aa`. The audit branch has not yet incorporated this commit and has no pull request.
- The audit branch's GitHub Quality gates run passed (`48963773842`). The post-PR-#9 `main` Quality gates, CodeQL, Pages, and Dependency Graph runs passed (`49219475033`, `49219473257`, `49219475021`, and `49219482351`).
- On the audit branch, `python3 scripts/validate_skill_catalog.py` passed for 13 skills and `python3 scripts/validate_markdown_links.py` passed for 69 files.
- PR #9 (mutmut 3.10.0) is merged. No open pull requests remained at the end of this audit.
- The live GitHub Wiki Skills page and repository source list the three GitHub skills, but omit `codebase-review`. The wiki remote HEAD observed was `1e2a8aca3caacb68618b36b4b256388d752855e4`; the old local publisher checkout under `.git/wiki-publish` still points at the former `GauntletQA.wiki.git` URL and its last commit is dated 2026-11-30. Verify ownership before reusing or removing that checkout.
- The host was busy with concurrent Rust/Cargo and agent processes (load averages were approximately 6.8/13.0/10.8). No full local test, mutation, or scanner sweep was started. The passing CI receipts above are the current broad test evidence.

## Findings

| ID | Priority | Finding and evidence | Acceptance condition |
|---|---|---|---|
| A-01 | P1 | The audit branch contains the new `skills/codebase-review/` skill and cross-CLI audit, but it is not in `main` and has no PR. `main` is now at `5750b62`; the branch is based on `dfc150d`. | Update the branch to current `main`, review the complete diff, open a PR, and merge only after required checks pass. The skill and its audit link are discoverable from `main`. |
| A-02 | P1 | The Wiki is behind the repository catalog: it has 12 entries and omits `codebase-review`; the source under `wiki/` also omits it. The local publisher checkout points to the old repository name. | Sync all wiki source pages from the merged repository, publish to `AStack.wiki.git`, verify the Wiki head and Skills page, and record the published commit. |
| A-03 | P1 | The 8/8 benchmark result is explicitly a single-reviewer audit of written skill instructions, not observed agent task execution. It has no isolated fixtures or independent scorer. | Run each benchmark against pinned fixtures and configured agents with hidden rubrics; retain transcripts, tool versions, repeated scores, evaluator disagreements, and incomplete evidence. Keep the current result labeled as a documentation-coverage baseline. |
| A-04 | P1 | Integration claims remain bounded: GitForge has no recorded live pipeline run and the last auth attempt is dated 2026-12-02; Aegis has a dated local scan receipt that exited 3 with low/informational findings; Amortyx, OpenCodifier, Atheon, and third-party skill adapters remain unverified. | For each integration, record a successful permitted path and a relevant failure/abstention path, version/configuration, artifacts, permissions, and fallback. For GitForge, run on its configured Fedora runner; do not move runner/container work onto this I/O-heavy workstation. |
| A-05 | P1 | The website's WCAG 2.2 AAA audit is dated 2026-12-02 and explicitly leaves human assistive-technology and criterion-by-criterion review open. Automated zero findings are not an AAA conformance claim. | Re-run current automated checks and complete keyboard, zoom/reflow, assistive-technology, and applicable-criterion review; record page/state, criterion, result, exception, and reviewer. |
| A-06 | P1 | The retained mutation baseline uses mutmut 3.8.1 and reports 147 survivors, including 42 behavior-sensitive survivors still under review. Main has since upgraded mutmut to 3.10.0. | Capture a new versioned run on the current commit, review survivors by behavior, classify equivalent/diagnostic cases with reasons, and retain killed/survived/timeout/excluded denominators. Do not set a score gate until triage is complete. |
| A-07 | P2 | Cross-client evidence proves skill path visibility/listing in selected clients, not actual positive and near-miss activation across every configured CLI. The earlier audit states this limitation. | Maintain a client/version matrix and run positive, near-miss, and invocation probes for each supported runtime; label unsupported or unavailable clients explicitly. |
| A-08 | P2 | The external findings in the 2026-12-05 audit came from targeted reviews of dirty backend-fixed and oh-my-pi worktrees. They were not changed here and their baselines may have moved. | Before implementation, establish clean/current revisions and revalidate each finding. Fix the MCP nonzero-exit correctness issue first if reproduced; then address the dead guard and helper duplication; treat the large session and export-surface items as design investigations. |

## Prioritized task plan

| Task | Depends on | Owner area | Completion evidence | Status |
|---|---|---|---|---|
| T-01: Update and submit the codebase-review/audit branch against current `main`. | None | AStack maintainers | Reviewed PR diff; required GitHub checks green; skill/catalog links resolve. | Pending |
| T-02: Publish the current wiki from repository source, including `codebase-review`; retire or correct the stale publisher remote after confirming no active user depends on it. | T-01 merged | Docs maintainer | Wiki commit SHA and live Skills page check recorded. | Pending |
| T-03: Refresh the mutation baseline with mutmut 3.10.0 and classify surviving behavior-sensitive mutants. | Main baseline current; runner capacity available | QA maintainer | Versioned raw report, denominator, classifications, and focused regression tests. | Pending |
| T-04: Complete the website accessibility reassessment. | Current deployed website revision | Web/accessibility reviewer | Updated dated audit, automated artifacts, manual criterion matrix, and unresolved items. | Pending |
| T-05: Execute one bounded GitForge pipeline on the configured Fedora runner and exercise failure propagation. | Runner/auth owner available | CI/integration owner | Job IDs, artifacts, resource limits, successful and failure-path receipts. | Pending |
| T-06: Build execution-based benchmark fixtures and cross-CLI activation probes. | T-01 merged; fixtures and evaluator protocol agreed | Benchmark/skill maintainers | Reproducible runs, raw evidence, repeatability and reviewer agreement results. | Pending |
| T-07: Revalidate external backend-fixed and oh-my-pi findings on clean current baselines, then create atomic remediation tasks only for reproduced findings. | Target owners provide clean baselines | Respective repository maintainers | Current SHAs, reproductions, regression tests, and verified fixes or closed findings. | Pending |

Run expensive local work only after checking host pressure and active jobs. Prefer the remote runner for mutation and integration work where configured; record a pressure-gated deferral as pending, not complete.

## Validation and limits

Markdown links and the 13-skill catalog passed on the audit branch. GitHub CI passed for the audit branch and for current `main` after PR #9. No local full-suite, mutation, fresh Aegis scan, live GitForge run, browser audit, or cross-client invocation run was performed in this pass because the host had concurrent high-I/O workloads and existing CI evidence was available. The remote Wiki source was checked for its head and Skills content, but a complete page-by-page content comparison was not performed.
