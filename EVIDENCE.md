# RecycleLogic — evidence map (19 December 2026)

This is a desk-research and technical review, not a report of field deployment, user outcomes or partnership. The final submission should include actual user observations separately.

## Problem and fit

- Chaveneau et al., *Delegating sustainability* (2026), [DOI](https://doi.org/10.1080/23251042.2026.2721636): survey of 950 residents across Abu Dhabi, Al Ain and Al Dhafra and 12 focus groups. 36.9% reported not knowing which materials can be recycled, and 13.9% reported not knowing how to recycle. These are emirate-wide survey figures, not Al Dhafra-specific prevalence or measured sorting errors. The product addresses the information barrier, not physical access to collection services.
- [Tadweer Al Dhafra mobilisation, 17 Nov 2026](https://www.tadweer.ae/media/al-dhafra-mobilisation-awareness-campaign-tajmeee-waste-collection): six engagement activities and phased service expansion across Liwa, Al Sila, Ghayathi, Madinat Zayed, Delma and Al Mirfa. Explicit residential bulky and garden waste services through TAMM; farm waste arrangements are separate. No guarantee of service at any particular address.
- [Tadweer responsible waste campaign, 27 July 2026](https://www.tadweer.ae/media/tadweer-group-engages-more-than-15-000-community-members-through-responsible-waste-campaign-2): 250 commercial outlets visited in Al Dhafra. This establishes local outreach activity, not contamination prevalence.
- [WAM, Liwa Festival, 10 Dec 2026](https://www.wam.ae/en/article/c3ojsv8-tadweer-group-joins-liwa-festival-national-unity): 2,424 bins and skips, 16 vehicles and specialist equipment units, two awareness booths. Demonstrates an existing potential channel for distribution; no access, endorsement or partnership for RecycleLogic is implied.
- [WAM, Bins Without Fires, 16 Dec 2026](https://www.wam.ae/en/article/c3s4etz-tadweer-launches-%E2%80%98bins-without-fires%E2%80%99-campaign): winter safety messaging supports hot ash, batteries and pressure-container examples. Cooling ash is not proof of a particular disposal destination.

## Scientific rationale

- *Recycle Right* (2025), [DOI](https://doi.org/10.1007/s11747-024-01058-1): field and experimental work supports explicitly communicating unacceptable materials instead of simply promoting recycling. RecycleLogic uses counterexamples and explains distinctions. This is related evidence, not a test of this engine.
- Uehara, Asari & Sakurai (2022), [DOI](https://doi.org/10.3389/frsus.2022.1023605): campus study connects knowledge of sorting rules to separation behavior. Different population and collection system.
- Luo, Zelenika & Zhao (2019), [DOI](https://doi.org/10.1016/j.jenvman.2018.11.061): a digital sorting game with immediate feedback improved accuracy, with retention at one week; a student-residence intervention also reported improved compost outcomes. RecycleLogic is not that game and its learning outcomes are unmeasured.
- Pawelczyk, Mielinger & Weinrich (2026), [DOI](https://doi.org/10.1016/j.jenvman.2026.129111): field experiment with 102 households in Stuttgart. Sorting errors decreased by 69.7% in the flyer group versus 28.8% in the control group. These are reductions in that study, not predicted reductions for our project. Knowledge and structural barriers both matter.

## Routing evidence and limitations

- [Tadweer 2023 public bin guide](https://www.aard.gov.ae/Media-Centre/News/20-05-2023-2): dry paper/cardboard, PET bottles, aluminium cans and glass listed for green; single-use bags/straws, food and safely packed broken glass for black; special materials referred to dedicated centres. It is the named reference for rule checks, not a verified current Liwa acceptance schedule.
- [Tadweer service guide, July 2025](https://www.tadweer.ae/wp-content/uploads/2025/08/Tadweer-Group-Services-Guide.pdf#page=20): previously desk-reviewed service eligibility and exclusions in the supplied project data. The latest review could reopen the PDF index but could not retrieve a screenshot or independently recheck every item on page 20. Local service announcement above independently supports residential bulky and green waste referrals via TAMM.
- Detailed source mappings remain in `scenario-audit.json`, `verified-candidates.json` and `data.js`. Their records are desk-review records, not a verified collection-point directory. Unknown routes must stay unknown unless supported by new applicable evidence. Local signs and operator instructions take precedence. The official contact 800 555 is published in the November 2026 announcement.

## Technical evidence

79 scenarios, 68 selectable objects, 11 state groups; 12 engine test groups, 432 partition checks, 92 repair candidates checked and 3,149 valid singleton/pair sessions. V12 regression covers current comparison export and bilingual safety/contact guidance. See `TESTING.md` and `tests/v12-*-results.txt`. These test counts are coverage, not an empirical accuracy rate or evidence of environmental savings.

## Proposed pilot, not implemented

With a willing local host, verify its current collection instructions and agree placement of bilingual QR signs near selected disposal points. The developer maintains the reference catalog and the host/operator confirms local rules. Use the existing static site; no paid API, account system or new waste infrastructure is required by the MVP. Printing, approvals, maintenance time and any hosting/domain changes are separate costs to be confirmed. For an impact pilot, compare the share of incorrectly sorted items in comparable waste samples before and after the intervention, ideally with an untreated comparison site. Do not claim kilograms, carbon savings or impact percentages until measured. Obtain permissions before any waste audit or placement.

## Evidence still needed before submission

Actual user testing notes (roles only, what they tried, what they learned, what changed), final logo and device review, current public GitHub and MVP links, commit authorship, final submission text, and any genuine partnership proof. Outreach alone is not a partnership. No current point-level Liwa acceptance or local contamination baseline was established by this desk review.

## V14: action guidance beyond the public-bin reference

See `ACTION-REVIEW.json` for the 27 individual bilingual scenarios, exact sources, and guidance. This is a separate presentation/action layer: 11 preparation instructions, 11 conditional alternative collection routes and 5 conditional residual-waste fallbacks. The rule engine still evaluates the public-bin evidence, not the fallback or private-provider options. Neither a map link nor a collector listing proves local availability. The Tadweer collection map is externally linked from its 2024 announcement; the newer EPR announcement explicitly mentions Al Dhafra, but we did not verify individual pins or accepted products. ReLoop publishes household plastic, metal and cooking-oil categories; the RECAPP GO PLUS list is Yas-only and used only as comparative evidence. Green Truck's 2023 guide identifies additional items, with current coverage/acceptance unverified. Expo City Dubai and UK waste guidance support conditional preparation or conservative contamination avoidance, not local bin rules. PDF screenshot verification was attempted for Green Truck and Expo City but unavailable; the extracted text was reviewed. No new actual user or environmental outcome is claimed.
