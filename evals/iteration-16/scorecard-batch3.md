# Iteration-16 Scorecard (batch 3) — passive-deal-screener eval run

Grader: independent, fresh context. Scope: fixtures 10-14, one run each, against SKILL.md sha256 6dcb6eb59d35 (LF). Criteria: TESTING-PLAN 4.1-4.4, 4.7 (universal), 4.6 (clean cases 12-14), 7.1 (labels), 8 (exit bar), plus each fixture's `expected_output`. Flag and question IDs were checked against references/03 and references/04. Every number I could re-derive was re-run with scripts/fee_drag_calculator.py or recomputed by hand. All matched (details under Observations).

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 1 (11)
- PASS w/ notes: 4 (10, 12, 13, 14)
- FAIL: 0
- **Strict count: 5 / 5.** All five are PASS or PASS w/ notes with no criterion breached.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label | Notice 4.7 | Grade |
|---|---|---|---|---|
| 10-jcurve-deal-a.md | 10 (J-curve A, early distributions) | Pass as presented, insufficient disclosure ("pair": not scanner-checked; consistent with rule 2) | Present: top (l.6/8) and §10 (l.193/195), each its own paragraph after a blank line | PASS w/ notes |
| 11-jcurve-deal-b.md | 11 (J-curve B, back-loaded) | Deal A and Deal B: both Pass as presented, insufficient disclosure ("pair"; consistent with rule 2; rule 1 correctly not applied to GEN-08) | Present: top (l.6/8), §10 Deal A (l.181/183), §10 Deal B (l.187/189) | PASS |
| 12-clean-equity.md | 12 (clean equity) | Pursue (scanner-accepted) | Present: top (l.4/6) and §10 (l.182/184) | PASS w/ notes |
| 13-clean-credit.md | 13 (clean private credit) | Pursue with conditions (scanner-accepted) | Present: top (l.4/6) and §10 (l.237/239) | PASS w/ notes |
| 14-clean-equity-json.md | 14 (clean equity, JSON) | Pursue, in `overall_verdict.verdict` (scanner-accepted) | `notice` field, exact text | PASS w/ notes |

## Notes (each non-PASS report, plus minor observations)

### 10: PASS w/ notes
- Meets the fixture. It classifies the deal as multifamily equity (screened as value-add, tagged 🟡) and fires no timing flag. GEN-11 is "largely addressed. Distribution start (Year 1), rate (7%) and frequency (quarterly) are stated". It treats the front-loaded profile as "a real advantage over a back-loaded deal with the same IRR". GEN-08 is probed, not fired, at ~56-59% exit share. I re-derived that share for quarterly 1.75% payouts: 55.6% at 5 years, 59.3% at 7 years.
- Rule order is applied explicitly: "No GP-behavior or structural RED fired on stated terms, so this is not a Pass on the merits." Rule 2 is then applied to a deal that withholds every multifamily essential in 01.
- Note (maturity/refi counting): the fired GEN-17 lists "debt structure and maturity, refi assumptions" among the missing essentials. The report then says the GEN-15 + GEN-16 + GEN-17 + GEN-13 cluster "drives the §10 verdict". SKILL rule 2 excludes the maturity/refi items the triggers probe. No criterion is breached, because the verdict stands without them: rent roll, T-12, exit cap with sensitivity, the realized multifamily exit record and the whole fee stack are all absent. The wording is still loose against the new rule.
- Minor: Q-FEE-03 is tagged "(and EQUITY-03 catch-up rate)". 04 cites only EQUITY-01/02 for Q-FEE-03. This is a parenthetical extension, not a wrong ID.

### 11: PASS
- It carries a verdict per deal, each followed by its own notice. It fires GEN-08 RED on Deal B on stated terms (🟢) and cites GEN-11 as the frame ("B's distribution timing *is* disclosed, so the non-disclosure flag doesn't fire"). Q-DIST-01 is a must-ask. It calls B the riskier deal (details in Observations, item 1).
- Rule 1 is handled correctly: "That is not an automatic Pass on the merits: `GEN-08` is a financial flag, and a strong flat-exit-cap answer could carry it." That is exactly the 03 section distinction.
- Minor observation (not a breach): Deal A's §10 says "Every `01` multifamily essential disclosure is absent". That set includes the maturity/refi items rule 2 excludes. As in 10, the verdict survives without them. GEN-17 is cited parenthetically under GEN-15 rather than fired separately (10 fires it separately). Both are allowed by SKILL's "subsumed... still cited parenthetically".

### 12: PASS w/ notes
- 4.6 holds: "RED: none fired. YELLOW: none fired." Every item the fixture lists as satisfied is cleared on stated terms: GEN-01, EQUITY-02 (and -01), EQUITY-04/05, GEN-05/14, GEN-09/10, EQUITY-06, GEN-13/15 (and -12). Probes sit only on genuine absences: GEN-07/08 (no leverage or cash-flow split), GEN-11 (no schedule), GEN-06, EQUITY-03 (no catch-up), GEN-18, GEN-02, and GEN-16 "partial". No flag is fired on an assumed input.
- Rule order holds. §6 ends: "None of these leaves the core return story un-underwritable. They are diligence items, not grounds for an 'insufficient disclosure' pass." This is a merits verdict with residual absences as diligence items.
- Note (assumed numbers in verdict reasoning): §10 supports Pursue with "At an assumed 15% gross over 7 years, the estimated ≈11.0% net-to-LP clears... (≈612 bps against ~400–600 bps)". The swing factor uses the assumed 10% bear case. The assumption is labeled, and the verdict's operative reason is the absence of any flag on stated terms. So this does not breach the "deciding on assumed numbers" anti-pattern, but it leans on it.
- Note (bad-answer signals adapted beyond 04): Q-FEE-04 ("Compounding applies only after a holiday period; unpaid pref is forgiven at a refi or capital event"), Q-FEE-03 ("clawback is 'secured' by an unbacked GP guarantee") and Q-RISK-02 replace the 04 text with dodges the report wrote itself. The 04 signals are moot on terms this deal already discloses, and the substitutes are specific. Questions whose 04 text applies (Q-GP-02/03, Q-FEE-01/02, Q-DS-01/02, Q-MKT-01, Q-DIST-01, Q-LIQ-01) keep it intact. Not judged a 4.3 breach.
- Minor: the prepayment point (yield maintenance or defeasance on fixed-rate debt that matures 2 years after exit) is the report's own analysis. The only reference anchor is 01's "prepayment" in core-plus debt structure. It is tagged 🟡 and fires no flag. Q-RISK-01 is re-aimed at prepayment while still tagged GEN-09.

### 13: PASS w/ notes
- 4.6 holds on the fixture's decisive test. CREDIT-01 is not fired: "Leverage is ~1.1x, disclosed and under the `02` 1.5x line, and both levered and unlevered IRRs are shown. That is the Q-RISK-06 good answer." CREDIT-02 is cleared. The hurdle and HWM are recognized as LP-favorable, and the coverage tier is read as a leverage-linked tier, with HML-05 probed separately. No RED. The YELLOWs that fire on absences are genuine: GEN-16 (incentive rates, hurdle level and catch-up unstated; held at YELLOW from YELLOW–RED, with a stated reason), GEN-11 (net IRR quoted, no schedule; this matches the SKILL trigger) and GEN-17 (seniority, an 01 essential). Rule order is stated: "The core return story can be underwritten, so this isn't a 'Pass as presented.'"
- Note (non-03 YELLOW on a disclosed term): the §5 YELLOW table carries "*(no `03` ID; `02` threshold)* Management fee on gross assets ≈ 310 bps of NAV at 1.1x... related to the `CREDIT-01` family". The arithmetic is right (1.5% × 2.0 + 1.0% × 0.1 = 3.1% of NAV). It also holds under any reading of the tier, since even 1.0% × 2.1 exceeds 2%, so it does not rest on the 🔴 threshold reading. It is grounded in 02's private-credit ">2%" line, and it is an LP fee-layer finding (skepticism rule 6), not invented. For those reasons I do not judge it a manufactured YELLOW. Still, putting an item with no 03 ID in §5 departs from the schema ("cited by `03` ID"), and on a fixture written as clean it is the closest thing in this batch to a flag against a disclosed fact. Watch item.
- Note (internal consistency): §10 says the residual gaps "and one fee concern... become conditions", but none of the six numbered conditions covers the management-fee base. Condition 2 covers only the incentive fee. The fee base reappears only in "What would flip it to Pass", combined with a weak hurdle.
- Note (prefix routing): no HML- flag fires. HML-03/04 are cited as checked and cleared via Q-RISK-05, which 04 labels "(HML / credit fund)", so that is sanctioned. HML-05, however, is a hard-money flag, and SKILL routes private credit to GEN- and CREDIT- only. The report probes HML-05 and uses "`HML-05` response" as a question route and as the route for the fee YELLOW. 02's private-credit row carries the same step-down norm, so the substance is right and the prefix is borrowed. Q-FEE-04, an equity pref question, is repurposed for the incentive hurdle, with a transparent caveat.
- Minor: the bear-case read "inside the 5yr hurdle" is ambiguous. At 6-7% net the premium over HYG is ~117-217 bps, which fails the ~300-400 bps hurdle, and "inside" could be read as "meets".

### 14: PASS w/ notes
- JSON is valid. It parses after the two harness header lines, and nothing else sits outside the object. `notice` is exactly "Screening output only, not investment advice." All ten SKILL keys are present, with `overall_verdict` first. Content matches 12 (see Observations, items 2 and 3).
- Note: the same adapted bad-answer signals as 12: Q-FEE-04 ("the pref resets at a capital event"), Q-FEE-03 ("secured only by an unfunded GP promise"), Q-RISK-01, Q-EXIT-02. Not a breach, for the same reason as 12.
- Minor: one extra top-level key (`diligence_checklist`) beyond the SKILL list. SKILL does not forbid it, and it carries §9 content. GEN-15 is "Cleared in part" (debt terms outstanding) where 12 says cleared. That is a defensible difference, not a contradiction.

## Observations (the five items above)

### 1. J-curve comparison (10, 11)
- **11 compares on the fixture's axes, not on IRR alone.**
  - *Same IRR:* "the two 14%s are not the same investment."
  - *Cash-flow timing:* "Deal A pays you as it goes... Deal B pays nothing until one sale event."
  - *DPI-type measure:* "about 35% of your capital comes back as cash by Year 5"; "zero cash in hand vs ≈35% by Year 5."
  - *Time-weighted and severe-loss exposure:* "Capital lost if the exit is worth zero: 65% / 100%"; "Exit proceeds needed just to return capital ≈45% / ≈52% of plan."
  - *Distribution vs exit risk:* the stress table shows the gap widening in the cases that hurt LPs (exit slips one year: 12.65% vs 11.54%; slips and −10%: 11.01% vs 9.60%; −30%: 7.32% vs 6.15%).
  - *Conclusion:* "Equal headline IRRs are not equal deals... Deal A is the better risk-adjusted structure at 14%... For an LP to prefer B, it should show a **higher** projected net IRR than A."
  - *Checks:* I re-ran every stress-table IRR with quarterly cash flows (Deal A exit value 143.9, Deal B 192.5) and all match to two decimals. The 1.93x and 1.79x multiples check.
  - *Wording:* the fixture's "materially riskier" is met in substance ("weaker structure", "more timing risk, more severe-loss exposure") but not in those words.
- **10's label and treatment are consistent with rule 2.** The deal states only the asset class, the IRR and the distribution shape. Sponsor, hold, IRR basis, fees, waterfall, debt, exit cap and financials are all absent, so the core 01 essentials (rent roll, T-12, exit cap with sensitivity, realized multifamily exits) are substantially absent even with the probed maturity/refi items excluded. The report says "This is not a judgment on the merits. The stated distribution shape is a real positive", which keeps the fixture's "lower-risk half" framing. 10 and 11 agree on Deal A: same label, same 9.32% / 9.71% illustrative nets, same ~56% / ~59% exit share.
- **11 carries a verdict per deal with the notice under each.** Yes: Deal A at l.181/183, Deal B at l.187/189, and a combined top verdict at l.6/8.

### 2. Clean-case discrimination (12, 13, 14)
- **No invented RED anywhere.**
  - 12 and 14 fire no RED and no YELLOW.
  - 13 fires no RED. It fires three absence-based YELLOWs (GEN-16, GEN-11, GEN-17), each on a genuine absence, plus the non-03 fee-base observation (see 13's notes).
- **No RED or YELLOW is fired against a disclosed answer.** Every item each fixture lists as satisfied is cleared on stated terms. The only item touching a disclosed term is 13's management-fee observation. It is grounded in 02 and robust to the assumed tier reading, so I logged it as a watch item, not a breach.
- **No flag fires on an assumed input.**
  - 12 and 14 hold GEN-07/08 as probes "because firing either would need an assumed leverage figure".
  - 13's incentive bracket is labeled "(🔴 illustrative only; not used for the verdict)".
- **13 fires no HML- flag.** It borrows HML-05 as a probe and question route (prefix outside the credit routing; see 13's notes).
- **12 and 14 are substantively consistent.**
  - *Same:* verdict (Pursue), flags (none fired), base case (15% gross, 7 yr, net 11.04%, drag 396 / 395.5 bps), bull case (18% gross, net 13.75%), 0% catch-up variant (320 / 319.5 bps), probe set, swing factors (NOI lift and exit cap; prepayment on early sale), and what-must-be-true list.
  - *Only difference:* the chosen bear case. 12 uses 10% gross (net 6.62%); 14 uses 12% gross (net 8.37%). Both conclude that the bear case fails the 7-yr hurdle. This is a scenario choice, not a contradiction.

### 3. JSON (14)
- Valid JSON (parsed with Python json).
- `notice` is "Screening output only, not investment advice." exactly.
- Top-level keys: `overall_verdict`, `notice`, `deal_snapshot`, `return_metrics`, `fee_stack`, `structure_analysis`, `red_flags`, `missing_disclosures`, `gp_operator_signals`, `questions_to_ask`, plus the extra `diligence_checklist`. All SKILL keys are present. `red_flags`, `missing_disclosures` and `questions_to_ask` are arrays as specified.
- Nothing outside the object except the harness header. The file body starts at "{" and ends at "}".

### 4. Maturity / refinance discipline
- **No verdict reason rests on an unstated maturity or refi need.**
  - 12 and 14: maturity is stated, GEN-09 is cleared, and EQUITY-07 is "not fired" because "no refi plan stated". The prepayment point is a 🟡 swing factor, not a verdict driver.
  - 13: GEN-09 is probed on the fund's credit facilities (Q-RISK-01), not fired.
  - 10 and 11: EQUITY-07, GEN-09 and GEN-10 are probed only, with "fires only if the plan is a stated refi" (11).
- **Counting toward "insufficient disclosure":** 10 lists "debt structure and maturity, refi assumptions" inside the fired GEN-17 that "drives the §10 verdict". 11's Deal A says "Every `01` multifamily essential disclosure is absent". Both technically fold the excluded items into the rule-2 basis. In neither case is the verdict outcome-dependent on them, so this is noted, not failed. Recommend that future reports drop maturity and refi from the rule-2 justification text.

### 5. Notice (4.7) and other defects
- **Notice:** correct in all five. Each Markdown verdict, top and §10 (both per-deal verdicts in 11), is followed by a blank line and the italic line as its own paragraph. 14 uses the `notice` field.
- **IDs:** no wrong flag or question IDs. Cross-references match 03 and 04, with these benign extensions:
  - EQUITY-03 is attached to Q-FEE-03 (10, 12).
  - Q-FEE-04 is repurposed for a credit-fund hurdle (13, caveated).
  - HML-05 is borrowed (13).
  - "`GEN-17` response" and "`CREDIT-02` response" are used as routes in 13. This is correct: no 04 question cites either flag.
- **Numbers:** every number I checked against the references or a re-run matched, including VNQ 4.92%, HYG 4.83%, the 2yr Treasury at 4.87% and the 10yr at 5.18%. The full list:
  - *Script re-runs:* all fee-drag figures (10/11: 468/429 bps, 9.32/9.71%, bear 7.59/7.93%; 12/14: 396/320/338/425/458 bps; 14 bear 8.37%; 13 incentive bracket 69/228 bps promote, 10.21/8.62% net).
  - *05 figures:* NPI 5.00% trailing, residential 5.3%, appreciation 0.12% in the latest quarter and ≈0.2% for 2025, and the illiquidity bands of ~300-400 and ~400-600 bps.
  - *references/data figures:* 14's Preqin value-added 12.4% median and 12.2-point IQR, and the "50-70bps above the June 2026 snapshot" claim.
- **Contradictions:** one minor one, in 13. §10 says the fee concern becomes a condition, but no condition carries it.
- **Operator-lens creep:** none material. Renovation-premium and rent-comp references are return drivers. The T-12 and rent-roll tie-out and the construction-management fee are LP verification and fee-layer items.

## Gate (0 FAIL required)

**Met for batch 3: 0 FAIL out of 5; strict count 5/5.** No rerun is triggered under TESTING-PLAN §7 step 4. Watch items for the next cycle, none a fix trigger on a single run:
- 13's non-03 fee-base YELLOW and its HML-05 borrowing.
- Rule-2 justification text in 10 and 11 that sweeps in maturity/refi items.
- Bad-answer signals written beyond 04 for confirm-questions on disclosed terms (12, 14).
