# Test record — refined candidate
- V6 baseline: 17 groups, 432 partition checks (archived baseline, not current).
- Current: 12 groups, 432 rule partition checks on 79 scenarios, 92 repair candidates checked, 3,149 valid singleton/pair sessions (2,849 with at least one explanation), including advisory comparisons. Coverage is not a learning outcome.
- Chromium: guide and replay, decision reasons, reversible states, undo, gas and charcoal safety, 12/12 packaging repair, preserved selections, Arabic search aliases, RTL/dark at 320/390/768/1280 px, session export, no JS errors in tested flows. Fonts blocked. Narrow header overflow fixed and rerun.
- Remaining: human testing, actual device/font loading, accessibility review beyond basic checks, family holdout/generalization, full artwork review, current point verification. No claims of measured reduction in waste.

Visual revision: full forest-green header, visible panel/card shadows (light ivory halos in dark mode), generated HTML and source synchronized. Local Chromium tests passed; external fonts blocked.

Steel-blue accent revision: comparison panels, contextual guidance, guide, rule-repair border and keyboard focus; verified computed colors in both themes. No data or engine changes.

Navigation and condition-control revision: both condition options remain visible in the selected picker card and in its destination result, with focus preserved after changes. The two navigation tabs now sit in the green header. `python tests/persistent_controls.py` passed all 11 state groups in both directions using both control locations, selection persistence and 16 language/theme/width combinations (320, 390, 768, 1280 px). Existing 12 engine groups and Chromium workflow checks passed again. External fonts blocked; no live user/browser-device verification.

Header refinement: fixed left-to-right header layout in both languages (main content remains RTL in Arabic), tabs next to the brand on desktop and in a second row on mobile. Active dark tab uses charcoal fill, ivory text and steel-blue border. `python tests/header_layout.py` passed 32 checks across two tabs, two themes, two languages and four widths. All 12 engine test groups passed again. External fonts blocked during Chromium checks.

Independent sorting-column scrolling: `python tests/independent_scroll.py` passed 20 language/theme/viewport combinations with actual mouse-wheel and keyboard PageDown checks. Picker and result scroll positions are independent; search, filters, headings and Show all/fewer stay accessible. At widths up to 760px normal page scrolling remains. Engine 12 test groups and 32 header checks rerun successfully. External fonts blocked; actual mobile touch/device testing remains unverified.

### V9 bilingual copy regression
- `node tests/refined.test.js`: 12/12 groups, including 79 cases and 3,149 single/pair sessions.
- `node tests/language-review.test.js`: all 79 names and decision explanations, available actions in both languages, and unchanged machine-readable sorting metadata, state groups and predicate semantics against the saved V8 signature.
- `python tests/refined_browser.py`: passed Chromium flows including guide, reversible conditions, safety, rule repair, Arabic aliases, dark RTL, four widths and JSON export.
- Additional Chromium checks passed for Arabic guide, reversible picker controls, rule correction in both languages and no page overflow at 320, 390, 768 and 1280 px. No external font or human-language usability validation performed.

### V10 product copy checks
- Engine 12/12 and bilingual metadata checks passed unchanged. Chromium workflow passed, 32 header checks and 20 independent scroll combinations passed. No external font or human-language validation.

### V11 verification
See tests/v11-engine-results.txt and tests/v11-copy-results.txt. Previous screenshots are retained as historical records.

### V12 release candidate
- All 12 engine groups and language metadata regression passed again, unchanged routes and predicates.
- Chromium workflow, 32 header checks, 20 scroll checks and 88 condition changes passed; see `tests/v12-*-results.txt`.
- `python tests/v12_regression.py`: verified all 16 comparison snapshots for a selected basket, rule-view snapshot and cleared state, bilingual electronics safety and official contact links. The actual JSON download is tested in `refined_browser.py`; repeated export checks intercept the generated Blob to avoid browser download throttling. External fonts blocked. Physical-device testing and site-specific acceptance remain unverified.

### V13 branding candidate
- Re-ran 12 engine test groups, 32 responsive header checks, and regression checks including 16 comparison exports; all passed in Chromium with external fonts blocked.
- Confirmed the original participant logo loads with external requests blocked and the favicon is embedded as a data URI. Direct file:// navigation was blocked by the test environment; the browser checks used set_content. No changes to data or engine. Not tested on a physical phone or Safari.

### V14 actionable sorting candidate
- `node tests/refined.test.js` and `node tests/language-review.test.js` passed: 12 groups, 432 audit partitions, 92 repair candidates, 3,149 single/pair sessions, unchanged public-bin labels, attributes and predicates.
- `python tests/v14_actions.py`: all 27 previously unresolved cases tested individually in English/light desktop (1280 px) and Arabic/dark mobile viewport (390 px), 54 checks total. Each displays a specific action and supporting sources; alternative cases offer external links. No horizontal document overflow or JavaScript errors in tested paths.
- `python tests/v14_regression.py`: 16 comparison exports, rule snapshot, cleared state, electronics warnings and evidence links passed.
- `python tests/v14_workflows.py`: onboarding, selection, reversible state controls, undo, safety, rule repair, Arabic search, dark mode, four viewport widths and actual JSON download passed.
- Test reports are in `tests/v14-*-results.txt`. Prior scripts/reports are historical; their UI labels and version assertions may differ. No physical-device, individual-provider, field acceptance or human impact verification was performed.

### V14 action-first refinement — 19 December 2026
- Feedback from Testers 2, 4 and 5 requested more prominent next steps and contact information. The presentation now puts the full action before explanations; service links are visible and sources remain expandable. The mobile result cards give recommendations the full available card width.
- Data, route assignments, source records, rule engine, repair logic and exported session version are unchanged. Existing practical actions are preserved verbatim; previously implicit actions are expressed explicitly from the existing guidance.
- `python tests/action_first.py`: 316 scenario checks (79 scenarios in each of four English/Arabic, light/dark and viewport configurations), including action order, route group, source disclosure, required contact links and horizontal overflow. Also passed pointer-driven workflow, condition change, evidence disclosure and bilingual packaging repair.
- Re-ran engine and language tests, V14 action/workflow/export regression tests, 32 header checks and 20 scrolling combinations. See `tests/action-first-results.txt`. No external service, physical-device or Safari verification, or fresh user retest, was performed as part of these automated checks. Subsequent qualitative feedback from two friends is documented in the user testing PDF; no targeted before/after validation of Action First is claimed.
