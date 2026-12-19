# RecycleLogic — Judges' guide and working MVP evidence

**Tatweer Hackathon Edition 2 · Environment Track · V14 (Action First) · 19 December 2026**  
**Individual submission:** Hossam Eldin Alaswad

**[Open the working MVP](https://hossamaldin1612.github.io/RecycleLogic/)** · [Project report](RecycleLogic_Project_Report_Final.pdf) · [Pitch deck](RecycleLogic_Pitch_Deck.pdf) · [User testing](RecycleLogic_User_Testing_and_Iterative_Development.pdf)

RecycleLogic is a functioning bilingual browser application for waste-sorting decisions and rule-based learning, designed around the needs of residents, campers and visitors in Al Dhafra. It requires no sign-in, backend or AI API. The guide below shows the running functionality, data structure, code, reproducible tests, novelty and limitations in one place.

## 1. See the working MVP in 60–90 seconds

1. Open the live MVP. In **Smart Sorting**, select a PET water bottle, an aluminium can and a banana peel. Search for items if needed. Inspect grouped results and the **What to do** action above the explanation.
2. On the water bottle, select **Contains liquid**. The recommendation changes to preparation guidance. Select **Empty and dry** to return to the original reference recommendation. Expand the evidence to see the source and scope.
3. Open **Explore Rules** and select **All packaging**. The proposed destination is the green recycling bin. Open the detailed matching examples, exceptions and unconfirmed/advisory cases. Scroll to **Rule repair — A more precise rule**.
4. Optional: switch to Arabic and dark mode, try Undo, or export the current session as JSON. These features operate in the running application.

![Smart Sorting — actual Action First interface](tests/action-first-desktop.png)

![Explore Rules — actual V14 rule audit and repair](tests/v14-rule.png)

The screenshots illustrate implemented functionality; the live demo is the primary proof. The 79 scenarios are defined examples, not measured waste events. Current local signs and operator instructions take priority.

## 2. Data flow and structure

```mermaid
flowchart TD
    A[Published guidance and service references] --> B[Manually curated catalog: data.js]
    B --> C[79 scenarios and 68 selectable objects]
    B --> D[Source-linked practical actions]
    U[User input: item or condition] --> S[Smart Sorting: app.js]
    C --> S
    S --> P[RuleEngine.plan and basket comparisons]
    D --> R[Action First results: app.js]
    P --> R
    Q[User input: rule and target route] --> E[RuleEngine.audit]
    C --> E
    E --> F[Supports, exceptions, unresolved, missing attributes, outside]
    F --> G[RuleRepair.candidates: bounded rule refinement]
    F --> H[Explore Rules results]
    G --> H
    R --> X[Optional local JSON session export]
    H --> X
```

**Plain-text equivalent:** published references are manually translated into a structured local catalog; user choices select catalog records. Smart Sorting groups routes and generates contextual comparisons, then the interface overlays practical guidance. Explore Rules audits the documented route labels, separates uncertainty and proposes a narrower rule. Results are rendered immediately in the browser; an optional export records the session locally. Practical fallback or alternative actions do not become verified ordinary-bin labels in the rule audit.

### Catalog schema (`data.js`)

| Field | Purpose |
|---|---|
| `id`, `name`, `family` | Stable scenario identifier, bilingual name, related product family |
| `attrs` | Material, packaging, dryness, identification code, item type and prepared PET status; missing values remain unknown |
| `paths.tad`, `paths.rec`, `paths.loop` | Source-scoped route labels; private service references are not general public-bin rules |
| `stateOf`, `condition`, `states` | Links between the selectable item and reversible condition variants |
| `advisory` | Distinguishes advisory cases from ordinary confirmed audit labels |
| `practical` | Separate, bilingual preparation/alternative/fallback action, reason and source references where applicable |
| `sources`, `profiles` | Published sources and service scope, maintained as local reference data |

For example, `water` represents the dry PET water bottle and `wetpet` its liquid-containing variant. The dry example is labeled `green` under the published reference; the alternate condition yields preparation guidance rather than silently treating it as a confirmed ordinary-bin route. The catalog has 11 reversible state controls and 27 separately sourced actions for previously unresolved cases. See [data.js](data.js) and [ACTION-REVIEW.json](ACTION-REVIEW.json).

### Build and deployment

`data.js` + `engine.js` + `app.js` + `art.js` + `style.css` + local logo assets → `build.py` → self-contained `index.html` → GitHub Pages. Core logic runs client-side; optional external fonts have fallbacks. Language, theme and guide preferences use browser local storage where available. The export is a user-initiated local JSON download, not a server-side dataset or telemetry system.

## 3. Technical notes and reproducible execution

| Code | Responsibility / where to inspect |
|---|---|
| [data.js](data.js) | Catalog (`RHData`), condition mappings, source profiles and practical actions |
| [engine.js](engine.js) | `RuleEngine.match`, `audit`, `plan`, and `RuleRepair.candidates` — three-valued predicate evaluation and bounded rule repair |
| [app.js](app.js) | `changeCondition`, `renderResult`, `displayRoute`, `actionBlock`, `renderAudit`, `repairHTML`, `exportSession` |
| [art.js](art.js), [style.css](style.css) | Item illustrations and responsive bilingual interface |
| [build.py](build.py), [index.html](index.html) | Reproducible static HTML build and runnable artifact |

**Run without installation:** open the [live MVP](https://hossamaldin1612.github.io/RecycleLogic/) or download the generated `index.html` and open it in a browser. If the device restricts local HTML execution, use a local web server.

```sh
git clone https://github.com/hossamaldin1612/RecycleLogic.git
cd RecycleLogic
python -m http.server 8000
# Open http://localhost:8000 in a browser.
```

**Rebuild and run the core tests** (Python 3 and Node.js installed; no npm dependency installation required for these two tests):

```sh
python build.py
node tests/refined.test.js
node tests/language-review.test.js
```

**Optional browser regression tests:** install Python Playwright and have Chromium available at `/usr/bin/chromium` (or adjust the executable path in the test scripts to the installed browser). The existing scripts use local Chromium and block external requests in relevant tests.

```sh
python -m pip install playwright
python tests/action_first.py
python tests/v14_actions.py
python tests/v14_regression.py
python tests/v14_workflows.py
```

| Evidence | Result recorded in the repository |
|---|---:|
| [Core engine tests](tests/refined.test.js) | 12 passing test groups |
| Rule audit partitions | 432 |
| Rule repair candidates checked | 92 |
| Valid singleton and pair sessions | 3,149 |
| [V14 action checks](tests/v14-actions-results.txt) | 54 checks across the 27 revised cases in two language/theme configurations |
| [Action First display tests](tests/action-first-results.txt) | 316 checks across all 79 scenarios in four language/theme/viewport configurations |

See [TESTING.md](TESTING.md) and [tests](tests/) for exact test scope and historical results. Counts describe software test coverage, not independently verified disposal accuracy or environmental outcomes. Physical-device testing and current collection-point acceptance remain limitations.

## 4. Novelty: inspect the rule audit, not just item lookup

The distinctive feature is an interactive audit of recycling assumptions with explicit uncertainty and a transparent, bounded repair. It is implemented in `engine.js`, and the output is visible under **Explore Rules** in the live MVP.

- `match` evaluates selected predicates as true, false or unknown. `audit` separates supports, exceptions, unresolved routes, missing attributes and outside cases.
- `RuleRepair.candidates` evaluates additional predicates and, for the green-bin example, combinations of evidence-grounded dry product categories. Candidates are ranked by remaining/uncertain exceptions, retained supporting families and scenarios, and other tie-breakers. This is deterministic logic, not an AI-generated recommendation or unrestricted logical-expression synthesis.
- `app.js` presents the retained, excluded and uncertain examples so that a user can examine why a broad rule fails.

**Reproducible worked example:** select **All packaging → Green recycling bin**. Across 79 scenarios, the original rule has 12 known supports, 2 known exceptions, 19 unresolved/advisory matches, 2 cases with missing predicate information, and 44 outside cases. The suggested refinement keeps the original packaging condition and adds:

> Dry AND (PET drink bottles OR plain paper/cardboard OR aluminium cans OR intact glass containers).

It retains all 12 known supporting scenarios and excludes both known exceptions; no remaining known exceptions appear in the repaired subset. These counts are computed from the defined catalog, not a population study or a universal guarantee of recycling acceptance. The five reviewed competitor descriptions did not document this combination of interactive audit, explicit uncertainty and transparent bounded repair; no global-first claim is made. See [SOURCES.md](SOURCES.md) and the [project report](RecycleLogic_Project_Report_Final.pdf).

## 5. What is real, what is reference data, what is not yet implemented

| Component | Status |
|---|---|
| Smart Sorting, condition changes, Action First, rule audit/repair, Arabic/English, dark mode, JSON export | **Live and implemented**; calculations execute in the browser from the local catalog, not pre-recorded or placeholder outputs |
| 79 catalog scenarios | **Curated reference/example data**, based on published guidance and explicit scope boundaries; not a live feed, field sample or sensor dataset |
| Current collection maps, provider links, TAMM and operator contact | **External references**; not integrated live coverage, booking or point-level acceptance verification |
| Eight distinct user testers | **Real qualitative feedback as documented**: six family members and two friends; two returned after initial changes. Six additional users reported learning/reconsidering assumptions. Not a representative or controlled learning study. |
| Local stakeholder response | **Real consultation**: Liwa Adventure Tours & Safari reported desert waste concerns and expressed support/openness to collaboration. No qualifying collaboration has been established; no partnership bonus is claimed. |
| Four-week Liwa pilot, signs, contamination/litter audits and expansion | **Proposed**, not deployed, simulated or represented as measured impact |

The MVP does not use fabricated sensor readings, a mock backend or a hidden AI service to produce results. Its scenario data are explicitly a finite reference catalog. Neither site-specific collection acceptance nor actual environmental improvement has been established by the current tests.

## 6. Supporting evidence and development history

**Partnership bonus:** Not claimed. The Liwa tourism correspondence is included solely as local problem evidence; no qualifying collaboration has been established as of submission.

| Evidence | Link |
|---|---|
| Local problem, scientific basis, solution, feasibility and proposed pilot | [Project report](RecycleLogic_Project_Report_Final.pdf) |
| Concise project presentation | [Pitch deck](RecycleLogic_Pitch_Deck.pdf) |
| Feedback, iterative changes and retesting | [User testing](RecycleLogic_User_Testing_and_Iterative_Development.pdf) |
| Local stakeholder correspondence (local problem evidence only; no partnership bonus claimed) | [Local consultation evidence](RecycleLogic_Local_Consultation_Evidence.pdf) |
| Sources, scope and practical-action mapping | [SOURCES.md](SOURCES.md), [ACTION-REVIEW.json](ACTION-REVIEW.json), [EVIDENCE.md](EVIDENCE.md) |
| Software verification | [TESTING.md](TESTING.md), [tests](tests/) |
| Development from Milestone 3 | [README.md](README.md#changes-since-milestone-3), [archived V6 baseline](baseline/), [commit history](https://github.com/hossamaldin1612/RecycleLogic/commits/main/) |
| Transparency and code license | [AI tools disclosure](AI_TOOLS_DISCLOSURE.md), [MIT License](LICENSE) |

The core grew from 39 scenarios to 79; onboarding and dark mode were added following user feedback, and Action First was refined in response to recurring requests for more prominent practical next steps. The original records are retained for provenance. The project is an independent educational prototype, not an official waste operator product.
