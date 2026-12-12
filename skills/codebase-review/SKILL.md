---
name: codebase-review
description: Review or improve an existing codebase for correctness, architecture, simplification, and duplication. Use for evidence-based audits and bounded remediation; use repo-hygiene for repository structure and QA for verification-process design.
---

# Codebase Review

Find material defects and improvement opportunities in an existing codebase, prove each finding from the active tree, and leave a prioritized path to resolution. Treat review as an evidence exercise, not a search for a preferred architecture.

## Scope and evidence

1. Read repository instructions, current worktree status, the requested change or stated review scope, and the nearest tests and docs. Preserve existing edits. If no baseline or specification exists, state that review findings are observations and design risks, not confirmed spec violations.
2. Establish the commit or tree state under review. Explore from package boundaries and runtime entrypoints toward the relevant symbols. Use the repository's relationship/index tools when configured; use targeted search and reads for configuration, literals, generated files, and gaps in index coverage.
3. For every finding, record a stable identifier, severity, confidence, affected path and symbol, evidence, user or maintainer impact, and a concrete acceptance condition. Separate verified defects from improvement candidates and open questions. Do not report a concern as a defect without a reproducible path or a violated documented contract.
4. Check whether an existing shared utility, interface, policy, or skill already owns the behavior before proposing a new abstraction. Compare semantics and lifecycle, not just matching text. Keep intentional boundaries (standalone artifacts, protocol adapters, generated code, or independently deployed packages) unless evidence shows they cause a real defect.

## Review passes

Use only passes relevant to the scope:

- **Correctness and contract:** trace inputs, state transitions, errors, persistence, and externally visible output against docs, specs, and tests. Look for unreachable branches, inconsistent error/exit handling, stale assumptions, and missing negative cases.
- **Architecture:** identify responsibilities that change for different reasons, broad interfaces that expose unstable internals, dependency direction violations, and tests forced to assemble unrelated subsystems. Recommend a seam only when it keeps a cohesive responsibility together and improves a concrete consumer or test boundary. Prefer incremental extraction behind the existing public interface.
- **Simplification:** remove logic only when it is unreachable, redundant under the same conditions, or needlessly indirect. Preserve meaningful validation, error mapping, compatibility behavior, and security checks. Explain the invariant that makes removal safe.
- **Duplication:** verify that repeated code has the same behavior, ownership, and lifecycle. Prefer a canonical helper only if it covers the caller's edge cases and has the right dependency direction. Do not merge code solely because it looks alike; retain self-contained or independently versioned implementations when that is part of their contract.
- **Standards and specification:** compare against repository rules and the requested behavior separately. Cite the exact rule or requirement. Do not invent requirements or use generic style preferences as blocking findings.

## Prioritization and execution

1. Sort by user impact, likelihood, confidence, and repair cost. Mark security, data-loss, and correctness defects separately from maintainability investments.
2. Group findings into atomic work items with dependencies, owner area, measurable acceptance criteria, and focused verification. Identify architecture investigations that need consumer or runtime evidence before changing interfaces.
3. Fix only the authorized, high-confidence scope. For defects, reproduce the failure where practical, make the smallest coherent correction, add contract-level regression coverage when warranted, and run focused checks. Do not broaden a review into unrelated refactoring.
4. Re-review changed paths for regressions, policy compliance, and accidental edits. Report commands and actual results. Do not claim exhaustive review, runtime activation, or a passing check that was not observed.

## Report format

Include scope and baseline; findings with evidence and confidence; dispositions for non-findings or intentional duplication; a dependency-ordered remediation plan with acceptance checks; verification performed; and explicit limits. Link findings to paths and source rules so another agent can continue without repeating discovery.

## Source synthesis

This first-party workflow synthesizes reviewed practices from Anthropic's [code-simplifier agent](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md), Addy Osmani's [code-simplification skill](https://github.com/addyosmani/agent-skills/blob/main/skills/code-simplification/SKILL.md), Matt Pocock's [architecture](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) and [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) skills, and Lars Artmann's [deduplicate-code skill](https://github.com/LarsArtmann/SKILLS/blob/master/deduplicate-code/SKILL.md). It is an AStack-owned synthesis, not a copy of those instructions. Follow the consuming repository's policy and the configured runtime's permission controls.
