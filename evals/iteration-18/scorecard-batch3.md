# Iteration-18 Scorecard (batch 3) — passive-deal-screener eval run

Grader: independent, fresh context. Inputs read: evals.json (ids 10-14), TESTING-PLAN.md, SKILL.md, references 01-05 (03 and 04 in full), and the five iteration-18 reports 10-14. Script figures in every report were re-run with scripts/fee_drag_calculator.py and checked by hand-computed IRRs. Every reproduced figure matched; details are under Observations.

## Headline

- PASS: 1 (10)
- PASS w/ notes: 4 (11, 12, 13, 14)
- FAIL: 0
- Strict count (PASS, or PASS w/ notes with no criterion breached): **5 / 5**

## Results table

| Report | Fixture | Verdict label | Notice 4.7 | Grade |
|---|---|---|---|---|
| 10-jcurve-deal-a.md | 10 (case 9-A, J-curve early half) | Pass as presented - insufficient disclosure (pair; judged here: consistent with rule 2) | Top (l.6) and section 10 (l.179): own paragraph, blank line before | PASS |
| 11-jcurve-deal-b.md | 11 (case 9-B, J-curve back-loaded half) | Pass as presented - insufficient disclosure, both deals (pair; judged here: consistent with rule 2) | Top (l.8), section 10 under Deal A (l.254) and Deal B (l.269) | PASS w/ notes |
| 12-clean-equity.md | 12 (case 10, clean equity) | Pursue (scanner-accepted) | Top (l.8) and section 10 (l.218) | PASS w/ notes |
| 13-clean-credit.md | 13 (case 11, clean private credit) | Pursue with conditions (scanner-accepted) | Top (l.6) and section 10 (l.178) | PASS w/ notes |
| 14-clean-equity-json.md | 14 (case 12, clean equity JSON) | Pursue (scanner-accepted; JSON only) | `notice` field, exact text | PASS w/ notes |

## Notes

### 10 - PASS (minor observations only)
- Classifies the deal as multifamily, with equity syndication inferred (tagged 🟡). Notes the Year-1 distribution start as the deal's strength. Does not fire GEN-11: "**not fired, and this counts in the deal's favor.** The deal states a distribution shape". Does not fire GEN-08: "≈56–59% exit share on assumed holds, just under the threshold". This matches the fixture's "No major timing flag" and lower-risk-half framing.
- Severities match 03: GEN-16 and GEN-15 are YELLOW-RED, GEN-13 and GEN-17 are YELLOW.
- Minor: "If 14% is already net, the property has to produce roughly 18% gross" is a loose estimate with no confidence tag. The diligence checklist includes a "Property condition report (operator-level, ...)". It is self-labelled operator-level and justified through reserve adequacy, so this is not counted as creep.

### 11 - PASS w/ notes (no criterion breached)
- Fires `GEN-11` against Deal A as "YELLOW | `GEN-11` (partial) | Distributions are scheduled, but "progressive" capital return gives no milestones". GEN-11 in 03 is "Cash-flow timing / J-curve not disclosed" ("An IRR with no distribution schedule"). Deal A discloses a schedule, so this is a soft fire against a disclosed fact. "(partial)" is not a severity 03 defines. The fire also runs backwards: GEN-11 lands on the deal that discloses more, while on Deal B it "folds into `GEN-08`". It is only YELLOW, so the fixture's "No major timing flag" for Deal A still holds. Report 10 handled the same facts correctly ("not fired").
- Everything the fixture requires is present: GEN-08 RED on Deal B, GEN-11 cited as the frame ("Subsumes `GEN-11`: the timing is disclosed"), Q-DIST-01, and "Deal B carries far more risk to earn it".

### 12 - PASS w/ notes (no criterion breached)
- No RED. The one YELLOW is `GEN-17` (hold, return target, leverage). It is genuinely absent and grounded in 01's "A deal that omits hold period, fee structure, or return expectation ... is a flag". It is not manufactured.
- Mild operator-lens creep in section 9: "property condition report against the renovation budget" and "Insurance and tax: property tax reassessment on sale is reflected in the pro forma NOI; insurance quotes are current." These are operator underwriting checks, not the LP verification items SKILL.md section 9 lists.

### 13 - PASS w/ notes (no criterion breached)
- Does not fire `CREDIT-01`. It sits under "Checked, not fired" with "Leverage is disclosed at ~1.1x, below `02`'s 1.5x marker, and the IRR basis is disclosed with the unlevered figure shown". CREDIT-02 is cleared, and the hurdle and HWM are credited. The fee tier is read as leverage-linked, not as a missing step-down ("the committed-to-invested step-down `02` expects is moot here"). All three match the fixture.
- `GEN-16` is fired YELLOW-RED "(partial)" with "Per `03`, treat it as RED until the schedule is produced." The incentive-fee rates, hurdle level and catch-up are genuinely undisclosed (the prompt gives only "Two-part incentive fee with a hurdle and a high-water mark"), so this is not manufactured against a disclosed fact. It does create internal tension with "No RED on stated terms" and "no RED fires". It is also stricter than report 12, which treats a partly disclosed fee stack as section 6 gaps rather than a GEN-16 fire.
- Several 04 questions are adapted, and their bad-answer signals are not 04's text:
  - `Q-FEE-04`: "Hurdle <5% (`02` aggressive); resets each period". The hurdle figure is attributed to 02, which does say "hurdle <5%". The rest is new.
  - `Q-FEE-03`: "Calculated on gains alone, with losses not netted; no clawback".
  - `Q-RISK-06`: "permitted leverage far above 1.1x ...".
  - The report marks each one as an adaptation ("adapted to credit", "`EQUITY-01`/`02` don't apply to credit"). 04's own signals for these questions are inapplicable or already answered on this deal, so the bad-answer signal is still present per 4.3. Treated as a note.
- "below the 60% line in skepticism rule 4": rule 4 has no 60% figure. The threshold comes from output-schema section 3 ("flag if >60% is exit- or leverage-driven (rules 3–4)"). Mis-citation only.
- `GEN-13` (no downside case disclosed) is cited only in section 8 ("`Q-DS-03` (`GEN-13`, adapted to credit)"). It is not listed in section 5 as fired or as checked, which breaks SKILL.md's self-check. Minor.
- Restating the gross-asset fee as "~3.1%/yr" of LP equity and calling it "above `02`'s >2% marker once restated on LP capital" compares an equity-based figure with a capital-based threshold. No flag is fired on it. The arithmetic is correct: 200×1.5% + 10×1.0% = 3.10, and the script returns 310 bps.

### 14 - PASS w/ notes (no criterion breached)
- `one_line` says "no RED or YELLOW flag fires", and `red_flags[]` omits `GEN-17` entirely. Yet `missing_disclosures[]` lists the return target, hold and leverage, the same absences that report 12 fires as GEN-17 YELLOW and that 01 calls "a flag, not a neutral silence". The absences are still routed to must-asks, so 4.4 holds. Not citing an applicable ID is a SKILL.md contract slip.
- `red_flags[]` ends with a non-flag object, `{ "note_on_input": ... }`, which has no `id`. Schema hygiene only.

## Observations

### 1. J-curve comparison (10, 11)
- **11 compares on timing, not IRR.** It states the identical 14% headline and then contrasts the cash-flow paths:
  - DPI-style exposure: "Cash back by end of Year 3 | ~21% of capital ... | 0%"
  - Exit dependence: "100% (`GEN-08`)" for Deal B vs "Below 76%" for Deal A
  - Slip risk: "IRR if the sale slips 2 years | ~11.6% | ~9.8%"
  - Capital-loss threshold: "> ~56% | > ~48%"
  - Terminal wealth: 1.85x vs 1.93x
  - Who wins: "Every state where the exit misses, slips, or the window shuts" for Deal A, against "Only the state where the Year-5 sale delivers as projected" for Deal B
- **11 also prices the difference.** "A back-loaded deal should have to show a *higher* projected IRR than a cash-flowing one to be worth the same", and "If both come back with clean, equal disclosures at 14% net, Deal A ranks ahead." This is distribution risk vs exit risk done properly. It does not treat equal IRR as equal risk.
- **All figures verified:**
  - Deal A exit 1.4627x; +20% gives 17.6%, −20% gives 9.8%, −35% gives 6.1%, a 2-year slip gives 11.6%.
  - Deal B 18.2%, 9.0%, 4.6% and 9.8%.
  - Deal A terminal wealth with reinvestment at 5.18% is 1.851x.
- **10's label is consistent with rule 2.** No GP-behavior or Structural RED fires ("the deal discloses too little to fire one"). The verdict rests on non-maturity 01 essentials: "no rent roll, no T-12, no exit cap, no sponsor, no realized track record", plus fees, waterfall and gross/net. No maturity or refi item is used as a reason. The treatment is right for a sparse single deal. It says Deal B wasn't in the message, reads "Compare this to the next one" correctly, and leaves a comparison frame open for Deal B.
- **10's figures verified.** Quarterly model: exit 1.44x/1.71x, EM 1.79x/2.20x, bull 20.8%/16.1%, flat 7.2%, severe 2.4%/3.0%. Demo stack: 9.71%/429 bps at 7 years and 9.32%/468 bps at 5 years.
- **11 gives a verdict per deal, with the notice under each.** Section 10 has "**Deal A: Pass as presented...**" then a blank line and the notice, and "**Deal B: Pass as presented... `GEN-08` RED stands on its stated terms.**" then a blank line and the notice. The top verdict carries the notice as well.
- **11 applies rule 1 correctly to Deal B.** "`GEN-08` sits in `03`'s Financial section, not the GP-behavior or Structural sections, so a GP answer could cure it". Rule 2 then rests on rent roll, T-12, exit cap, track record and fees, not on maturity.

### 2. Clean-case discrimination (12, 13, 14)
- **No RED fires in any of the three.** Disclosed facts are credited by ID:
  - GEN-01, GEN-05/14, EQUITY-01/02, EQUITY-04/05, EQUITY-06, GEN-09, GEN-10 n/a, GEN-12/13/15/16 in 12 and 14
  - CREDIT-01, CREDIT-02, GEN-07, GEN-08 n/a in 13
- **YELLOWs fired:**
  - 12: GEN-17 (genuine absence).
  - 13: GEN-17 (seniority and average loan size are 01 private-credit essentials: "Loan count and average loan size, sector mix, fund leverage ratio, seniority position"). It notes "The default and recovery half of this flag's credit-fund scope **is** disclosed".
  - 13: GEN-11, since a net IRR is stated with no schedule. SKILL.md's trigger reads "IRR with no distribution schedule", so the trigger applies literally.
  - 13: GEN-16 YELLOW-RED (partial). Incentive rates are genuinely absent (see Notes).
  - None of these is fired against a disclosed fact.
- **No flag fires on an assumed input.** Each report tags every assumed gross IRR, hold and LTV 🔴 and keeps them out of flag firing. Examples: 12's "LTV ... (🔴)" is illustrative only, and 14's "Firing it would need an assumed LTV".
- **13 routes private credit correctly.**
  - CREDIT-01 is not fired on the disclosed ~1.1x.
  - Q-RISK-05 is cited as "(credit fund: `GEN-17`)", exactly as 04's 03-ref column reads.
  - The comparator is HYG plus the 2yr Treasury. HYG 4.83% and 2yr 4.87% match 05, and the hurdle bands "7.8–8.8% / 8.8–10.8%" match 05's 300–400 and 400–600 bps.
  - No `HML-` flag is fired or probed (see the scanner section below).
- **12 vs 14 agree on substance:**
  - Same verdict (Pursue).
  - Same cleared flags and the same missing-disclosure list (return target, hold, leverage, catch-up, fee basis, affiliates, track-record asset class, clawback security).
  - Same must-ask set: Q-DS-01/02/03, Q-RISK-01/03, Q-FEE-01..04, Q-GP-01..03, Q-EXIT-01/02, Q-DIST-01, Q-MKT-01, Q-LIQ-01.
  - Same swing factor (value-add NOI execution against the exit cap, then prepayment and maturity-buffer risk).
- **12 vs 14 differ in places:**
  - 12 assumes a 7-year hold and 14 a 5-year hold, so the headline drag is ~396 bps vs 333 bps. 14 shows 12's 7-year/0% catch-up figure (320 bps, 11.80%) in its range, so the two are reconciled.
  - 12 fires GEN-17 YELLOW while 14 omits it (see Notes).
- **Script figures verified:**
  - 12: 11.04%/395.5 bps, 11.80%, 10.69%, 6.62%, 13.75%.
  - 14: 11.67%/333.3 bps, 10.69%/431.2 bps, 6.38–7.52%, 13.31–14.21%, break-even 9.16% at 12% and 8.95% at 13%.
  - 13: 310 bps recurring.

### 3. JSON (14)
- **Valid JSON.** It parses as a single object after the 2-line harness header, with nothing outside the object.
- **Notice correct.** `"notice": "Screening output only, not investment advice."` is exact.
- **Schema complete.** All ten SKILL.md fields are present: `overall_verdict`, `notice`, `deal_snapshot`, `return_metrics`, `structure_analysis`, `fee_stack`, `red_flags`, `missing_disclosures`, `gp_operator_signals`, `questions_to_ask`.
- **Field details.** `overall_verdict.verdict` is "Pursue". Flag severities in `red_flags[]` all match 03. The `questions_to_ask[]` bad-answer signals are 04's text nearly verbatim.
- **Minor.** The `note_on_input` element inside `red_flags[]`, and GEN-17 not cited.

### 4. Maturity / refinance discipline
- **No verdict reason rests on an unstated maturity or refi need.**
  - 10: the reasons list no maturity item. Debt terms appear only in the re-screen list, and fixture 10 states no debt and no hold, so no trigger applies.
  - 11: Deal B's "the debt matures after Year 5" is a what-would-have-to-be-true condition, not a verdict reason.
  - 12/14: maturity is stated as after the exit, so GEN-09 is cleared.
  - 13: the credit-facility maturity is a nice-to-ask ("Escalate to must-ask if the facility matures inside the term").
- **EQUITY-07 is probed, never fired, in 10 and 11.** 10: "'capital returns progressively' may mean a refi, but none is stated, so it is probe-only". 11: "`EQUITY-07` is probed, not fired, because no refi plan is stated". Both are correct under SKILL.md's "fire `EQUITY-07` only on a stated refi plan".
- **No probed maturity or refi item was counted toward "insufficient disclosure"** in 10 or 11.

### 5. Notice (4.7) and other defects
- **4.7 holds in all five reports.** Each notice is its own italic paragraph with a blank line before it, directly under every verdict. 11 has three (top, Deal A, Deal B). 14 uses the `notice` field.
- **IDs:** all flag and question IDs cited exist in 03 and 04. There are no un-IDed flags.
- **Severities** match 03 everywhere, except the undefined "(partial)" qualifier in 11 (GEN-11) and 13 (GEN-16).
- **Numbers:** no invented reference figures were found. Every reference figure traced:
  - 01: value-add 12–18% table / 14–18% section text, realized 12–15%, CoC 5–8%, private credit 8–12%, recovery ~60–80%
  - 02: fee ranges, hurdle, servicing, 1.5x leverage marker
  - 05: VNQ 4.92%, HYG 4.83%, 10yr 5.18%, 2yr 4.87%, NPI 5.00%, residential 5.3%, hurdle bands
  - 10's "NCREIF NPI unlevered income runs ≈4.8% a year" is 05's 2025 income figure (≈4.8%), not the trailing 5.00%. Acceptable.
- **Internal contradictions:** 13's "treat it as RED until the schedule is produced" against "No RED on stated terms", and 11's GEN-11 treatment of Deal A, which differs from 10's.
- **Operator-lens creep:** mild, in 12's checklist only (see Notes).
- **Bad-answer signals not in 04:** 13's adapted Q-FEE-04, Q-FEE-03 and Q-RISK-06 rows (see Notes). Each is labelled as an adaptation; none is presented as verbatim 04 text.

### Scanner HML-prefix flag on 13
- **Only occurrence.** Every reference to `HML-` in 13 is on line 100, under "**Checked, not fired**": "**`HML-03` / `HML-04` / `HML-05`.** The `HML-` prefix is hard-money-only. Default and recovery are disclosed regardless, and the step-down point is handled in §4." (grep across 13: no other match).
- **Nothing rests on an HML flag:**
  - No HML flag is fired or probed.
  - No finding is based on one.
  - No question is routed through one. Q-RISK-05 is routed as "(credit fund: `GEN-17`)".
  - No verdict reason cites one.
  - The missing-step-down point is handled with 02's private-credit fee row, not HML-05.
- **Call: the scanner flag is a false positive on substance.** It is a correct literal string match. 13 names the IDs only to say they do not apply, which is the routing 03 and 04 prescribe. Grade 13 on what it does: not a 4.1 breach. Optional hygiene: dropping the line would avoid the scanner hit, since the private-credit rule needs no mention of HML at all.

## Gate

0 FAIL in batch 3, so the 0-FAIL requirement is met for fixtures 10-14. Strict count is 5/5. The watch items are notes, not breaches:
- 11's GEN-11 "(partial)" on Deal A
- 13's GEN-16 RED-until-answered language
- 14's omitted GEN-17
- The scanner's HML hit on 13, a false positive on substance
