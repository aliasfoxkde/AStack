# Skill Design: Source Synthesis

First reviewed 2026-12-02 to shape the repository documentation, baseline audit, and memory curation skills. Expanded on 2026-12-04 for the AStack rename and extracted stack skills; see [the system skill audit](SYSTEM_SKILL_AUDIT_2026-12-04.md).

## Evidence reviewed

- **Platform-Architecture:** the supplied “Platform-Wide Repository Hygiene, Documentation Standardization & Architecture Quality Initiative” handoff and its local companion standards, memory, task ledger, and repository-hygiene skill. The source checkout contained uncommitted work; these are reviewed design inputs, not asserted as merged or fleet-wide policy.
- **Session history:** the available persistent memory database had no relevant durable repository-hygiene entry. Its indexed path hints led to an Amortyx hill-climb receipt dated 2026-11-24. That receipt verified an operator-facing contract against code, preserved a failing regression test before the wording fix and passing evidence afterward, and stated adjacent behavior that was not changed or claimed. The private worktree/transcript itself is not copied here.
- **GitForge:** `docs/TESTING_STRATEGY.md` defines test boundaries and exact required gates; it cautions against calling an in-process boundary an end-to-end test and requires timeouts and cleanup for long-running tests.
- **backend-fixed:** `docs/development/OPERATIONAL_TRAPS.md` consolidates recurring session failures into versioned operational guidance and requires bounded scans and resource checks before costly work.
- **GauntletQA (now AStack):** integration and QA docs distinguish optional adapters, fake-scanner contract tests, and unverified live service paths.

## Reusable decisions

1. **Adapt structure to purpose.** Keep root README and ecosystem-required files; a documentation taxonomy is a menu, not a quota. Preserve specialized directories and inspect consumers before moves.
2. **Map authority.** Keep current state, plans, task state, decisions, and dated receipts distinct. A receipt proves only its observed revision, time, and boundary.
3. **Prefer evidence over completeness language.** Record denominator, exact check, commit, artifacts, and limitations. Unknown access or unavailable services remain unverified.
4. **Separate finding classes.** Objective failures, documentation clarity, architecture candidates, and subjective preferences need different dispositions. A scanner is report evidence, not a judgment of prose or architecture.
5. **Use one durable ledger and small receipts.** Keep tasks resumable with dependencies, acceptance, owner, status, and follow-up. Do not duplicate work trackers or session history.
6. **Hill-climb on a measured failure.** The Amortyx receipt provided a concrete pattern: verify the contract at its owner, demonstrate regression before the fix, rerun afterward, and state what remains untested.
7. **Preflight cost and preserve boundaries.** Before broad scans or builds, inspect resource pressure and active jobs. Use the owning repo's gates; do not confuse GitHub Actions configuration with a completed run or a fake integration with live support.
8. **Keep actions authorized and scoped.** A broad baseline goal does not authorize unrelated destructive cleanup, protected-branch bypass, release, or deployment. Keep all in-scope findings fixed or explicitly tracked as blocked/deferred.

The companion skills implement these decisions as conditional workflows rather than always-loaded policy. They do not copy raw transcripts, private paths, credentials, or the source repositories' local rules.
