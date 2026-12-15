# RecycleLogic 6 — Find the exception before the next mistake

Tatweer Hackathon / Environment. Offline, bilingual prototype. This is not an official Tadweer product or a live directory.

## Run
Open `index.html` in a normal browser or publish it with GitHub Pages. The entire interface, vector drawings, catalog and logic are embedded. No login, API, internet connection or server is needed. If a chat/file preview blocks JavaScript, download and open in a normal browser instead. To rebuild: `python build.py`.

## User flow
1. **Sort my waste**: select any illustrated item. Routes appear immediately; no quiz. The engine searches documented opposite-route examples that share an explicit attribute. A short contrast appears when a match exists.
2. **Check a rule**: from the contrast, or the separate tab, test a proposed shortcut (e.g. plastic → green). Choose one or two conditions and one of three destinations. The engine enumerates matching examples, counterexamples, unknown routes, unknown attributes and nonmatching cases. A suggested more specific condition is evaluated against the same catalog, not presented as a new official rule. Summary counts group repeated product variants by manually assigned family; the full scenario list remains visible.

## What differs from a normal lookup
A standard lookup answers a particular item. RecycleLogic tests a generalized statement and returns concrete counterexamples, with automatic relevant contrasts from a selected item. The contrast ranking is a transparent hand-designed heuristic, not a calibrated model of error risk. It suppresses weak comparisons based only on packaging or dryness and does not compare unrelated materials simply because both are packages. No diagnosis of user beliefs. No global novelty claim: comparison research, myth guides and rule-based disposal apps already exist.

## Evidence and scope
- [Tadweer public guidance, 22 May 2023](https://www.aard.gov.ae/Media-Centre/News/22-05-2023-4): dry paper/cardboard, PET bottles, aluminium cans and glass; black bin for bags, straws, food waste, safely packed broken glass; designated centres for textiles, electronics, expired medicines and household hazardous waste. Cases are concrete examples of categories, not individual items verified by the operator. Follow current signs; some scenarios are deliberately unresolved. Specialist items require current confirmation.
- [Al Dhafra rollout, 17 Nov 2026](https://www.tadweer.ae/media/al-dhafra-mobilisation-awareness-campaign-tajmeee-waste-collection): local connection, not a new item-level acceptance table.
- [Household plastic disposal (2026)](https://doi.org/10.1080/23251042.2026.2627447): qualitative evidence of informal shortcuts and confusion, not local prevalence.
- [Recycle Right](https://doi.org/10.1007/s11747-024-01058-1): information that challenges prior beliefs can improve sorting decisions; not evidence for this particular software.
- [Adapting Examples to Students’ Misconceptions (2024)](https://aclanthology.org/2024.acl-long.718/): computational selection of teaching examples; different application domain.
- [Similarity Matters (2019)](https://doi.org/10.1037/bul0000209): category learning via contrasting examples, with context-dependent effects.
- [EarthSort](https://apps.apple.com/us/app/earthsort/id6738396090?platform=ipad), [Sort My Trash](https://play.google.com/store/apps/details?id=io.nitrix.sortmytrash), [WM recycling guidance](https://www.wm.com/us/en/recycle-right/recycling-101): prior art for local lookup and rule guidance. No exhaustive market or patent clearance.

## Technical design
`data.js` has 39 defined item scenarios including variants, not a representative sample of household waste. Only Tadweer routes are used; other fields inherited from earlier versions are not active. `engine.js` uses three-valued predicates (true/false/unknown), exhaustive partitioning and catalog-based rule narrowing. Route labels are separate from product features. Counts describe this catalog only. Unknown data is never treated as an exception. A lack of counterexamples does not establish universal validity. `art.js` contains local SVG illustrations. `app.js` handles state and localization.

## Tests
`node tests/engine.test.js` runs 17 test groups, including 432 condition/route combinations. `python tests/browser_smoke.py` exercises the inline HTML in Chromium with Playwright. Container policy blocks file:// navigation, so browser tests use set_content. No JavaScript errors were observed in tested paths. Version 6 adds seven scenarios, including four deliberately unresolved cases (wet PET, wet cardboard, greasy pizza box, broken ceramic); no rule is inferred for these from source silence. The PET condition explicitly requires dryness. Human testing and live hosting are not completed. No measured waste diversion or learning gain is claimed.
