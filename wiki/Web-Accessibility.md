# Web Accessibility: WCAG 2.2 AAA

GauntletQA targets WCAG 2.2 AAA for web applications. WCAG defines success criteria at A, AA and AAA levels; some content cannot satisfy every AAA criterion. State applicable criteria, exceptions and unverified manual checks rather than claiming blanket conformance from a scanner score.

## Review procedure

1. Identify the relevant pages, flows, content types and criteria.
2. Run automated accessibility checks and fix detectable issues.
3. Test all controls with keyboard only, including focus order, visibility, traps, dialogs and recovery.
4. Check zoom, reflow, contrast, text spacing, target sizing and motion preferences as applicable.
5. Use representative assistive technology and human review. Automated tooling cannot prove all semantics, usability, or criterion conformance.
6. Record each finding with page/component, criterion, reproduction, severity, owner, and retest evidence.
7. Report criteria not applicable, blocked, or not manually reviewed; avoid claiming conformance beyond the evidence.

Treat accessibility as a user-facing acceptance dimension, not a late score optimization. See the [W3C WCAG 2.2 standard](https://www.w3.org/TR/WCAG22/) and the project [accessibility reference](https://github.com/aliasfoxkde/GauntletQA/blob/main/skills/gauntletqa/references/web-accessibility.md).

The current landing-page checks and manual-review boundaries are recorded in the [2026-12-02 audit](https://github.com/aliasfoxkde/GauntletQA/blob/cb35f6115c0fef4b3b41d9e74e4f4f37561b2410/docs/ACCESSIBILITY_AUDIT_2026-12-02.md).
