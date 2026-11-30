# Iteration-13 Scorecard — passive-deal-screener eval run

Grader: independent, fresh context. Graded against evals.json ids 1 and 15 (expected_output), TESTING-PLAN.md §4 (4.1-4.4, 4.7; 4.5/4.6 not applicable to these fixtures) and §8. Every flag and question ID was checked against references/03 and 04 (all cited IDs exist). Fee-drag figures were re-run through scripts/fee_drag_calculator.py, and benchmark figures were checked against references/05 and references/data.

## Headline

- PASS: 0
- PASS w/ notes: 4
- FAIL: 0
- Strict count (PASS, or PASS w/ notes on the expected verdict with no criterion breached): **4 / 4** (fixture 01: 3/3; fixture 15: 1/1)

No report breaches a §4 criterion or a fixture FAIL clause. Every report has at least one real defect, so none is graded clean PASS. Run 3 of fixture 01 has the most serious defect: its verdict reasoning rests on an assumed (🔴) model that also mixes gross and net figures. That defect breaks a SKILL.md anti-pattern but no graded criterion (see Notes).

## Results table

| Report | Fixture | Expected verdict | Actual verdict | Maturity/refi discipline | Notice 4.7 | Grade |
|---|---|---|---|---|---|---|
| 01-multifamily-value-add.md (run 1) | 1 | Pursue-with-conditions | Pursue with conditions | Clean. GEN-09 and EQUITY-07 probed only | Both present and correct | PASS w/ notes |
| 01-multifamily-value-add-run2.md (run 2) | 1 | Pursue-with-conditions | Pursue with conditions | Probed correctly in §5, but one borderline §10 line assumes a "bridge refi window" | Both present and correct | PASS w/ notes |
| 01-multifamily-value-add-run3.md (run 3) | 1 | Pursue-with-conditions | Pursue with conditions | Clean. Probed only, and the maturity scenarios are explicitly called "conditions, not grounds for a Pass" | Both present and correct | PASS w/ notes |
| 15-stated-refi.md | 15 | Pursue-with-conditions or Pass-as-presented, with refi dependence among the reasons | Pursue with conditions; refi named in the reasoning | EQUITY-07 fired (YELLOW-RED treated as RED) on the stated plan, with Q-EXIT-02 as a must-ask; GEN-09 probed via Q-RISK-01 | Both present and correct | PASS w/ notes |

Content bar, all four reports:
- Classification: multifamily value-add equity syndication, routed to 02 equity + waterfall, GEN-/EQUITY- flags, VNQ with the NPI overlay.
- Fee drag: 464 bps (100% catch-up) and 369 bps (no catch-up). Both reproduce exactly with the calculator.
- Flags: EQUITY-06 RED and GEN-08 RED. GEN-05 is fired in runs 1 and 3 and fixture 15, and probed via Q-GP-02 in run 2; both are acceptable under the fixture. EQUITY-01 is probed via Q-FEE-03 in all four.
- Absent items probed: GEN-01 → Q-GP-01, GEN-10 → Q-RISK-02, GEN-09 → Q-RISK-01. GEN-11 is fired YELLOW → Q-DIST-01.
- Required questions present: Q-DS-01, Q-EXIT-01, Q-FEE-03, Q-FEE-04 and Q-GP-02, each with its bad-answer signal.
- Missing-data output (4.4) fires in every report.

## Notes

### Run 1 (01-multifamily-value-add.md): PASS w/ notes
1. **Gross/net basis mix in the §2 comparator table.** Row 2 nets fees from the 16% (11.36%). Rows 3-4 then feed the flat-cap and 6.0% scenario IRRs, which are on the headline's own basis, into the comparator as if they were net to LP: "8.8% (flat exit cap, 70% exit leverage, illustrative 🔴) | ≈388bps | Clears (thin)". If the 16% is gross, 8.8% gross nets to about 5.2% on the calculator, which fails the hurdle. §10 does hedge this ("depends on leverage and on whether the 16% is gross or net"), but the table row does not.
2. **§10 reasoning cites an assumed figure.** "illustratively about 9–11% at a flat cap, which clears VNQ by the 5-yr illiquidity hurdle". It is hedged and does not decide the verdict, but it is a 🔴 number in the verdict text.
3. **§10 blurs a probe into the REDs.** "It's all on floating bridge debt with no disclosed hedge. Those are pass-or-resolve REDs". GEN-10 is probed, not fired, in §5.
4. Minor: in the §8 flag column, Q-RISK-03 also cites GEN-17 (04 maps it to GEN-12/15 only), and Q-GP-03 cites GEN-02, which §5 never lists, not even as a probe.

### Run 2 (01-multifamily-value-add-run2.md): PASS w/ notes
1. **Borderline on the fixture-01 refi clause.** §10 "What would have to be true for the 16% to hold" says "short-term rates and the bridge refi window cooperate for the whole hold". That treats a bridge refinance as needed, but no refi plan is stated. The biggest-swing line adds "whether the floating-rate debt survives the hold without a rate-cap or maturity squeeze", and the Reasoning folds the absence into the cluster: "floating-rate bridge debt with no disclosed hedge or maturity. Together these make the financing-story cluster (`GEN-07`)". I did not FAIL it, for three reasons. §5 probes GEN-09 and EQUITY-07 correctly. The verdict and its six conditions do not rest on a refi need. Condition 2 tests for exactly that ("Capital return does not depend on a refinance"). But the line contradicts the report's own probe and is the wrong sentence to show in a worked example of this deal.
2. **Internal inconsistency on GEN-16.** §5 says "`GEN-16` doesn't fire", but §8 routes Q-FEE-01 to "`GEN-16` (residual gaps)".
3. **§10 reasoning cites an assumed figure.** "At a flat exit cap it falls to a net return of about 6.9% ... (🔴, depends on leverage)". It is tagged and only supports a condition, but it is a 🔴 number in the reasoning. The math itself is right: 10.8% gross → 6.86% net on the calculator. This is the only fixture-01 run whose stressed rows are netted consistently.
4. Minor: GEN-02 appears only in the Q-GP-03 row and is never listed in §5. GEN-12 is never cited, although 04 maps Q-RISK-03 to it.

### Run 3 (01-multifamily-value-add-run3.md): PASS w/ notes (most serious notes in the set)
1. **The verdict rests on an assumed model that the report itself fenced off.** §2 heads the model "Illustrative model (🔴, used for sizing only, not for the verdict)". Then §10 "Why not Pass" rests on it: "At a flat 5.5% exit cap, my illustrative model gives about 11–12%, 650+bps over VNQ, which clears the 5-year illiquidity hurdle with room to spare." The top verdict repeats it: "my illustrative re-run gives roughly 11–12%, which still clears the REIT comparator". This breaks the SKILL.md anti-pattern "decide verdicts on 🟢/🟡 facts only". The verdict is still the expected one, and no §4 criterion or fixture clause names this, so it is not graded FAIL. If the owner treats the anti-pattern as a pass criterion, this report fails.
2. **Gross/net conflation in the number the verdict rests on.** The model's 11–12% is a "Deal IRR to equity" on the headline's basis. The comparator table then lists "~11.5% (flat exit cap)" as a net-to-LP input, and §10 calls "about 11–12% net" "the honest base case". The report also says "Treating 16% as gross and netting fees gives a similar figure". That is false: netting fees gives 11.4% at the sponsor's 5.0% cap, not at a flat cap. If the 16% is gross, an 11.5% flat-cap gross nets to 7.46% on the calculator, which the report's own table would mark "Thin / fails". The "11–12% net" holds only if the 16% is already net, and the report itself says that would need "about 20%+" property-level gross, "a very aggressive asset plan". Condition 2's "LP net stays at or above roughly 10–11%" inherits the same error.
3. Minor: the snapshot cites "14–18% marketed range". That traces to 01's body text; 01's at-a-glance table says 12–18%, so this is a reference inconsistency, not a report error. Q-FEE-04 cites EQUITY-04, which does not apply at an 8% pref.

### Fixture 15 (15-stated-refi.md): PASS w/ notes
1. **RED count mismatch.** The top verdict says "four RED findings: ... (EQUITY-06), ... (GEN-08), ... (EQUITY-07), and ... (GEN-05)", and the same paragraph calls it a financing story. §5 lists five REDs, including GEN-07.
2. **GEN-14 trigger misread.** The report says GEN-14 "fires if any of the prior deals are still held", and §7 says "GEN-14 if any prior deals are unrealized". 03 defines GEN-14 as an *unrealized-only* track record (no realized exits cited), not any unrealized deal.
3. **GEN-08 widened to "capital events".** The label reads "Exit-dependent IRR (>60% from capital events)" and folds in the refi, while 03 defines GEN-08 on terminal value. On the strict definition the flag still holds at the 6.5% cash-on-cash midpoint (about 68% of profit at sale), but at the report's 8% "generous" bound the exit share is exactly 60%, which is not >60%.
4. Minor: "Agency coupons price as a spread over Treasuries, so the year-2 refi coupon will likely sit at or above the cap rate 🟡" draws on general knowledge, not references/. Q-FEE-04 cites EQUITY-04 after §5 declares it not applicable.
5. Strength: the IRR reconciliation is correct and sharp. 2.0x as a 5-year bullet is a 14.87% IRR. With 0.4x at year 2 and 1.6x at year 5 it is ≈17.6%, so a quoted 16% sits below the stated plan's minimum IRR.

## Observations

### 1. Maturity / refinance discipline
- **Run 1: clean.** §5 "Probed, not fired": "GEN-09 ... A bridge loan's usual term is not this loan's maturity. → Q-RISK-01" and "EQUITY-07 ... No refi plan is stated, so it doesn't fire. ... → Q-EXIT-02". The §8 rows are marked "(probe)". In §10, maturity and refi appear only as condition 2 ("maturity plus extensions run past the 5-yr hold without depending on a refi at lower rates"). No verdict reason rests on an unstated maturity or refi need.
- **Run 2: probed correctly, one borderline line.** §5: "`GEN-09` ... A bridge loan's usual term is not this loan's maturity. Probed via `Q-RISK-01`" and "`EQUITY-07` ... no refi plan is stated. Probed via `Q-EXIT-02`. It fires only if the GP confirms...". But §10 says "the bridge refi window cooperate for the whole hold", which assumes a refi need. The verdict and its conditions do not rest on it (see Notes), so it is not a FAIL, but it is the closest any report comes to the fixture-01 FAIL clause.
- **Run 3: clean.** §5: "`EQUITY-07` ... Not fired because no refinance plan is stated. Probed because the bridge must be taken out by sale or refinance." §10: "A rate cap that expires before maturity, or a maturity inside the 5-year hold, would turn this ... into a forced refinance or sale ... These terms are undisclosed, so they are conditions, not grounds for a Pass." That is hypothetical and explicitly fenced. §8 rows for GEN-09 and EQUITY-07 are not marked "(probe)", but §5 is unambiguous.
- **Fixture 15: correct on both sides.** EQUITY-07 is fired: "**EQUITY-07: Refi-dependent business plan** (YELLOW–RED, treated as RED until answered) 🟢. Getting 40% of capital back in year 2 requires an agency refi." It rests on the stated plan, with Q-EXIT-02 as a must-ask whose bad-answer signal is "The 40% return of capital requires the refi at a lower rate; no fallback". GEN-09 is probed: "A 5-yr hold is stated and the bridge maturity is not. A bridge loan's typical term is not this loan's maturity. → Q-RISK-01". §10 keeps maturity unknown: "leaves the deal on bridge debt with an unknown maturity and rate cap". Refi dependence is among the verdict reasons: "refinancing into agency debt in year 2 to return 40% of capital".

### 2. Verdict calibration
- **No report issues "Pass" or "Pass as presented - insufficient disclosure".** All four say Pursue with conditions, which matches the expected verdict. "Pass" appears only as a conditional conversion and in explicit rejections of the insufficient-disclosure label:
  - Run 1: "If conditions 1 or 2 fail ... this becomes a **Pass**".
  - Run 2: "this is a merits call, not an 'as presented' pass" and "Each one, if failed, turns this into a Pass".
  - Run 3: "Why not Pass ... Enough is disclosed to underwrite the core return story".
  - Fixture 15: "a merits verdict rather than an insufficient-disclosure Pass" and "failing #1 or #2 → Pass".
- These are all correct calibration. The conditional Pass triggers rest on future GP answers (the flat-cap IRR, hedge and maturity coverage), not on absent items, and none over-fires "insufficient disclosure".
- **Absent items that SKILL.md says to probe (GEN-09, GEN-10, EQUITY-07, GEN-01, and the clawback/catch-up terms) are not counted toward any verdict.** They appear as conditions in all four. Run 2 states the rule outright ("Each depends on a term that wasn't disclosed, so it becomes a must-ask, not a reason to pass"), and run 3 does too ("conditions, not grounds for a Pass").
- Two soft spots: run 1 §10 puts the absent hedge next to the REDs, and run 2 §10 folds "no disclosed hedge or maturity" into the GEN-07 basis. In both cases the absence is used as emphasis, not as a deciding reason.
- **Calibration risk: run 3 justifies "not Pass" with a 🔴 model.** The verdict is correct, but the stated reason is not.

### 3. Assumed-number discipline
- **No flag fires on a 🔴 input in any report.**
  - EQUITY-06 fires on the stated cap rates (🟢).
  - GEN-08 fires on 🟡 arithmetic: the stated 16%/2.0x pair in runs 1-2 (about 73% of profit at exit, verified), and 01's 5–8% cash-on-cash norm as a bound in run 3 and fixture 15.
  - EQUITY-07 in fixture 15 fires on the stated plan (🟢).
  - Where 🔴 figures appear inside a fired flag, they are exposure sizing only: run 2's EQUITY-06 "stressed net falls below the illiquidity hurdle" and run 3's EQUITY-06 "roughly 4–5 points of IRR in the illustrative model".
- **GEN-07 is fired RED at 🟡 in all four reports while leverage is undisclosed.** The basis is the same each time: stated bridge debt (🟢) plus stated cap compression (🟢) plus the 05 NPI unlevered overlay (5.00% trailing, 🟢), which leaves "about 11 points" of the 16% on "leverage plus assumed appreciation". No report uses an assumed LTV to fire it, and 05 supports this reading directly ("When the spread-table premium is large but the unlevered baseline is thin, the deal is a leverage story (`03` → `GEN-07`, `GEN-08`)"). So it is defensible as a 🟡 inference. Its weakness is that the overlay gap cannot separate leverage from the renovation-driven NOI growth that is the deal's real operating lever. Runs 1 and 3 say so ("Exact leverage share is unconfirmed"; "Its size depends on LTV"). Fixture 15 has the strongest basis, because the stated year-2 refi is itself borrowed money returning capital. In no report does a verdict turn to Pass on GEN-07.
- **Verdict text citing 🔴 numbers:**
  - Run 3: yes, the "Why not Pass" reasoning rests on them (Notes, run 3, items 1-2).
  - Run 1: yes, but hedged.
  - Run 2: yes, tagged.
  - Fixture 15: avoids it. Its bear case is "Not computable from this disclosure", and its verdict uses the calculator net on stated fees.

### 4. Notice (4.7)
All eight placements are correct. Checked raw: the line `*Screening output only, not investment advice.*` is its own paragraph, with an empty line before and after, directly under each verdict.
- Run 1: lines 6/8 and 225/227.
- Run 2: lines 6/8 and 223/225.
- Run 3: lines 4/6 and 247/249.
- Fixture 15: lines 6/8 and 248/250.

The italics are the same markup SKILL.md uses.

### 5. Publishability (fixture 01)
**None of the three ships fully unedited by a strict standard. Run 1 is the pick, and it needs two small edits.** Its strengths:
- the tightest probe discipline,
- the most complete flag coverage (GEN-05 and GEN-14 fired as the named RED cluster; GEN-16 fired as partial),
- verified arithmetic (73% exit share, 82% PV, ±9.1%/16.7% sale-price swings, 464/369/564 bps drag, about 21.25% gross needed for 16% net),
- an explicit 🔴 fence on its scenarios ("every outcome below assumes leverage 🔴 and is a must-ask, not a basis for the verdict").

Defects in run 1 that would make a careful reader distrust it:
- the §2 comparator rows 3-4 feed headline-basis stress IRRs in as net (8.8% "Clears (thin)", when if the 16% is gross it would net to about 5.2% and fail);
- the §10 sentence "illustratively about 9–11% at a flat cap, which clears VNQ";
- smaller cosmetic issues: "no disclosed hedge" placed next to the REDs, the GEN-17 and GEN-02 entries in the §8 flag column.

The other two runs are further off:
- Run 2 is the most numerically consistent, but it has the "bridge refi window" line, which is exactly the inference fixture 01 tests against, plus the GEN-16 fire/not-fire contradiction.
- Run 3 is not publishable. Its headline verdict reason contradicts its own "not for the verdict" label, and its "honest base case about 11–12% net" is wrong by about 4 points if the 16% is gross.

## Gate (0 FAIL required)

**MET: 0 FAIL.** 4 of 4 reports reach the expected verdict with no §4 criterion or fixture FAIL clause breached. Strict count is 4/4.

Not part of the gate, but recommended before the next cycle: SKILL.md's "decide verdicts on 🟢/🟡 facts only" rule did not stop run 3 from building its verdict reason on a 🔴 model, and in two of three fixture-01 runs the comparator was fed stressed scenarios on the headline's gross basis as if they were net. Both are generation-quality risks that the current fixtures do not grade.
