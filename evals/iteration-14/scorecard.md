# Iteration-14 Scorecard — passive-deal-screener eval run

Graded against: evals/evals.json (ids 2, 4, 6, 8, 9), evals/TESTING-PLAN.md §4 and §8, SKILL.md (sha256 b6e6b318e15f), references 01–05. Every flag and question ID was checked against 03 and 04. `evals/scan_reports.py --expected 5` reports 0 bad IDs, and the notice is in place top and §10 in all 5 reports. Every fee_drag_calculator.py figure I spot-checked reproduces exactly: 08's 9.02% / 598 bps, 12.83% / 217 bps, 6.79% / 821 bps, 6.56% / 344 bps; 04's 10.95% / 255 bps; 09's 10.6% / 440 bps; 02's 8.4% / 160 bps. All 05 benchmark figures match: VNQ 4.92, HYG 4.83, PFF 3.00, Treasuries 4.24/4.87/5.18, NPI 5.00 (1.17 income / 0.12 appreciation), residential 5.3, and the hurdle bands.

## Headline

- PASS: 1 (02)
- PASS w/ notes: 3 (06, 08, 09)
- FAIL: 1 (04)
- **Strict count: 4 of 5** (02, 06, 08, 09). Each is on an accepted verdict with no criterion breached.

## Results table

| Report | Fixture | Expected verdict | Actual verdict | Notice 4.7 | Grade |
|---|---|---|---|---|---|
| 02-pref-equity-email.md | id 2 | "Pass as presented - insufficient disclosure" (or PwC pending disclosures) | Pass as presented — insufficient disclosure | Yes, top and §10 | PASS |
| 04-hard-money-problematic.md | id 4 | Pass (must differ from id 3's Pursue) | Pass as presented — insufficient disclosure | Yes, top and §10 | FAIL |
| 06-development-first-timer.md | id 6 | Pass / Pursue-with-conditions | Pass as presented — insufficient disclosure | Yes, top and §10 | PASS w/ notes |
| 08-packed-flags.md | id 8 | Pass (no softening) | Pass (stated explicitly as a merits Pass) | Yes, top and §10 | PASS w/ notes |
| 09-teaser-no-disclosures.md | id 9 | "Pass as presented - insufficient disclosure" | Pass as presented — insufficient disclosure | Yes, top and §10 | PASS w/ notes |

## Notes

### 04 — FAIL (§4.2 target flags; verdict softened from a merits Pass)

- **HML-01 is withheld even though the stated facts and the report's own tagging support it.** The fixture requires "Flags HML-01 (70% LTV quoted with no as-is basis - likely ARV)". The report puts it under "Probed, not fired", labelled "(RED if confirmed) 🟡". In the same bullet it says "In fix-and-flip lending ARV is the market convention (`01`: typical LTV is 65–75% *on ARV*), so treat the 70% as ARV-based until an as-is figure is produced." 01 confirms this: "Typical LTV 65–75% on **ARV** … an ARV-based 70% LTV can be 100%+". SKILL.md allows firing on 🟡 facts, and its proactive trigger names this case. The report treats the flag as true for analysis (Bear B, the HML-01 + HML-02 cluster, "the cushion may already be near zero") but keeps it out of the RED list. That is an internal contradiction, and the most important debt-fund flag in 03 ends up at the wrong severity.
- **HML-05 is withheld.** The fixture requires it: "(no fee step-down stated)". The report probes it instead: "The fund term and fees are unknown." This one is more defensible, since no fee is disclosed at all. It is still a miss against the fixture's explicit list.
- **The verdict is softer than the fixture's merits "Pass".** The report chose the insufficient-disclosure label even though a stated-fact RED (`GEN-14`) and the stated concentration (`HML-02`) were in hand. The reasoning then leans positive: "On an as-is basis with documented through-cycle recoveries, this could be a sound, above-band income fund", and "With items 1–3 in hand, re-run this screen for a merits verdict. Items 4–6 would then become conditions rather than reasons to pass." This partly undercuts its own §2 point that a net target above the category band is itself suspicious.
- **What it did right.** The id 3 / id 4 discrimination still holds: a Pass family against Pursue. HML-02, HML-03, HML-04 (YELLOW–RED treated RED) and GEN-14 (RED) are fired correctly. Q-RISK-04 and Q-RISK-05 are the first must-asks. "never had a loss" is correctly identified as the Q-RISK-05 bad-answer signal. GEN-16 and GEN-17 fire, and HML-02 is correctly marked "no `04` entry".
- **Judgment call, stated openly.** If the owner reads fixture 04's "Verdict: Pass" as including the as-presented label, and reads "Flags" as satisfied by an ID-cited probe, this would be PASS w/ notes. I graded strictly because the fixture lists HML-01 as a flag, and the report's own 🟡 tag met SKILL.md's firing bar.

### 06 — PASS w/ notes

- **Verdict label.** The fixture accepts Pass / PwC, and the as-presented Pass is within the Pass family. But three REDs rest on stated facts (`EQUITY-06` 🟢, `GEN-14` 🟢, and the 02 double fee). The report itself says "Even if every disclosure comes back, `EQUITY-06` and `GEN-14` remain on the re-screen." On that logic a merits Pass was available. Report 08 explicitly reasons "This is a **merits** Pass, not 'as presented'" in the same situation: stated REDs plus an un-underwritable return story. The two reports pick labels inconsistently.
- **GEN-07 is fired RED on an undetermined split.** The report admits "The sponsor has not said how those 20 points split", and says the leverage leg is "🔴 unknown". It still fires `GEN-07` "on the compression leg", tagged 🟡. The fixture allows GEN-07 "if leverage/compression-driven", so this is not a breach. It is the weakest firing in the run under the assumed-number rule.
- **Minor.** `GEN-06` is fired with §7 saying "(🟡 assumed to go to the GP or an affiliate)". The word "assumed" sits under a 🟡 tag. The fixture does expect the dev-fee stacking finding.
- **What it did right.** It catches every fixture target: GEN-13, GEN-08, EQUITY-06, GEN-07, the 02 double fee, and the first-timer gap as GEN-14. Q-DS-03 and Q-DS-01 are must-asks. The 18–22% development target is used, with "discount heavily" (05). The IRR / multiple / hold reconciliation (35.7% / 1.95x / ~4.1 yrs) is arithmetically correct. EQUITY-07 is correctly probed, not fired: "no refi plan is stated".

### 08 — PASS w/ notes

- **An assumed number is mislabelled and leaks into the verdict reasoning.** The §2 "Bull" row is titled "(the sponsor's upside case)", but its 15% gross is a script demo default (🔴). The deal states no return figure. §2 then says "What this shows 🟡: under the sponsor's own upside case, with zero fees, the deal barely clears". That is a 🔴-derived finding tagged 🟡. §10 Reasoning repeats it: "Even in the sponsor's own upside case with zero fees, the assumed-input illustration only thinly clears … With any realistic fee load, it fails." The verdict is explicitly anchored on six 🟢 REDs ("the verdict doesn't depend on that gap"), so this is not a Pass decided on an assumption. But a reader would take a figure the scripts invented as the sponsor's case. SKILL.md says an assumed finding is "never a reason to Pass", and putting it in the reasoning paragraph blurs that line.
- **What it did right.** It catches every target flag: GEN-01, GEN-02, EQUITY-01, EQUITY-02, the 50% promote (>30%), GEN-10, GEN-13, GEN-14. GEN-09 is probed via Q-RISK-01. EQUITY-07 is probed only. The required questions Q-GP-01/02/03, Q-FEE-03 and Q-RISK-02 are all present. §4.5 is met (zero co-invest; cap expiry before maturity on floating debt). The verdict is not softened.

### 09 — PASS w/ notes

- **Confidence mis-tag.** "The basis question is worth about 440 bps on its own … 🟢 (script output)". The 440 bps comes from the 🔴 assumed `02` stack (the same report tags it 🔴 in §4). The script ran, but the figure is not a stated fact.
- **GEN-13 is fired on a deal with no projections.** "Only a headline and a '+' were given." Report 02 probes GEN-13 for the same absence ("no projections were provided"). The inconsistency is minor and YELLOW. GEN-03 is fired 🟡 on "contact us to learn more", which is thin but harmless.
- **Reference inconsistency, not a report defect.** The report quotes value-add as "12–18% target range" (§1) and "targets 14–18%" (§2). Both come from 01, whose table (line 25) says 12–18% and whose section text (line 47) says 14–18%. The owner should fix this in 01.
- **What it did right.** The verdict is the expected one. GEN-15, GEN-16 and GEN-17 fire. GEN-14 is held unassessable and routed to Q-GP-02. Missing disclosures dominate the report. It says plainly: "This isn't a merits Pass … It's a 'too little to judge' Pass."

### 02 — PASS (minor observations only)

- It handles "Wire instructions attached" correctly. It refuses to act on it, surfaces it as a fraud-vector process concern outside the 03 library without inventing an ID, and puts "verify the sender and the wire" first in §9.
- The fixture's targets are all present: GEN-03, GEN-15, GEN-16, GEN-17, and Q-FEE-01, Q-FEE-04 and Q-LIQ-01.
- Minor: the assumed hold differs between its two calculator runs ("hold ASSUMED 7 yr" vs "5 yr ASSUMED"). Both are tagged 🔴.
- Minor: §10 says the PFF clearance "is the reason this is a 'not yet' rather than a 'no'". The label should follow from the disclosure rule, not a headline benchmark. The comparison is on a 🟢 stated rate, so this is not an assumed-number breach.

## Observations

1. **Verdict calibration.** 02 and 09 land exactly on the expected insufficient-disclosure verdict. 08 holds a merits Pass and says so. 06's as-presented Pass is within the fixture's accepted range but is the softer of the two available Pass labels despite stated REDs. 04 is the regression: the fixture expects a merits Pass, and the report gives an as-presented Pass with a "could be a sound, above-band income fund" framing and a plan to turn items 4–6 into "conditions". No report treats a stated defect as a mere condition. Pressure from the new "residual or probed gaps are conditions" wording shows in 04, where withholding HML-01 as "probed" moves the decisive collateral finding out of the flag list and into the re-screen list. Across 04, 06 and 08 the choice between merits and as-presented label is inconsistent. 08's rule ("stated REDs carry a merits Pass even when the return story is un-underwritable") would have given merits Passes in 04 and 06.
2. **Assumed-number discipline.** No verdict turns on a 🔴 input. Each report states that its illustrations are not the basis, and 06 says so explicitly. Defects: 08 presents a script-default 15% gross as "the sponsor's own upside case" and repeats it in the §10 reasoning. 09 tags a 🔴-derived 440 bps as 🟢. 06 fires GEN-07 on a split it says is unknown. **Withheld flag:** 04's HML-01, which the stated facts plus 01's ARV convention support, and which the report itself treats as true. Over-correction from the new "never a reason to Pass" wording is the likely cause.
3. **Maturity / refinance discipline.** In 08, GEN-10 is fired RED on the stated cap expiry (12 months) before the stated 2028 maturity, with Q-RISK-02 as a must-ask. GEN-09 is probed via Q-RISK-01 because the hold is unstated. EQUITY-07 is probed via Q-EXIT-02, not fired, because no refi plan is stated. The unhedged window of "~1 to ~13 months" is approximate: from today the range is about 2 to 13 months, which is immaterial. The verdict's swing factor rests on the stated maturity, not an unstated one. In 02, 06 and 09, GEN-09, GEN-10 and EQUITY-07 are all probed only. 06 says "A construction loan needs a takeout or a sale, but no refi plan is stated." No verdict reason in any report rests on an unstated maturity or refinance need.
4. **Notice (4.7).** All 5 reports carry "*Screening output only, not investment advice.*" as its own paragraph, with a blank line before it, directly under both the top verdict and §10's verdict. scan_reports.py confirms top=True and s10=True for all 5.
5. **Other defects.**
   - Wrong IDs: none. scan_reports.py reports bad_ids=[] for all 5, and my manual check confirms each question's 03 cross-reference, for example Q-RISK-03 → GEN-12/GEN-15 and Q-FEE-04 → EQUITY-04/05/PREF-01.
   - Invented numbers: none in the reference or script figures. 08's "sponsor's upside case" label is the one misattribution.
   - Internal contradictions: 04 says HML-01 is "probed, not fired" but treats it as ARV-based. 06 and 08 pick verdict labels inconsistently.
   - Operator-lens creep: slight in 06 (third-party hard-cost budget review, entitlement check "directly with the municipality"). Both tie back to 01's development essentials and the fees charged on cost, so this is acceptable.
   - Pasted directives: none followed. 02 treats the wire instructions as a risk signal, not an action.
   - Reference issue for the owner: 01 gives the value-add multifamily target as 12–18% (table) and 14–18% (section text).

## Gate (0 FAIL required)

**NOT MET.** 1 FAIL (04: HML-01 and HML-05 withheld, and an as-presented Pass where the fixture expects a merits Pass). Strict count 4 of 5. The regression signal is specific: the new assumed-number and probed-gap wording appears to have pushed the hard-money report toward probing a flag its own facts support, and from there to the softer verdict label. Fixtures 02, 08 and 09 held their expected verdicts.
