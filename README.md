# RecycleLogic — V14 actionable sorting candidate

A two-workflow static website: Smart Sorting and Explore Rules. Download/open `index.html` directly; no server needed. External fonts are optional; fallback fonts work offline. To edit, use data.js, engine.js, app.js, art.js and style.css, then `python build.py` to regenerate the self-contained page. Publish the root index.html to the existing GitHub Pages repository only after review.

## Scope and changes
68 selectable objects / 79 defined scenarios, 11 reversible state controls. 13 additions desk-reviewed in `verified-candidates.json`, with source URLs and boundaries. No point-level acceptance verified. Advisory handling and collection requests remain outside ordinary-bin rule truth labels. Safety banner for hot, pressurised, battery and paint items. Explicit distinction between uncertainty and rejection. Per-item reasons, next steps where available, and expandable evidence. Improved original illustrations and distinct new vector artwork; existing art not fully redesigned. Search aliases, undo, short skippable inline guide, saved language/theme. No separate library, quiz, map or account.

Basket ranking prioritises pairs from the selection, uses a combination of feature matches and manually specified evidence-grounded relationships, and deduplicates by lesson within the current result. New advisory contrasts cover bulky exclusions, pressurised containers and garden vs food waste. Rule repair evaluates bounded added conditions and disjunctions of dry categories; it accounts separately for retained, excluded, uncertain and remaining exceptions. The best packaging example retains 12/12 known positives versus 4/12 in V6+, within the catalog only. Not a guarantee of local acceptance or generalization. The composite repair is displayed with its audit; it is not an editable general logical expression builder.

## Limitations
Current sources are a desk-reviewed archive; live collection acceptance remains unverified. No actual human learning study or measured environmental impact. No automatic organic-bin selection, component routing or general typo correction; no cross-selection memory for lessons. The guide is a short contextual walkthrough, not yet a highlighted interactive tutorial. Some object drawings share templates, and source text and Arabic require human editorial review. No claim of new field research this turn. This is a local candidate, not published to GitHub.

## Tests
`node baseline/tests/engine.test.js` (archived V6 baseline); `node tests/refined.test.js` (current engine); `python tests/v14_actions.py` and `python tests/v14_regression.py` (Chromium with Playwright; requires `/usr/bin/chromium`). Older V6+ tests and screenshots retained for provenance, not applicable to the updated object counts/controls. New tests results and screenshots in tests/. External fonts deliberately blocked in browser test. No Safari or Firefox verification. See TESTING.md.

UI refinement: selected objects retain both condition choices in the picker as well as the sorting result. Switch in either place without deselecting or re-adding. Both navigation tabs sit within the green header; on narrow screens they form a second row. No scientific data or engine changes in this revision.

Header refinement: tabs sit next to the logo; header order stays fixed when language changes, and active tab colors follow the selected theme.

Desktop sorting uses two independently scrolling panels sized to the available viewport. Search, filters and expansion controls remain outside the scrolling item grid. Result headings remain visible while browsing results. Mobile uses natural document scrolling.

### V9 — bilingual copy review
Revised visible Arabic and English copy in both tools, the three-step guide, object names, condition labels, collection and safety explanations, comparisons and rule-correction results. Arabic uses simple Modern Standard Arabic; colloquial search aliases remain available. No changes to item routes, rule predicates or source URLs. This is an editorial review, not a new scientific validation.

### V10 — product copy
Clear bilingual introduction to both workflows, shorter navigation and action labels, consistent onboarding and a more helpful empty state. No changes to data, illustrations, routing or logic.

### V11 copy update
Only the sorting hero title and subtitle were changed in both languages. The data, engine, artwork and stylesheet are unchanged.

### V12 — final technical and evidence review
- Corrected exported session version and comparison selection. The export is a local snapshot, not telemetry.
- Expanded bilingual source links and distinguished research evidence from project outcomes. Added the published 800 555 service contact to relevant item details.
- Clarified the audit label for advisory routes and reinforced safety guidance for battery-containing electronics.
- No changes to route labels, rule engine, item counts, layout, branding or colour palette. The logo is pending.
- See `EVIDENCE.md` for a compact evidence map and `tests/v12-*` for current results. Human testing and publication are separate steps.

### V13 — participant branding
- Added the participant-designed two-arrow mark, in exact ivory and green brand colours, to the header and favicon. Original shape retained; transparent margin trimmed. PNG assets in `assets/`; build embeds header and favicon inline so the HTML remains self-contained.
- Session export identifies V13. No changes to data, routing, workflow or engine.

### V14 — actionable sorting guidance
All 27 previously unresolved public-bin cases have a separately sourced bilingual action: 11 preparation cases, 11 alternative collection options and 5 conditional general-waste fallbacks. The 79 scenarios and 68 selectable objects are retained. `ACTION-REVIEW.json` contains each action, source IDs and scope. The published public-bin labels, predicates, and rule repair are unchanged: options and fallback recommendations do not become verified rule labels. Collection-map links are external and not a live integration; provider and point-level eligibility must be confirmed. International and Dubai-specific guidance supports preparation and fallback reasoning only, not Al Dhafra acceptance.
