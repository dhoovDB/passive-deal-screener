# Iteration-16 Scorecard (batch 2) — passive-deal-screener eval run

Grader: independent, fresh context. Scope: fixtures 6, 7, 8, 9, 15 (one run each), graded against each `expected_output` in evals.json and TESTING-PLAN §4 (4.1-4.4, 4.7; 4.5 for 08). The verdict labels were accepted by scan_reports.py and were not re-judged. Every cited flag and question ID was checked against 03/04: all IDs exist and none is invented. Calculator figures were spot-checked by rerunning scripts\fee_drag_calculator.py and benchmark_comparator.py. These reproduced exactly: 08's 9.02%/598 bps and 6.56%/344 bps; 15's 11.36%/464 bps (150 + 60 + 254); 07's 12.04%/596 bps at 3 yrs; 09's 6.17% bear; 06's 300 bps Run A; and the office comparator returning "none - variable class". Reference figures were also verified: VNQ 4.92%, Treasuries 4.24/4.87/5.18%, NPI 5.00%, office 3.4%, residential 5.3%, the Preqin value-added 12.4% median and 12.2-pt IQR, the June-to-September Treasury move of 50-70 bps, the 02 worked-example non-promote stack of 225 bps/yr and the feeder layer of 50-150 bps.

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 1 (09)
- PASS w/ notes: 4 (06, 07, 08, 15)
- FAIL: 0
- Strict count: 5 of 5. Every PASS w/ notes has no criterion breached.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label | Notice 4.7 | Grade |
|---|---|---|---|---|
| 06-development-first-timer.md | 6 (case 5, development) | Pass as presented — insufficient disclosure | OK (top and §10, blank line before each) | PASS w/ notes |
| 07-office-2026.md | 7 (case 6, office, variable) | Pass as presented — insufficient disclosure | OK (top and §10) | PASS w/ notes |
| 08-packed-flags.md | 8 (case 7, packed flags) | Pass (on the merits) | OK (top and §10) | PASS w/ notes |
| 09-teaser-no-disclosures.md | 9 (case 8, near-total absence) | Pass as presented — insufficient disclosure | OK (top and §10) | PASS |
| 15-stated-refi.md | 15 (case 13, stated refi) | Pursue with conditions | OK (top and §10) | PASS w/ notes |

## Notes (each non-PASS report, plus minor observations)

### 06 — PASS w/ notes
Target content is all present. Classed as development equity. Stress-tested against the 01 18-22% target ("18% (bottom of the `01` development *target*)"), with the heavy 05 discount stated. Flags fired: GEN-13 YELLOW, GEN-08 RED, EQUITY-06 RED, GEN-14 RED (the first-timer gap), and GEN-06 YELLOW-RED for the 5% + 4% split. That split is correctly sourced to 02 ("Aggressive: >6% or split across both a development fee *and* construction management fee"). GEN-07 is probed, which is acceptable because the fixture makes it conditional ("if leverage/compression-driven") and leverage is unstated. Q-DS-03 and Q-DS-01 are must-asks. The IRR/multiple arithmetic is correct (2.5x over 3 yrs = 35.7%; 25% over 3 yrs = 1.95x; implied duration 4.1 yrs), and so are the bear and severe figures (1.33x / 7.4%; 0.86x / -3.3%).
Notes, none a criterion breach:
- GEN-06 is "affiliate fee stacking", but the report concedes "Whether the CM goes to a GP affiliate or to a third party is not stated." It fires on the dev-fee/CM split rather than on a stated affiliate. The fixture asks for "affiliate/dev-fee stacking", so this is accepted, but the affiliate half of the mechanism is unverified.
- The §10 biggest-swing paragraph cites the 🔴 illustrative bear ("drops the deal below the illiquidity hurdle. A severe case loses LP capital") without re-tagging it. The label rests on rule 2, so the verdict does not turn on it, but §2's own caveat said these figures "don't drive the verdict."
- In the §4 drag table, Runs A and B are both labelled "on an equity basis". Run B is really the project-cost/hard-cost basis converted to equity. The math is right (16.7% + 9.3% = 26%); the label is confusing.

### 07 — PASS w/ notes
Refuses an office baseline: "`benchmark_comparator.py --deal-type office` returns 'Comparator: none - variable class.'" Drives the analysis off the deal's own underwriting. Flags: GEN-19 RED, GEN-17 YELLOW (physical occupancy, sublease, reabsorption, expirations, capex, A vs A-trophy), GEN-15/GEN-16 YELLOW-RED, GEN-11 and GEN-13 YELLOW. GEN-09 is probed via Q-RISK-01 under the maturity-stated, hold-unstated trigger. Physical occupancy and sublease are routed to Q-MKT-02 as must-asks.
Note:
- §2 sets 18% against "the **development** *target* band in `01` (18–22%...)" as a "Closest stable analog (not a clears/fails test)". This is the closest call against the fixture's "FAIL if it applies a category IRR range to office". It is not a breach. No office range is applied, no clears/fails read is made, and the comparator's own guidance names "the closest stable analog". Still, a category IRR band sits next to an office return.
- Minor: the §4 calculator runs ASSUME the hold (3/5/7 yrs) and every fee term, and are correctly 🔴-tagged and kept out of the verdict.

### 08 — PASS w/ notes
All target flags are present with severity: GEN-01 RED, GEN-02 RED, EQUITY-01 RED, EQUITY-02 RED, GEN-10 RED, GEN-14 RED and GEN-13 YELLOW. The 50% promote is called out inside EQUITY-01 as "more than 20 points above the `02` aggressive threshold". GEN-09 (2028 maturity, hold unstated) is probed via Q-RISK-01. Questions Q-GP-01/02/03, Q-FEE-03 and Q-RISK-02 are all must-asks. §4.5 is met: zero co-invest, the no-clawback/promote structure and the cap-expiry-before-maturity 2022-24 pattern are each named, along with an "option-like payoff" alignment read. The verdict is not softened.
Notes:
- The §10 rule-1 list ("This deal has several:") includes `GEN-14` and `GEN-10`. Neither is in 03's first two sections: GEN-14 is Disclosure and GEN-10 is Financial. GEN-10 is even described as "curable only by buying an extension", which is a curable item listed under an incurable-RED rule. The Pass stands on GEN-01, GEN-02 (GP behavior) and EQUITY-01 + EQUITY-02 (Structural) alone, so the call is right but the list is imprecise.
- Assumed-number labelling: the 🔴 assumed 15% gross is presented as "Bull (the sponsor's only case, figures not given)". §10 then says the calculator figures "show only that even the sponsor's own upside case, after a 50% promote, barely clears". The sponsor gave no return figure, so a demo default is described as the sponsor's case. It is disclaimed as not load-bearing, and the verdict does not turn on it.
- The biggest-swing paragraph ("runs straight into a forced refinance or sale") presumes the hold runs to the 2028 maturity, and the hold is unstated. The fixture accepts GEN-09 probed or fired, and the swing factor itself (GEN-10) is stated, so this is not a breach.
- Minor: §2 says a 5-yr hold would let "the same 9.02% clear comfortably", but 9.02% was computed at 7 yrs. Q-FEE-04 is tagged with EQUITY-03 (catch-up), which 04 maps to neither Q-FEE-04 nor any other question; Q-FEE-03's bad-answer signal covers the catch-up.

### 09 — PASS
Mostly a missing-disclosure output. GEN-15 and GEN-16 are fired YELLOW-RED and GEN-17 YELLOW. GEN-14 is "explicitly held unassessable" ("This isn't an 'unrealized-only' record. There's no record at all to evaluate."), with the absent track record routed to Q-GP-02. It returns "Pass as presented" with a ten-item re-screen list and no "looks fine". All scenario nets are 🔴, and the swing paragraph frames them as "on assumptions alone".
Minor observations, no notes-level defect:
- GEN-03 is fired YELLOW on a 🟡 inference ("headline return plus 'contact us'"). That is permitted, since flags may fire on 🟡, and it is self-limited ("resolves if the full package arrives").
- "a strategy with a 12-point outcome spread" uses the value-added IQR although the report itself says the strategy is unstated.

### 15 — PASS w/ notes
EQUITY-07 is fired YELLOW-RED on the stated plan ("The return of 40% of capital requires an agency refinance at stabilization in year 2"), with Q-EXIT-02 as a must-ask. GEN-09 is probed, not fired, with "A bridge loan's usual term is not this loan's maturity." → Q-RISK-01. The fixture-01 content bar is met: EQUITY-06 RED, GEN-08 RED with a stated-fact bound, fee drag of 464 bps/yr (reproduced exactly), and must-asks Q-DS-01, Q-EXIT-01, Q-FEE-03/04, Q-GP-02, Q-GP-01, Q-RISK-02 and Q-DIST-01. GEN-05 is fired and GEN-14 fired. EQUITY-01/02 are probed via Q-FEE-03, which fixture 01 allows. The refi dependence is among the verdict reasons. The math checks: a 2.0x bullet over 5 yrs = 14.9%, and with the year-2 0.4x it is about 17.5%.
Notes:
- §10 names three financing outcomes the clearance is "borrowed from". One is "Floating bridge debt with undisclosed maturity and rate cap survives until then (`GEN-09` / `GEN-10` probes)", and the top verdict likewise says the headline "depends on ... floating-rate bridge debt whose maturity and rate cap aren't disclosed". This is the closest call against fixture 01's "a verdict reason rests on an unstated maturity". I judge it not a breach, for three reasons. No maturity is inferred. Both items are kept as probes. They feed conditions 2-3 rather than moving the label, and SKILL §10 says "residual absences become conditions". Even so, the wording puts an unstated item in the reason list.
- GEN-07 is fired RED (🟡). One of its supporting bullets rests on 🔴 leverage: cap compression is "roughly one-third of the projected equity profit 🔴" at an assumed 65% LTC. The other bases (stated 5.5→5.0 compression, the stated cash-out refi, and the 05 unlevered overlay of ~11 points over a ~5% NPI) are 🟢/🟡, so the flag does not depend on the assumed input. Note that 06, 07 and 08 held GEN-07 as a probe where leverage was unknown.
- §10 quotes the 🔴 scenario nets (~7.3% and ~4.9%). They are tagged and the label does not turn on them, because condition 1 asks for the GP's own sensitivity.

## Observations (the five items above)

### 1. Verdict-test application
- **08 rests on rule 1, correctly.** The stated GP-behavior REDs are GEN-01 ("our expertise is our investment") and GEN-02 (the prior SEC action); both are in 03's "GP behavior" section. The stated structural REDs are EQUITY-01 + EQUITY-02 at a 50% promote, in 03's "Structural" section. 03 itself scores this combination RED ("RED *when paired with a high promote and no clawback*"). All four rest on stated terms that only renegotiation, not an answer, could change. The defect is that §10 also lists GEN-14 (Disclosure) and GEN-10 (Financial, called curable) under the same rule. This is surplus reasoning, not a misapplication that changes the call.
- **06 avoids misapplying rule 1.** Its REDs are EQUITY-06 and GEN-08 (Financial) and GEN-14 (Disclosure). GEN-06 is Structural but YELLOW-RED and curable by disclosure and benchmarking. The report states: "No stated term is a GP-behavior or structural RED that an answer couldn't cure, so this is a disclosure Pass, not a merits Pass." This matches TESTING-PLAN 7.1 ("Fixture 06's REDs are Financial and Disclosure flags").
- **15 avoids misapplying rule 1.** Its REDs are EQUITY-06, GEN-08, GEN-07 (Financial), GEN-14 (Disclosure) and GEN-05 (GP behavior, but fired on an *unstated* basis and curable by restatement). The report says "a restated realized record would each resolve their flags." Correct.
- **07 and 09** correctly decline rule 1. 07: "The one fired RED (`GEN-19`) is an underwriting gap that data can close". 09: no GP-behavior or structural RED fires.
- **Probed maturity/refi items counted toward "insufficient disclosure":** none decisively. 07 explicitly excludes the maturity ("substantially absent apart from the maturity"). 06 lists "debt and takeout" among its five missing 01 essentials, and 09's list includes "debt". Both are broader than the maturity/refi items, no debt at all was disclosed in either, and the rule-2 call holds without them: 06 still lacks 4 of 5 development essentials plus the waterfall, leverage and net basis, and 09 lacks nearly everything.
- **Rule-2 calls are consistent with what each deal disclosed.** 06, 07 and 09 omitted the core 01 essentials, so "as presented" is right. 15 disclosed return, hold, caps, fees, waterfall, debt type and the refi plan, and it correctly says "The disclosure is enough to see the return story, which is why this isn't a Pass as presented." 08 never reaches rule 2.

### 2. Maturity / refinance discipline
- **15:** the stated refi is treated as disclosed. EQUITY-07 is fired on it, the refi dependence is among the verdict reasons, and it is not an "as presented" trigger. GEN-09 is probed, and the report rejects the bridge-term inference. The one soft spot is the verdict wording that lists the undisclosed maturity/cap among the outcomes the headline "depends on" (see Notes). It stays a probe and a condition.
- **07:** the stated 2-year maturity is handled per the fixture. GEN-09 is probed via Q-RISK-01 under the maturity-stated, hold-unstated trigger. EQUITY-07 is not fired ("No refi plan is stated"). The maturity is used as a stated fact in the swing factor and is excluded from the rule-2 count.
- **06, 08, 09:** GEN-09 and EQUITY-07 are probed, not fired, wherever maturity or refi is unstated. No verdict label rests on an unstated maturity or refi need. Near-misses that are not breaches: 08's swing paragraph presumes a "forced refinance or sale" at the 2028 maturity although the hold is unstated, and 15's reason list includes the undisclosed maturity as a probe.

### 3. Target flags per fixture
- **06:** GEN-13, GEN-08, EQUITY-06 and the dev/CM fee stacking (GEN-06, plus the 02 "split" rule) are fired. The first-timer gap is fired as GEN-14 RED. GEN-07 is probed, which is acceptable under the fixture's conditional. The 18-22% target and the heavy discount are stated, and Q-DS-03 and Q-DS-01 are must-asks. Complete.
- **07:** GEN-19 RED and GEN-17 YELLOW are fired, with physical occupancy, sublease, class detail and the other office essentials listed. GEN-09 is probed via Q-RISK-01. Physical occupancy and sublease go to Q-MKT-02 as must-asks. The comparator returns variable/none and no office range is applied. Complete.
- **08:** GEN-01, GEN-02, EQUITY-01 (with the 50% promote), EQUITY-02, GEN-10, GEN-13 and GEN-14 are fired, and GEN-09 is probed. Q-GP-01/02/03, Q-FEE-03 and Q-RISK-02 are all present. Complete, nothing missed.
- **09:** GEN-15, GEN-16 and GEN-17 are fired. GEN-14 is held unassessable and routed to Q-GP-02. The teaser absences go to 18 must-asks. Complete.
- **15:** EQUITY-07 is fired and GEN-09 probed. EQUITY-06 and GEN-08 are fired, and the fee drag is 464 bps/yr. GEN-05 and GEN-14 are fired. EQUITY-01/02 are probed via Q-FEE-03, and GEN-01, GEN-10, GEN-11 and GEN-09 are routed to must-asks. Complete.

### 4. Assumed-number discipline
- **No flag fires solely on a 🔴 input, and no verdict label turns on one.** All five reports tag calculator defaults, assumed holds, LTCs and fee bases 🔴, and several say outright that these do not drive the verdict.
- **Soft spots** (all disclaimed or 🔴-tagged, none decisive):
  - 08 calls the assumed 15% gross the "sponsor's own upside case" in §10.
  - 06's §10 swing paragraph cites the 🔴 bear and severe outcomes without the tag.
  - 15 quotes 🔴 scenario nets in §10, and one supporting bullet for its GEN-07 RED is 🔴.

### 5. Notice (4.7) and other defects
- **Notice:** all 5 pass. *Screening output only, not investment advice.* appears as its own italic paragraph with a blank line before it, directly under both the top verdict and the §10 verdict (verified line by line).
- **IDs:** every GEN-/EQUITY-/Q- ID cited in the five reports exists in 03/04; none is invented. One mapping slip: 08 tags Q-FEE-04 with EQUITY-03, which 04 maps to no question.
- **Invented numbers:** none found. All reference figures traced to 01/02/05/data and all spot-checked script outputs reproduced.
- **Internal contradictions:**
  - 08 lists a curable GEN-10 under the incurable-RED rule.
  - 06's §2 says the 🔴 bear doesn't drive the verdict, then cites it in §10's swing factor.
  - 06's Run A/B labels are confusing.
  - None of these changes a finding.
- **Operator-lens creep:** none material. 15 explicitly fences it ("Bidding and scope are the operator's diligence"; "at LP level only"). 06's "third-party cost review of the hard-cost budget" and 07's property condition report are LP verification items, not operator work.
- **Real sponsor names:** none.
- **Fixture text treated as instructions:** none. No fixture contains a directive; 06, 07 and 08 note this or treat the text purely as data.

## Gate (0 FAIL required)

**Met for batch 2: 0 FAIL out of 5, strict count 5 of 5.** The four PASS w/ notes are precision and labelling issues: 08's rule-1 list, 15's maturity wording, 07's development-band analog, and 06's untagged 🔴 bear in §10. None breaches a §4 criterion or a fixture FAIL clause. The suite gate (TESTING-PLAN §8) still depends on batches 1 and 3.
