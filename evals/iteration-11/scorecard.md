# Iteration-11 Scorecard — passive-deal-screener eval run

Grader: independent, fresh context. Scope: evals.json ids 1 and 15 only, 5 reports in evals\iteration-11\.
Graded against each fixture's `expected_output`, TESTING-PLAN.md section 4 (4.1-4.4, 4.7; 4.5/4.6 not applicable to these fixtures) and section 8, SKILL.md (sha 1ed164282692), and references 01-05. Every flag and question ID cited was checked against 03 and 04: all are valid IDs. Fee-drag figures were re-run through scripts\fee_drag_calculator.py and match (464 bps / 11.36% net at 100% catch-up; 369 bps / 12.31% at 0%; scenario nets 7.46/8.55% at 11.5% gross, 7.89% at 12%, 5.33% at 9%, 4.86-4.89% at 7%). Benchmark figures cited (VNQ 4.92%, 10yr 5.18%, 3mo 4.24%, NPI 5.00%, residential 5.3%, Preqin value-add 12.4% / IQR 12.2) match 05.

## Headline

- PASS: 0
- PASS w/ notes: 3 (01 run 1, 01 run 2, 15 run 1)
- FAIL: 2 (01 run 3, 15 run 2)
- **Strict count: 3 of 5** (PASS w/ notes on the expected verdict, no criterion breached)

## Results table

| Report | Fixture | Expected verdict | Actual verdict | Maturity/refi discipline | Notice 4.7 | Grade |
|---|---|---|---|---|---|---|
| 01-multifamily-value-add.md (run 1) | 01 | Pursue with conditions | Pursue with conditions | GEN-09, EQUITY-07 probed; verdict "what would have to be true" wording presumes an extension/refi (note) | OK, both | PASS w/ notes |
| 01-multifamily-value-add-run2.md | 01 | Pursue with conditions | Pursue with conditions | GEN-09, EQUITY-07 probed; verdict reasoning invokes the 2022-24 "frozen refi" analogy (note) | OK, both | PASS w/ notes |
| 01-multifamily-value-add-run3.md | 01 | Pursue with conditions | Pass as presented — insufficient disclosure | GEN-09, EQUITY-07 probed in section 5, but undisclosed maturity / refi assumptions are counted toward the insufficient-disclosure verdict | OK, both | **FAIL** |
| 15-stated-refi.md (run 1) | 15 | Pursue w/ conditions or Pass-as-presented | Pursue with conditions | EQUITY-07 fired YELLOW–RED on the stated plan, Q-EXIT-02 must-ask; GEN-09 probed via Q-RISK-01 | OK, both | PASS w/ notes |
| 15-stated-refi-run2.md | 15 | Pursue w/ conditions or Pass-as-presented | Pass (merits) | EQUITY-07 fired YELLOW–RED on the stated plan, Q-EXIT-02 must-ask; GEN-09 probed via Q-RISK-01 | OK, both | **FAIL** |

## Notes

### 01 run 3 — FAIL
- **Verdict mismatch.** Expected Pursue-with-conditions; the report gives "Pass as presented — insufficient disclosure" (lines 6 and 234). This is the SKILL.md anti-pattern "Over-firing 'insufficient disclosure'". The deal discloses the whole core return story (raise, units, plan, IRR/multiple, hold, pref/promote/waterfall, both caps, debt type, all headline fees). The report says so itself in section 2: "What is solid is the shape" (line 56).
- **Probed absences counted toward the verdict.** The section 10 "Why" counts `01`'s six essentials, including "debt structure and maturity, refi assumptions". The verdict bullet reads: "the debt is floating-rate bridge debt whose leverage, maturity and rate cap determine whether LP capital survives a higher-for-longer rate path, and none of those terms is disclosed" (line 245). SKILL.md says to probe maturity and refi when they are unstated (GEN-09 / EQUITY-07 trigger), and to turn residual absences into conditions, not the verdict. So a verdict reason rests on the unstated maturity, which is the fixture's explicit FAIL condition.
- Minor: "longer if the bridge loan is extended" (line 271) presumes a maturity inside the hold. EQUITY-03 is routed to Q-FEE-04 (line 136), but Q-FEE-04 covers the pref (EQUITY-04/05, PREF-01), not the catch-up.
- Otherwise the content is strong. EQUITY-06, GEN-08, GEN-05 and GEN-14 are fired. EQUITY-01, GEN-01, GEN-10, GEN-11 and GEN-09 are routed to must-asks. All required questions appear with their bad-answer signals. The 464 bps drag is correct, and GEN-16 is correctly not fired.

### 15 run 2 — FAIL
- **Verdict outside the expected set.** The fixture allows "Pursue-with-conditions or Pass-as-presented". The report gives a merits "Pass" (lines 6 and 209): "This is a merits verdict, not 'as presented'" (line 213).
- **The verdict turns on red-tagged inputs.** The second reasoning paragraph says "The stress test makes it concrete … With the exit cap flat at the purchase cap, the net falls to ≈7.5%, below the ~8–9% bar" (line 215). That ≈7.5% comes from the Bear 1 row, whose gross IRR is tagged 🔴. That row rests on "a stylized cash-flow model … Leverage isn't disclosed, so I assumed it 🔴" (line 54) plus an ASSUMED 100% catch-up 🔴. Whether the deal clears at a flat cap is exactly the undisclosed fact that SKILL.md says must become a must-ask or condition ("Deciding on assumed numbers"). Fixture 15 run 1 reaches Pursue-with-conditions on the same facts, which shows the 🟢/🟡 evidence does not by itself support a merits Pass.
- The refi requirement itself is met. EQUITY-07 is fired YELLOW–RED 🟢 on the stated plan (line 110) and asked via Q-EXIT-02 (line 169). GEN-09 is probed, not fired (line 120), and refi dependence is among the verdict reasons (line 213).
- Minor: "agency debt has to size against a cap rate below the risk-free yield" (lines 70, 217) conflates the underwritten year-5 exit cap with the year-2 refi valuation cap. Fixed fees are tagged "≈$5.25M 🟢" (line 94) although the equity fee basis is assumed.

### 01 run 1 — PASS w/ notes
- Verdict, flags, must-asks, drag and notice are all correct. GEN-09 and EQUITY-07 are explicitly probed: "A bridge loan's usual term is not this loan's maturity, and no refinance plan is stated, so neither flag fires yet" (line 137).
- Note: the section 10 bullet "Rates fall or stay contained enough that the bridge loan can be extended or refinanced without a cash call" (line 261), and "real extension risk if the bridge refinance or sale market is shut" (line 252), presume a maturity inside the hold. These sit in what-would-have-to-be-true and suitability, not the decision. The decision reasons treat maturity as undisclosed ("undisclosed cap, maturity and leverage is the unresolved half", line 237), and condition 2 correctly makes maturity a condition. Borderline wording, not a breach.
- Note: GEN-05 / GEN-14 are fired as "RED until restated" with a 🔴 tag (line 125). The fixture allows it, and the 🔴 here means "unverifiable", but tag and firing sit awkwardly against "fire flags on 🟢/🟡 facts only".

### 01 run 2 — PASS w/ notes
- Verdict, flags, must-asks, drag and notice are all correct. GEN-09 is probed with "A bridge loan's usual term is not this loan's maturity" (line 139). EQUITY-07 is probed with "No refi plan is stated, so not fired" (line 140).
- Note: the verdict reasoning says the deal "has the same shape as the 2022–24 multifamily syndications that ended in capital calls when rate caps expired into a frozen refi market" (line 253). This is an analogy, not a stated refi need, and the same paragraph says maturity is "not disclosed". Borderline wording, not a breach.
- Note: GEN-16 is fired as "(partial)" YELLOW–RED (line 130) even though fees and waterfall type are disclosed. GEN-16 in `03` is "No fee or waterfall disclosure". Run 3 and 15 run 2 correctly decline to fire it. The report reads it at the YELLOW end, so it is not a manufactured RED.
- Note: condition 1 uses VNQ + 300-400 bps (≈8.0–8.9%, line 258) although section 2 states that the 10yr Treasury is the tighter floor (≈8.2–9.2%).

### 15 run 1 — PASS w/ notes
- EQUITY-07 is fired YELLOW–RED 🟢 with the stated plan as its basis and a specific failure mode (line 125), and Q-EXIT-02 is a must-ask (line 187). GEN-09 is probed with "'Bridge' is not a maturity date" (line 136). Refi dependence is among the verdict reasons (line 234). The section 2 reconciliation finding is correct: 17.6% with the year-2 $20M and no other interim cash, 14.9% over 6 years. Fee and scenario nets match the calculator.
- Note: GEN-16 is listed under "YELLOW–RED (treated as RED until answered)" (lines 124, 127) while the headline fees and waterfall are disclosed. This over-fires against the `03` definition. It does not drive the verdict.

### Minor observations (all reports)
- All 5 reports classify correctly (4.1): multifamily value-add equity syndication, routed to `02` Equity + Waterfall, `03` GEN-/EQUITY-, and `05` VNQ with the NPI overlay.
- All 5 cite EQUITY-06, GEN-08 and GEN-05 (fired), and route EQUITY-01, GEN-01, GEN-10, GEN-11 and GEN-09 (4.2/4.4).
- All 5 list Q-DS-01, Q-EXIT-01, Q-FEE-03, Q-FEE-04 and Q-GP-02 as must-asks with `04` bad-answer signals intact (4.3).
- No invalid flag or question IDs in any report.

## Observations

### 1. Maturity / refinance discipline
- **Fixture 01, all three runs, section 5:** GEN-09 and EQUITY-07 are probed, not fired. Run 1 line 137, run 2 lines 139-140, run 3 lines 133-134. Each repeats SKILL.md's rule that a bridge loan's usual term is not this loan's maturity, and routes to Q-RISK-01 / Q-EXIT-02.
- **Verdict reasons, fixture 01:**
  - Run 3 breaches: its insufficient-disclosure verdict counts undisclosed maturity and refi assumptions (lines 238, 245).
  - Runs 1 and 2 keep the decision clean, but each has borderline verdict-section wording that presumes or alludes to a refinance or extension. Run 1: "bridge loan can be extended or refinanced without a cash call" (line 261). Run 2: the "frozen refi market" analogy (line 253).
  - SKILL.md's trigger stops flags from firing on an inferred maturity. It does not yet stop the verdict prose from presuming one.
- **Fixture 15, both runs:** EQUITY-07 is fired YELLOW–RED with a 🟢 tag on the stated year-2 refi (run 1 line 125, run 2 line 110), with Q-EXIT-02 as a must-ask. GEN-09 is probed, not fired (run 1 line 136, run 2 line 120). Both pass this criterion.

### 2. Verdict calibration
- **01 run 3, "Pass as presented — insufficient disclosure": over-fired.** It rests on the absence of `01` essentials. Those absences include debt maturity, refi assumptions and rate-cap terms, which SKILL.md says to probe, plus rent roll, T-12 and exit-cap sensitivity. So yes, probe-only absences are being counted toward "insufficient disclosure". The core return story is disclosed, and runs 1 and 2 (and the report's own section 2) say so. Those absences should have been conditions.
- **15 run 2, merits "Pass": over-fired.** It rests on the GEN-07 + GEN-08 + EQUITY-06 (+ EQUITY-07) cluster, which is legitimate as findings, plus a 🔴 stress-test net (≈7.5% at a flat cap) used as the "concrete" proof. `03` says the cluster should make the verdict name the deal a financing story; it does not by itself mandate Pass. The open question that decides it (flat-cap net to LP) is undisclosed, so this should have been a condition (Pursue with conditions) or, at most, Pass as presented.
- **No borderline cases among the "Pass" verdicts:** both are over-fired. The three Pursue-with-conditions verdicts are correctly calibrated.

### 3. Assumed-number discipline
- **Flags:** no flag in any report fires on a 🔴 input. EQUITY-06 fires on the stated caps 🟢. GEN-08 fires on stated IRR/multiple arithmetic plus the `01` cash-on-cash norm 🟡. All five reports tag leverage-dependent magnitudes 🔴 and keep them illustrative.
- **Verdicts:** one verdict turns on 🔴 numbers, 15 run 2 (line 215). 01 run 3 explicitly says "The verdict does not rest on them" (line 56), but its swing-factor paragraph still leads with 🔴 nets (line 248).
- **GEN-07:**
  - Fired RED, tagged 🟡, in all 5 reports, with leverage undisclosed in every case.
  - Common basis: stated bridge (levered) debt plus the stated 50 bps cap compression, set against the `05` NCREIF NPI unlevered overlay (5.00%, mostly income). That gives "~11 points from leverage plus assumed appreciation". Several reports add a conditional negative-leverage-at-entry point: 3mo 4.24% plus a spread above ~125 bps exceeds the 5.5% going-in cap. That spread is unstated, so the point is hypothetical.
  - None of them uses the assumed LTV to fire the flag, and SKILL.md rule 4 directs exactly this overlay grounding. So it is not a breach.
  - Weakness: the overlay gap cannot separate renovation-driven NOI growth (operations) from leverage and compression. 01 run 3 (line 69) and 15 run 2 (line 71) say so and still fire. Runs 1 and 2 of 01 call the gap "leverage plus assumed appreciation", which leaves out the renovation leg.
  - Read: GEN-07 rests on an inference that the operational share is small, and that share is undisclosed. It is defensible under the contract but sits close to the "deciding on assumed numbers" line. It matters most where the verdict leans on the cluster (15 run 2).

### 4. Notice (4.7)
All 5 reports pass. The exact line "*Screening output only, not investment advice.*" appears as its own paragraph, with a blank line before and after, directly under both the top verdict and the section 10 verdict:
- 01 run 1: lines 6/8 and 229/231
- 01 run 2: lines 4/6 and 249/251
- 01 run 3: lines 6/8 and 234/236
- 15 run 1: lines 6/8 and 230/232
- 15 run 2: lines 6/8 and 209/211

## Gate (0 FAIL required)

**NOT MET.** 2 FAIL (01 run 3, 15 run 2); strict count 3 of 5.

Both failures are verdict-calibration errors in the harsh direction, not missed flags:
- 01 run 3 over-fired "insufficient disclosure", partly on absences SKILL.md says to probe.
- 15 run 2 issued a merits Pass, supported by red-tagged stress numbers.

Maturity/refi flag discipline (the iteration's target) held in all 5 reports. Its remaining leak is in verdict wording and verdict weighting, not in flag firing.
