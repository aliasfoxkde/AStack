# Website accessibility audit — 2026-12-02

**Surface:** `website/index.html`, static landing page, desktop and 320 CSS-pixel viewport
**Target:** WCAG 2.2 AAA; this record is not a conformance claim.
**Browser:** Chromium Headless 155.0.8059.39 via the local Playwright CLI harness
**Analyzers:** axe-core 4.13.0 and HTML_CodeSniffer 2.6.0 (WCAG2AAA ruleset)

## Automated results

| Tool / viewport | Errors or violations | Incomplete / manual review | Result |
|---|---:|---:|---|
| axe-core, 320 px | 0 | 0 | No detected violations for selected WCAG 2.0/2.1/2.2 A, AA, AAA and best-practice tags |
| axe-core, 1280 × 900 | 0 | 0 | Same rule selection; no detected violations |
| HTML_CodeSniffer, 320 px | 0 errors, 2 warnings, 49 notices | Notices are manual prompts | Both warnings reviewed below |

HTML_CodeSniffer 2.6.0 predates WCAG 2.2 and its ruleset is not proof of complete WCAG 2.2 coverage. Neither analyzer can establish AAA conformance on its own.

### Reviewed HTML_CodeSniffer warnings

1. Contrast warning on the absolutely positioned skip link: the tool cannot infer the background behind the link. The focused link explicitly uses `#101722` on `#ffd071`; relative luminance calculation gives **12.43:1**, above the AAA 7:1 text contrast threshold. The warning remains a manual-review limitation for the unfocused/transformed state.
2. H48 list-structure warning on `.actions`: the block contains two standalone calls to action, not a navigation landmark or a related set of navigation links. The current content does not warrant list semantics. Reassess if the links or block purpose change.

## Interaction checks

- At 320 CSS px, the rendered document width was 320 px; no horizontal overflow was observed.
- Keyboard activation of “Skip to content” initially changed the URL fragment but left focus on `body`. Adding `tabindex="-1"` to the main landmark fixed this. A cache-busted retest confirmed `location.hash === "#main"` and `document.activeElement.id === "main"`; the main landmark displayed focus-visible styling.
- Link focus styling is defined in `website/styles.css` and is visible on keyboard navigation.

## Not yet verified

- Screen-reader journeys on representative browser/AT combinations.
- 200% and 400% zoom, text resize and text-spacing overrides, portrait/landscape behavior, Windows forced-colors, and reduced-motion behavior.
- Full keyboard review of every link and browser/platform combination.
- Human review by people with disabilities and criterion-by-criterion review of all applicable AAA criteria.
- Automated accessibility CI. The local standalone Node browser setup hung during axe execution while the Playwright CLI harness completed the scans. A CI job is therefore deferred until a reproducible runner is proven; no passing check is implied.

## Disposition

One confirmed focus defect was fixed in `website/index.html`. Scanner findings were reviewed and the measured contrast was recorded above. Keep the remaining manual checks open; do not describe this page as WCAG 2.2 AAA conformant based on this audit.

References: [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [W3C conformance guidance](https://www.w3.org/WAI/WCAG22/Understanding/conformance).
