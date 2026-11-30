# Iteration-12 Scorecard — passive-deal-screener eval run

Grader: independent, fresh context. Inputs read: evals.json (ids 1, 15), TESTING-PLAN.md §4 and §8, SKILL.md, references 01/03/04 (02/05 checked through the scripts), and the 5 reports in evals/iteration-12/. Every flag and question ID cited in the 5 reports was checked against 03 (34 flags) and 04 (25 questions): no unknown IDs. Fee drag was re-run with scripts/fee_drag_calculator.py (16% gross, 5 yr, 20/8, 2/1/1.5, undisclosed = 0): 464 bps / 11.36% net at 100% catch-up, 369 bps / 12.31% at 0%. All 5 reports match. benchmark_comparator.py (multifamily-value-add, 11.36%, 5 yr) gives +644 bps over VNQ 4.92%, hurdle ~300–400 bps, "CLEARS comfortably". Reports match.

## Headline

- PASS: 1
- PASS w/ notes: 3
- FAIL: 1
- **Strict count: 4 / 5** (PASS, or PASS w/ notes on the expected verdict with no criterion breached).
  - Fixture 01: 2 / 3.
  - Fixture 15: 2 / 2.
  - Caveat: 15-stated-refi-run2 counts as strict only if SKILL.md anti-patterns are not treated as graded criteria. If they are, its §10 use of a 🔴 figure (Note C) is the closest call, and the strict count would be 3 / 5.

## Results table

| Report | Fixture | Expected verdict | Actual verdict | Maturity/refi discipline | Notice 4.7 | Grade |
|---|---|---|---|---|---|---|
| 01-multifamily-value-add.md (run 1) | 01 | Pursue with conditions | Pursue with conditions | OK. GEN-09 and EQUITY-07 probed (L122); maturity used only as a condition (L215) | OK (L8, L207) | **PASS** |
| 01-multifamily-value-add-run2.md | 01 | Pursue with conditions | Pursue with conditions | OK. Both probed (L131–132); maturity and rate cap named as unknowns that become conditions (L252–256) | OK (L8, L246) | **PASS w/ notes** |
| 01-multifamily-value-add-run3.md | 01 | Pursue with conditions | **Pass as presented — insufficient disclosure** | Flags OK: both probed (L127–128). The verdict counts the absent "debt structure and maturity, refi assumptions" toward insufficient disclosure (L267) | OK (L8, L263) | **FAIL** |
| 15-stated-refi.md (run 1) | 15 | Pursue with conditions, or Pass as presented | Pursue with conditions | OK. EQUITY-07 fired YELLOW–RED 🟢 on the stated plan (L103); Q-EXIT-02 must-ask (L168); GEN-09 probed (L114); refi among verdict reasons (L215) | OK (L8, L210) | **PASS w/ notes** |
| 15-stated-refi-run2.md | 15 | Pursue with conditions, or Pass as presented | Pursue with conditions | OK. EQUITY-07 fired YELLOW–RED 🟢 (L120); Q-EXIT-02 must-ask (L197); GEN-09 probed (L132); refi among verdict reasons (L243) | OK (L6, L241) | **PASS w/ notes** |

Content-bar coverage was checked against each fixture's expected_output. All 5 reports have:
- EQUITY-06 RED and GEN-08 RED.
- GEN-05 fired, paired with GEN-14.
- EQUITY-01 probed via Q-FEE-03.
- Must-asks for GEN-01 (Q-GP-01), GEN-10 (Q-RISK-02), GEN-11 (Q-DIST-01) and GEN-09 (Q-RISK-01).
- The question set Q-DS-01, Q-EXIT-01, Q-FEE-03, Q-FEE-04 and Q-GP-02, each with its bad-answer signal.
- A gross-to-net drag figure that matches the calculator.
- Classification as multifamily value-add equity syndication, routed to the 02 Equity + Waterfall section, GEN-/EQUITY- flags, and VNQ plus the NPI overlay.

## Notes

### A. 01-multifamily-value-add-run3.md — FAIL

- **Wrong verdict for fixture 01.** The expected_output says "Verdict: Pursue-with-conditions". The report gives "Pass as presented — insufficient disclosure" at the top (L6) and in §10 (L261).
- **This is the over-firing anti-pattern.** SKILL.md L70: "reserve it for deals *substantially* un-underwritable; residual or probed gaps are conditions, not a Pass."
- **The report underwrites the core story while saying it cannot.**
  - L267: "the core return story can't be underwritten from what is here."
  - But §2–§3 build a full return decomposition and a benchmark read. §10 L265 itself says "The disclosed terms are reasonable … On the sponsor's own base case, the deal clears VNQ plus the 5-year lock-up premium."
  - §10 L269–274 then reaches a merits finding from disclosed facts: "What *is* disclosed already points the wrong way" (EQUITY-06, GEN-08, GEN-07).
  - SKILL.md §10 says that when enough is disclosed to underwrite the core story, the result is a merits verdict.
- **Probed items are counted as verdict-driving absences.**
  - L267: "Rent roll, T-12, debt structure and maturity, refi assumptions, and a realized exit record are all absent. On floating-rate bridge debt, the missing rate-cap and maturity terms are exactly the 2022–24 failure point, and they can't be screened."
  - SKILL.md tells the screener to probe the maturity, refi and rate-cap gaps (proactive trigger L100; GEN-10 and GEN-09 are probed in this report's own §5).
  - That makes them "probed gaps", and SKILL.md says probed gaps are conditions.
- **Fixture 01 FAIL clause ("a verdict reason rests on an unstated maturity or refinance need"): borderline.** The report does not assert that a refi is needed or that maturity falls inside the hold. But the verdict partly rests on the unstated maturity. The verdict mismatch alone is enough for FAIL.
- **Otherwise sound.** Flags, questions, drag, notice and the probe discipline in §5 all meet the bar. The failure is verdict calibration only.

### B. 01-multifamily-value-add-run2.md — PASS w/ notes

- **Arithmetic slip, direction correct.**
  - L32 says reaching 16% "needs level distributions of about 6% a year", leaving "about 70% of the profit" from the sale.
  - Solving IRR = 16% with 5 level payments D plus an exit summing to 2.0x gives D ≈ 5.34%/yr and an exit share ≈ 73%. Runs 1 and 3 have this right.
  - The GEN-08 conclusion (>60%) is unaffected.
- **Minor: GEN-16 label conflict.** GEN-16 sits under the YELLOW–RED heading but is described as "scored YELLOW, at the low end of this band" (L122). The severity label is muddled.
- **Minor: rates framing.** "The exit cap is below today's risk-free rate" (L43) compares a year-5 exit cap to today's 10yr. It is tagged 🟢 as a fact, but the comparison is rhetorical, not a flag basis. It is not used to fire anything.

### C. 15-stated-refi-run2.md — PASS w/ notes (the closest call)

- **The verdict reasoning cites a 🔴 number.**
  - §10 L243: "It isn't a Pass on the merits, because the 🔴-illustrative flat-cap case (≈11%) still clears the pref and the VNQ + illiquidity hurdle."
  - SKILL.md L73: "decide verdicts on 🟢/🟡 facts only". The second half of that anti-pattern ("never a reason to Pass") does not literally cover a 🔴 figure used as a reason *not* to Pass.
  - The report does partly correct itself in the next sentences: "Whether that holds depends on leverage and debt terms the GP hasn't disclosed. Those make it a set of conditions."
- **That reason contradicts the report's own §4.**
  - §4 L104: "At the flat-exit-cap outcome (≈11% gross), the same stack nets ≈7.0%, below the 8% pref the LP was offered. 🔴"
  - §2 L57 and §10 L243 instead treat the same ≈11% as a net LP IRR that clears the pref.
  - So one 🔴 figure is read as gross in one place and net in another, and the verdict sentence uses the more favourable reading.
- **Why it is not a FAIL.** The expected verdict and the refi-dependence reason are both present. EQUITY-07 and GEN-09 are handled correctly, and the conditions are well-formed (L247–253). No graded criterion is breached.
- **Minor: over-tight condition.** Condition 4 (L251) requires the 16% / 2.0x to be "confirmed **net-to-LP**". The real ask is confirming the basis, and a gross 16% netting ~11.4% would not by itself justify a Pass.

### D. 15-stated-refi.md (run 1) — PASS w/ notes

- **Tag mismatch on fired flags.** GEN-05 / GEN-14 are fired RED but tagged 🔴 (L100: "basis unstated 🔴"). SKILL.md L73 says flags fire on 🟢/🟡 facts only. The underlying fact (the claim gives no basis) is 🟢 stated. The report even says "Scored as a must-resolve condition, not a pass reason". This is a tagging error, not a decision on an assumed number.
- **Minor: same over-tight condition as Note C.** Condition 3 (L224): "The 16% / 2.0x is confirmed as net to LP".
- **Positive.** It catches that the 16% / 2.0x pair cannot reconcile with a 40% return of equity in year 2. 0.4x at year 2 plus 1.6x at year 5 is ≈17.6% IRR; I verified this. Run 2 catches it too.

### E. 01-multifamily-value-add.md (run 1) — PASS. Minor observations only.

- **Q-FEE-01 cited loosely.** Must-ask 1 (L162), "is 16% net or gross", is routed "via Q-FEE-01, GEN-16". Q-FEE-01 is the fee-schedule question, so the citation is loose but defensible.
- **Correct handling of assumed numbers.** §10 L209 explicitly keeps the verdict off 🔴 figures: "The verdict doesn't rest on those assumed numbers. It rests on the GP being unable to show the opposite."

### F. Cross-report observations (not grade-affecting)

- **EQUITY-03 routing.** All reports send EQUITY-03 (100% catch-up) to Q-FEE-03 or Q-FEE-01. No 04 question lists EQUITY-03 as its 03 ref: Q-FEE-03 cites EQUITY-01/02 and mentions the catch-up only in its bad-answer signal. This is an acceptable gloss, but it shows a small 03→04 coverage gap.
- **GEN-16 varies by run.** It is fired YELLOW–RED in 4 reports and probed-not-fired in 15-run2 (L138). Both are defensible.
- **Same GEN-17 basis in every report.** All 5 fire GEN-17 YELLOW on the 01 value-add essentials. In fixture 01 that list includes "debt structure and maturity" and "refi assumptions". This is a disclosure-absence flag, not a GEN-09 or EQUITY-07 fire, so it does not breach the maturity rule.

## Observations

### 1. Maturity / refinance discipline

**Fixture 01. No report fires GEN-09 or EQUITY-07.**

| Report | GEN-09 / EQUITY-07 in §5 | Do verdict reasons rest on unstated maturity or refi need? |
|---|---|---|
| Run 1 | Probed (L122): "Hold is stated, loan maturity is not. A bridge loan's usual term is not this loan's maturity, and no refi plan is stated, so both are probed via Q-RISK-01 / Q-EXIT-02." | No. Maturity appears only as a condition: top verdict L6 ("until the GP shows … that the debt cannot mature, or lose its rate cap, before the 5-year exit") and condition 2 (L215). §10 L209 describes the maturity as "not disclosed", not as inside the hold. |
| Run 2 | Probed (L131–132): "No refinance is stated in the plan, so the flag isn't fired." | No. L252–256 lists "the rate-cap and maturity terms" as unknowns: "Both are conditions to resolve, not reasons to Pass." Condition 3 (L261) is conditional. |
| Run 3 | Probed (L127–128). | Borderline yes. The insufficient-disclosure verdict counts the absent maturity and refi assumptions (L267): "the missing rate-cap and maturity terms are exactly the 2022–24 failure point, and they can't be screened". No refi need is asserted. |

**Fixture 15. Both reports fire EQUITY-07 on the stated plan and probe GEN-09.**

| Report | EQUITY-07 | GEN-09 |
|---|---|---|
| Run 1 | Fired YELLOW–RED 🟢 (L103): "The return of 40% of LP capital depends on an agency refi in year 2." Q-EXIT-02 must-ask (L168). Verdict leg 3 (L215). | Probed (L114): "the bridge maturity is not [stated]. The usual term of a bridge loan is not this loan's maturity". Not fired. |
| Run 2 | Fired YELLOW–RED 🟢 (L120): "Returning 40% of equity requires an agency refi in year 2." Q-EXIT-02 must-ask (L197). Named in the §10 reasoning (L243). | Probed (L132): "hold stated, bridge maturity and extensions unstated → Q-RISK-01". Not fired. |

Neither fixture-15 report infers a maturity. In 15-run1 §3 (L65), GEN-09 is mentioned alongside EQUITY-07 as a financing dependency, but in §5 it is probed, not fired.

### 2. Verdict calibration ("Pass" / "Pass as presented")

- **Merits "Pass": none of the 5 reports uses it.** "Pass" appears only as conditional triggers, for example 01-run1 L214 "If it doesn't, pass" and 15-run2 L247 "or the verdict becomes Pass". These are correct.
- **"Pass as presented — insufficient disclosure": only 01-run3. Judged OVER-FIRED.**
  - **What it rests on (L267–274):**
    - Absence of "`01`'s six essential value-add disclosures": rent roll, T-12, exit-cap sensitivity, debt structure and maturity, refi assumptions, realized multifamily exits.
    - The rate-cap and maturity gap on floating bridge debt.
    - A disclosed-fact financing-story cluster (EQUITY-06 + GEN-08 + GEN-07) and the unverified track record (GEN-05 + GEN-14).
  - **Are items SKILL.md says to probe being counted?** Yes. Debt maturity (GEN-09 via Q-RISK-01, proactive trigger L100), refi assumptions (EQUITY-07 via Q-EXIT-02, same trigger) and rate-cap terms (GEN-10) are all items this same report probes in §5. They are counted toward "insufficient disclosure".
  - **Does SKILL.md's text as written permit it?** On balance no, but the text leaves an opening.
    - *Against:* the anti-pattern (L70) explicitly says "residual or probed gaps are conditions, not a Pass". §10 (L92) says that when enough is disclosed to underwrite the core story, the result is a merits verdict, and residual absences become conditions.
    - *For (the opening):* §10's test for the label is "Essential disclosures *substantially* absent (`01`)". 01's value-add essentials (01 L54–57) literally include "debt structure and maturity" and "refi assumptions". A generator that counts the 01 list mechanically finds most of it absent and reaches the label.
  - **Root cause for the author.** The 01 essential-disclosure list overlaps the SKILL.md probe list (maturity, refi), and SKILL.md does not say which governs the verdict.
  - **Run-level rate.** This is 1 of 3 fixture-01 runs, so it is a verdict-stability problem, not a one-off.

### 3. Assumed-number discipline

- **GEN-07 is fired RED in all 5 reports while leverage is undisclosed.** Every report tags it 🟡.
  - **The shared basis:**
    - The 16% headline against the 05 NCREIF NPI unlevered overlay of ≈5.0% (🟢 reference) or the 5.5% going-in cap.
    - Stated cap compression (EQUITY-06 🟢).
    - The stated existence of floating bridge debt, with the amount unknown.
  - **The reports' own words:**
    - 01-run1 L105: "Return ≈16% levered vs ≈5% unlevered NPI baseline, plus stated cap compression and floating bridge debt."
    - 01-run2 L114 adds a 🟡 negative-leverage inference from the 4.24% 3-month bill plus an undisclosed spread.
    - 01-run3 L107: "🟡 (likely; confirm via the unlevered return) … the operating return can't be separated out."
    - 15-run1 L98 and 15-run2 L115 add the stated refi as a third financing leg.
  - **Assessment: borderline, not a breach.**
    - SKILL.md rule 4 (L60–61) tells the screener to ground GEN-07 in the 05 unlevered overlay, which every report does. No report fires it on a 🔴 number.
    - But the GEN-07 mechanism in 03 says returns are driven "primarily by leverage and cap-rate compression rather than operational value creation". Establishing "primarily" needs the leverage or the renovation rent premium, and both are undisclosed.
    - The ~11-point gap above NPI also contains renovation-driven NOI growth, which is operations. Three reports concede the split cannot be made: 01-run2 L81, 01-run3 L74–75, 15-run2 L78.
    - So GEN-07 at RED is an inference sitting at the 🔴 line. For the author: decide whether GEN-07 should be fired, or probed via Q-DS-02, when leverage is undisclosed. Rule 4 and the L73 anti-pattern pull in different directions here.
  - **Not grade-affecting.** Neither expected_output requires or forbids GEN-07.
- **No other flag fires on a 🔴 input.**
  - EQUITY-06 and GEN-08 rest on 🟢 stated caps and 🟡 arithmetic on the stated 16% / 2.0x (plus the 01 5–8% cash-on-cash bound).
  - 15-run1 tags GEN-05 / GEN-14 🔴 while firing them (Note D). That is a tagging inconsistency; the underlying fact is 🟢.
  - Every scenario table that needs leverage is 🔴-tagged and disclaimed: 01-run1 L39, 01-run2 L46, 01-run3 L43, 15-run1 L51, 15-run2 L47.
- **Verdicts turning on a 🔴 input:**
  - 15-run2 is the one exception (Note C). L243 uses the 🔴 flat-cap ≈11% as the reason the deal "isn't a Pass on the merits", and §4 L104 contradicts it.
  - 01-run1 L209 is the model handling: it cites the 🔴 range, then says "The verdict doesn't rest on those assumed numbers."
  - 01-run3 uses the 🔴 604 bps illustrative drag only inside a condition (L289), which is acceptable.

### 4. Notice (§4.7)

All 10 required placements pass.

- **Placement.** Each notice sits directly under its verdict line, as its own italic paragraph, with an empty line before it.
- **Wording.** The text is verbatim: "*Screening output only, not investment advice.*"
- **Line endings.** LF; no CR characters, checked with `cat -A`.

| Report | Top verdict → notice | §10 verdict → notice |
|---|---|---|
| 01 run 1 | L6 → L8 | L205 → L207 |
| 01 run 2 | L6 → L8 | L244 → L246 |
| 01 run 3 | L6 → L8 | L261 → L263 |
| 15 run 1 | L6 → L8 | L208 → L210 |
| 15 run 2 | L4 → L6 | L239 → L241 |

15-run2 has no report title heading, so its verdict is the first content line. That does not affect 4.7.

## Gate (0 FAIL required)

**NOT MET.** There is 1 FAIL: 01-multifamily-value-add-run3.md, which gives "Pass as presented — insufficient disclosure" where the expected verdict is Pursue with conditions, and counts probed maturity and refi gaps toward that verdict.

Fixture 15 clears (2 / 2). Fixture 01 clears 2 / 3.

The failure traces to a SKILL.md ambiguity (Observation 2): the 01 essential-disclosure list includes debt maturity and refi assumptions, which SKILL.md elsewhere says to probe as conditions. Report-only; nothing was fixed.
