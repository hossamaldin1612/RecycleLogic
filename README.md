<p align="center"><img src="assets/logo-green.png" width="88" alt="RecycleLogic logo"></p>

<h1 align="center">RecycleLogic</h1>
<p align="center"><strong>Better sorting starts with understanding.</strong><br>Waste-sorting guidance and rule-based learning for Al Dhafra.</p>
<p align="center">Tatweer Hackathon Edition 2 · Environment Track · V14<br>Hossam Eldin Alaswad · Individual submission · 19 December 2026</p>
<p align="center"><strong><a href="https://hossamaldin1612.github.io/RecycleLogic/">Launch the working MVP</a></strong> · <a href="RecycleLogic_Project_Report_Final.pdf">Project Report</a> · <a href="RecycleLogic_Pitch_Deck.pdf">Pitch Deck</a> · <a href="RecycleLogic_User_Testing_and_Iterative_Development.pdf">User Testing</a> · <a href="RecycleLogic_Local_Partnership_Evidence.pdf">Local Evidence</a></p>

| 79 defined scenarios | 8 distinct user testers | 3,149 technical session checks |
| :---: | :---: | :---: |
| Action-first guidance | 6 family members + 2 friends | 316 additional display checks |

---

> **For judges:** [JUDGES.md — working MVP evidence, data-flow diagram, technical notes, reproducible tests, novelty and live/reference-data disclosure](JUDGES.md).

## Quick start — try the MVP in about one minute

Open the [live demo](https://hossamaldin1612.github.io/RecycleLogic/). No installation or sign-in is required. Use English for the examples below; the same workflows are available in Arabic.

1. **Smart Sorting:** select a PET water bottle, an aluminium can and a banana peel (use the search box if needed). Read the grouped destinations and the prominent What to do action; expand sources for the reasoning.
2. **Change the condition:** on the water bottle, select **Contains liquid**. Its result changes from the green recycling bin to preparation guidance. Select **Empty and dry** to reverse the change.
3. **Explore Rules:** open the second tab and select the **All packaging** quick rule. The proposed destination is the green recycling bin. Inspect the exceptions and expand **Examples that match the rule**. The detailed sections show 12 supporting scenarios, 2 known exceptions and 19 unconfirmed/advisory scenarios; the headline counts group similar variants into types.
4. **Inspect the correction:** scroll to **Rule repair — A more precise rule**. The suggested refinement retains 12/12 known supporting scenarios and excludes both known exceptions within the catalog. This demonstrates why testing a sorting assumption is more informative than simply looking up a material.

Optional: switch to Arabic or dark mode using the header controls. Current local signs and operator instructions always take priority over the reference guidance.

## Problem and local fit

Waste disposal decisions depend on material, condition, contamination and local service rules. An Abu Dhabi Emirate study of 950 residents reported that 36.9% did not know which materials could be recycled and 13.9% did not know how to recycle. These figures are emirate-wide, not Al Dhafra-only statistics ([study](https://doi.org/10.1080/23251042.2026.2721636)).

On 19 December 2026, Liwa Adventure Tours & Safari L.L.C. reported firsthand observations of discarded plastic bottles, food packaging and other waste in the desert, especially following Liwa Festival. It expressed willingness to support RecycleLogic and explore collaboration. This directly establishes a relevant local concern and a potential channel for responsible-disposal education, not an implemented field partnership or proof that sorting errors cause littering. Under the final-day partnership clarification, this correspondence alone is not claimed as qualifying partnership proof.

RecycleLogic is designed for residents, campers and visitors, complementing existing collection infrastructure by addressing the knowledge and decision-making part of responsible disposal.

## Working MVP

| 68 selectable objects | 79 defined scenarios | 11 reversible condition controls |
|---|---|---|
| 27 sourced practical actions for unresolved cases | Arabic and English | Light and dark themes |

### Smart Sorting

Select illustrated waste items, change their actual condition, and receive grouped recommendations with reasons, preparation steps, safety guidance, comparisons and source details. V14 supplies 11 preparation actions, 11 conditional alternative collection options and 5 conditional residual-waste fallbacks for previously unresolved scenarios.

![Smart Sorting after the V14 action-first refinement](tests/action-first-desktop.png)

### Explore Rules — the distinctive contribution

Test a sorting hypothesis instead of merely looking up an item. The engine separates supporting cases, known counterexamples, unconfirmed/advisory cases and missing attributes, then proposes a narrower rule where supported by the catalog.

For the example **all packaging belongs in the green bin**, the defined catalog contains 12 supporting scenarios, 2 known counterexamples and 19 unconfirmed/advisory scenarios. A bounded repair retains all 12 known supporting scenarios and removes both known counterexamples from the repaired subset. This is a catalog-scoped result, not a universal or officially verified recycling rule.

![Explore Rules screenshot from V14](tests/v14-rule.png)

The combination of user-selectable rule testing, explicit uncertainty and auditable repair was not documented in the five reviewed competitor descriptions. This is a scoped comparison, not a global-first claim. See the report and [source register](SOURCES.md).

## Evidence from real users

Eight distinct users participated (six family members and two friends); two tested the working core and returned after improvements. Tester 1's initial difficulty led to clearer onboarding and help; Tester 2's suggestion led to dark mode. Both returning participants reported benefits from the changes. All six additional participants reported learning something new and reconsidering a prior assumption. The two friends valued clear navigation, rule exceptions, reversible conditions and practical preparation guidance. Their feedback identified shorter evidence, clearer mobile comparisons, quick condition filters and more prominent first actions as priorities.

**Final-day action-first refinement:** in response to feedback from Testers 2, 4 and 5, all 79 scenarios now display the next step immediately after the item name, with relevant service links and contact information visible before the explanation. Mobile cards use the full available width for the recommendation. Source details remain expandable. This presentation update was technically tested. The two friends supplied additional feedback, but no targeted before/after validation of Action First or measured learning gain is claimed.

These are qualitative, self-reported outcomes from a small convenience sample, not a controlled learning study or representative Al Dhafra survey. [Full user testing evidence](RecycleLogic_User_Testing_and_Iterative_Development.pdf).

## Changes since Milestone 3

| Working core / archived V6 | Final MVP V14 |
|---|---|
| 39 scenarios | 79 scenarios, 68 selectable objects |
| Initial difficulty with navigation | Three-step guide, help and clearer navigation |
| Dark mode requested | Bilingual light/dark interface |
| Limited action coverage | 27 separately sourced practical actions |
| 2 family testers | 8 total (6 family, 2 friends), including 2 returning testers |
| No documented local response | Written local insights and expression of support |

The archived V6+ packaging repair retained 4 of 12 known positives; V14 retains 12 of 12 in the worked example. This is a technical comparison, not a human learning outcome. Earlier versions and test records remain in the repository.

## Technical implementation and verification

Static, client-side application; no account, backend or paid API required. `data.js` holds the defined scenarios and source-scoped route labels; `engine.js` performs three-valued evaluation, comparisons and bounded repair; `app.js`, `art.js` and `style.css` implement the bilingual interface. `build.py` generates the self-contained `index.html` with embedded artwork and logo. Optional external fonts have offline fallbacks. Exported sessions are local snapshots, not telemetry.

The current test record includes 12 passing engine groups, 432 audit partition checks, 92 repair candidates, 3,149 singleton/pair sessions and 54 bilingual checks across the 27 modified cases, plus 316 Action First display checks. Browser checks use Chromium and include condition changes, undo, responsive layouts and JSON export. These are coverage counts, not environmental accuracy percentages.

### Run or rebuild locally

Open `index.html` in a browser (or serve the folder using a local HTTP server). To regenerate after editing source files:

```sh
python build.py
node tests/refined.test.js
node tests/language-review.test.js
```

Optional browser tests (Python Playwright and Chromium required; scripts expect `/usr/bin/chromium`):

```sh
python tests/v14_actions.py
python tests/v14_regression.py
python tests/v14_workflows.py
python tests/action_first.py
```

See [TESTING.md](TESTING.md) for detailed records. Archived tests and screenshots describe earlier revisions and are retained for provenance.

## Feasibility and expected impact

A proposed four-week Liwa pilot would verify local routes with the operator, establish baseline contamination and litter observations, distribute approved bilingual QR signs through a willing host, and repeat equivalent observations. Existing static hosting requires no incremental paid API; printing ten signs is provisionally estimated at AED 50–150, excluding unpriced staff, approvals, maintenance and audit costs. Neither a pilot nor cost or environmental savings has yet been measured. Details are in the project report.

## Evidence and reference files

| File | Purpose |
|---|---|
| [Judges’ guide](JUDGES.md) | Working MVP proof, data flow, technical notes, novelty and live/reference-data disclosure |
| [Final Project Report](RecycleLogic_Project_Report_Final.pdf) | Problem, innovation, implementation, evaluation and feasibility |
| [User Testing & Iterative Development](RecycleLogic_User_Testing_and_Iterative_Development.pdf) | Anonymized feedback, changes and retesting |
| [Local consultation evidence](RecycleLogic_Local_Partnership_Evidence.pdf) | Local insights and written expression of support; not claimed as qualifying partnership proof by itself |
| [SOURCES.md](SOURCES.md) | Annotated source register and V14 case-to-source index |
| [TESTING.md](TESTING.md) / [tests](tests/) | Technical tests and records |
| [ACTION-REVIEW.json](ACTION-REVIEW.json) | All 27 practical actions with source IDs |
| [scenario-audit.json](scenario-audit.json) / [verified-candidates.json](verified-candidates.json) | Catalog review and routing evidence |
| [EVIDENCE.md](EVIDENCE.md) | Earlier desk-research evidence map |
| [Pitch Deck](RecycleLogic_Pitch_Deck.pdf) | Six-slide overview of the project |
| [AI Tools Disclosure](AI_TOOLS_DISCLOSURE.md) | AI assistance and participant responsibilities |
| [MIT License](LICENSE) | Open-source code license |
| [QR Code](RecycleLogic_QR_Code.png) | Scan to open the live MVP |

## Scope and limitations

RecycleLogic is an independent educational decision-support prototype, not an official Tadweer product or live collection-point directory. Its primary public-bin reference is published 2023 guidance. Current signs and operator instructions take priority. Private-provider options and comparative international guidance do not prove Al Dhafra acceptance; uncertainty is not rejection, and practical fallback actions remain separate from rule truth labels. No physical-device/browser matrix, current point-level acceptance survey, representative learning trial or measured environmental impact is claimed. Human testing is documented separately from the earlier technical records. The local stakeholder has expressed support; no deployed pilot is claimed.

For current Tadweer service details, the November 2026 announcement publishes **800 555** ([official source](https://www.tadweer.ae/media/al-dhafra-mobilisation-awareness-campaign-tajmeee-waste-collection)).

## Development history

The detailed revision notes below are preserved from the V14 candidate README; references to then-pending publication or testing describe those historical stages, not the final submission status.

<details>
<summary>Archived development notes (V14 candidate README)</summary>

### RecycleLogic — V14 actionable sorting candidate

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

</details>
