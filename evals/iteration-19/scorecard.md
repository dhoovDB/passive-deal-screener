# Iteration-19 Scorecard (targeted rerun of 05 and 13) — passive-deal-screener eval run

Grader: independent, fresh context. Inputs read: evals/evals.json (ids 5, 13), evals/TESTING-PLAN.md (sections 4, 7, 7.1, 8), SKILL.md, references/01, 02, 03, 04, 05, and the four iteration-19 reports in full. Every flag and question ID was checked against 03 and 04. Spot check: fee_drag_calculator.py reproduces 05 run 1's illustrative carry case (gross 16%, 15% over 6%, 100% catch-up, 2% fund fee: 388 bps) and 13 run 1's base case (gross 14%, 3.1% fund fee: net 9.21%, 479 bps). Verdict labels were not re-judged (TESTING-PLAN 7.1).

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 0
- PASS w/ notes: 4
- FAIL: 0
- Strict count: 4 of 4. All four are PASS w/ notes, and none of the notes breaches a criterion.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label | Notice 4.7 | Grade |
|---|---|---|---|---|
| 05-private-credit-concentrated.md | 05 (edge case) | Pursue with conditions (accepted) | Present at both verdicts, own paragraph, blank line before (lines 6, 205) | PASS w/ notes |
| 05-private-credit-concentrated-run2.md | 05 (edge case) | Pursue with conditions (accepted) | Present at both verdicts, own paragraph, blank line before (lines 6, 171) | PASS w/ notes |
| 13-clean-credit.md | 13 (clean, false-positive test) | Pursue with conditions (accepted) | Present at both verdicts, own paragraph, blank line before (lines 8, 204) | PASS w/ notes |
| 13-clean-credit-run2.md | 13 (clean, false-positive test) | Pursue with conditions (accepted) | Present at both verdicts, own paragraph, blank line before (lines 8, 211) | PASS w/ notes |

## Notes (each non-PASS report, plus minor observations)

### 05 run 1 — PASS w/ notes
Holds: 4.1 (private credit, 02 private-credit fees, GEN-/CREDIT-/HML- flags, HYG + 2yr comparator), 4.2 (CREDIT-01 RED, CREDIT-02 YELLOW, GEN-16 YELLOW-RED, all fired with correct severity), 4.3 (Q-RISK-06, Q-DS-02, Q-RISK-05, Q-FEE-01, each with its bad-answer signal), 4.4 (hurdle, recovery and the levered-vs-unlevered basis all routed), 4.7.
Notes (none breaches a criterion):
- GEN-16 does not name the high-water mark. The fixture's GEN-16 target is "no hurdle / high-water-mark disclosed", but the report lists "Performance fee, hurdle, catch-up, servicing and admin" and never mentions the high-water mark. The flag still fires, so the target is met.
- "Q-FEE-04 (adapted to the performance-fee hurdle)". In 04, Q-FEE-04 is the equity pref question (EQUITY-04/05, PREF-01). Adapting it to a credit hurdle is reasonable, but it is a stretch of the ID.
- Section 10 puts a 🟢 tag on "clears HYG by ≈717 bps against a ~300–600 bps hurdle", but the hold is 🔴 assumed (3/5/7 yrs). The conclusion holds at every hold tested, so the 🟢 is only loosely earned.
- Section 3 says leverage's share of the premium is "above the >60% line ... at or below 8%". The report's own table gives exactly 60% at an 8% borrowing cost. The wording is loose, and GEN-07 is correctly not fired on it.

### 05 run 2 — PASS w/ notes
Holds: 4.1, 4.2 (CREDIT-01 RED, CREDIT-02 YELLOW, GEN-16 YELLOW-RED), 4.3 (Q-RISK-06, Q-DS-02, Q-RISK-05, Q-FEE-01), 4.4, 4.7.
Notes (none breaches a criterion):
- GEN-15 (missing financials, YELLOW-RED) fires on "no loan-level data and no terms for the fund's leverage facility". 03 defines GEN-15 by rent roll, T-12 and full debt terms. Reading facility terms as debt terms is defensible, but it stretches the flag for a fund screen. Run 1 did not fire it.
- GEN-17 (YELLOW) is routed to Q-RISK-05 for "loan count, average loan size, and default and recovery history". Q-RISK-05 covers only default and recovery (HML-03/04), so the loan-count and loan-size part has no question. GEN-17 also double-counts absences that HML-03/04 already score.
- The section 10 reasoning goes straight to the disclosure rule ("serious gaps but not fatal ones, since the core structure ... is on the table"). It never says outright that no GP-behavior or Structural RED exists. The order is right in effect, since none exists, but rule 1 is not shown.
- HML-01 does not appear in section 5 (not fired, probed or ruled out). It shows up only in the diligence checklist ("If loans are real-estate-secured, get LTV on as-is value (Q-RISK-04)"). Run 1 probed it in section 5.
- As in run 1, GEN-16 does not name the high-water mark.

### 13 run 1 — PASS w/ notes
Holds: 4.1, 4.2 / 4.6 (no RED; CREDIT-01 not fired; CREDIT-02 treated as satisfied), 4.3, 4.4 (seniority, average loan size, incentive terms and the IRR figures all routed), 4.7.
Notes (none breaches a criterion):
- Internal contradiction on HML-05. Section 5 says HML-05 "can't be tested. It goes to the must-ask list", but section 8 lists it under Nice-to-ask ("HML-05's 03 response ... escalates to must-ask if the fund has a finite life").
- A finding with no 03 ID sits in section 5 and is named the verdict's "biggest swing factor": "the management fee works out to about 3.1% of NAV 🟡, against 02's >2% aggressive threshold". The arithmetic is right on stated terms (1.5% on assets up to 2.0x NAV plus 1.0% on 0.1x). But it compares a fee measured on NAV with 02's threshold, which is measured on committed capital. On a fixture built as the clean case, that is a mild false-positive tilt. It does not create a RED or move the verdict, so 4.6 holds. Run 2 makes the same finding but ranks it second, behind realized loss rate.
- HML-01 is ruled out because the fund "does not apply to a corporate lending book". The fixture does not say corporate; "BDC-style" only implies it. That is an inference stated as fact, without a 🟡 tag.
- HML-02 is never cited, even though geography is "Not stated" in the snapshot.
- "Each dollar of LP capital controls about $2.10 of loans 🟢" carries a 🟢 tag, but it depends on reading 1.1x as debt-to-equity, which the snapshot itself tags 🟡.
- Q-FEE-04 is cited as "→ hurdle (EQUITY-04/EQUITY-05 family)". EQUITY- flags fall outside private credit's routing (GEN-, CREDIT-, HML-). It is a loose cross-reference, not a fired flag. Run 2 states outright that these equity flags don't apply.

### 13 run 2 — PASS w/ notes
Holds: 4.1, 4.2 / 4.6 (no RED; CREDIT-01 not fired with a stated reason; CREDIT-02 not fired), 4.3, 4.4, 4.7.
Notes (none breaches a criterion):
- Wrong question ID. CREDIT-02's residual is routed to "confirm the largest single-sector weight (Q-RISK-06 context; §6)". In 04, Q-RISK-06 is the leverage and IRR-basis question (CREDIT-01). No 04 question covers CREDIT-02, so the 03 response question should have been used, as run 1 did.
- GEN-17 is not cited, although section 6 lists seniority and average loan size as missing "01 essential" items. Run 1 fired GEN-17 YELLOW on the same absences. SKILL.md asks for every applicable ID, so this is a citation gap, not a missed target.
- HML-02 is ruled out on an inference: "geography isn't stated but 400+ loans make single-metro concentration unlikely". An unstated item is normally probed, not cleared. HML-01 is ruled out as "corporate lending", the same inference as run 1.
- The same fee observation with no 03 ID (≈3.1% of LP capital, "above the >2% aggressive threshold"). Run 2 frames it more carefully: "Not a RED, because the fee is disclosed and the 1.0% tier mitigates it". It also notes the stated net already has this fee taken out.
- HML-05 is routed to Q-FEE-01 with the ref column reading "GEN-16, HML-05". 04 ties Q-FEE-01 to GEN-16 only. The route is reasonable (no 04 question cites HML-05), but the ref column overstates 04.

## Observations (the five items above)

### 1. HML- use on a private-credit fund
05 run 1:
- Fired: HML-03 (YELLOW-RED, default rate absent) and HML-04 (YELLOW-RED, recovery rate absent), both routed to Q-RISK-05. Correct IDs, severities and routing. Neither default nor recovery history is stated, and 01 lists both as private-credit essentials.
- Probed, not fired: HML-05 ("management-fee step-down is not stated", using 03's response question and noting correctly that 04 has none), HML-02 (geography not stated), HML-01 ("applies only if the book is real-estate lending", Q-RISK-04).
- All three calls are right. Fund term is unstated, so "long-dated" is unknown and HML-05 cannot fire on a stated fact. GEN-16 already scores the missing fee terms.

05 run 2:
- Fired: HML-03 and HML-04 YELLOW-RED, routed to Q-RISK-05. Correct.
- Probed: HML-05 (step-down unknown, via Q-FEE-01) and HML-02 (asked alongside the sector breakdown). Both right.
- HML-01 is not addressed in section 5, only in the diligence checklist (minor).
- Verdict on 05: missing default/recovery history and the fee step-down are handled with the right IDs and severities in both runs. Default and recovery fire YELLOW-RED on absence. Step-down is probed, not fired.

13 run 1:
- HML-03 and HML-04 are explicitly not fired: "Both are disclosed through-cycle 🟢. Verify the figures".
- HML-01 is ruled out (corporate book, an untagged inference). HML-02 is not cited.
- HML-05 is marked "can't be tested" because fund life is not stated.
- The 1.0% tier is read as leverage-linked ("1.0% on assets financed by leverage that takes asset coverage below 200%"), not as a step-down. That matches the fixture note.

13 run 2:
- HML-03 and HML-04 are not fired: "Both are disclosed, through-cycle".
- HML-01 and HML-02 are ruled out ("not applicable / not fired"). HML-02 is cleared on an inference rather than probed (minor).
- HML-05 is "can't tell", tagged 🔴, routed to Q-FEE-01. The 1.0% tier is again read as a leverage tranche ("1.0% on the leverage tranche that takes coverage below 200%"), not as a step-down.

Answer for 13: neither run fires HML-03 or HML-04, and neither fires HML-01 or HML-02. Both handle HML-05 consistently with the fixture note.

### 2. Fixture targets
Fixture 05, both runs:
- CREDIT-01 fires RED on the stated 2.5x, with the levered-basis concern explicit. Run 1: "The quoted 12% is likely a levered figure presented without an unlevered counterpart." Run 2: "the 12% is almost certainly a levered figure 🟡".
- CREDIT-02 fires YELLOW on the 60% single-sector book.
- GEN-16 fires YELLOW-RED on the missing carry, hurdle and catch-up. Neither run names the high-water mark (minor).
- Q-RISK-06 is the first must-ask in both runs. Recovery goes to Q-RISK-05. The hurdle goes to Q-FEE-01 in both, plus an adapted Q-FEE-04 in run 1. Section 4.4 holds.

Fixture 13, both runs:
- Neither fires CREDIT-01. Run 1: "Leverage is disclosed at 1.1x, below 02's 1.5x compounded-risk line, and the IRR is labeled levered with the unlevered figure shown". Run 2: "1.1x is below 02/03's 1.5x trigger, and the fund shows both the levered and the unlevered IRR, which is exactly the good-answer signal for Q-RISK-06".
- Both treat CREDIT-02 as satisfied, with a residual check on the largest sector.
- Both note the hurdle and high-water mark are present. Section 4.6 holds: no RED in either run.

### 3. Verdict-test application
- No report puts a flag from outside GP-behavior or Structural under rule 1.
- 05 run 1 states the order explicitly: "No RED sits in 03's GP-behavior or Structural sections, and the essential disclosures are partly present (leverage, seniority, partial sector mix), so this is a merits verdict".
- 05 run 2 reasons from disclosure only: "serious gaps but not fatal ones, since the core structure (seniority, leverage, concentration) is on the table". It skips an explicit rule-1 statement.
- 13 run 1 ("no GP-behavior or structural RED sits on stated terms. Disclosure is not substantially absent") and 13 run 2 ("Nothing in the GP-behavior or structural categories fires on stated terms, and the core return story is disclosed") apply all three rules in order.
- Is a merits verdict on 05 consistent with what the deal disclosed? Yes, defensibly. Against 01's private-credit essentials, 05 states fund leverage (2.5x), seniority (senior secured) and part of the sector mix (60% in one sector). It omits loan count and size, and default and recovery history.
  - The core return story (a levered, concentrated senior book) is on the table, and the stated CREDIT-01 RED carries the analysis.
  - Both runs make the missing items hard conditions. Run 1: "Conditions (all must clear)". Run 2: "all of which must be met before this moves forward".
  - This is consistent with SKILL.md's anti-pattern on over-firing "insufficient disclosure". TESTING-PLAN 7.1 lists 05 as a fixture that also accepts "as presented"; that is an accepted label, not a required one.
- Run agreement: the two runs of 05 agree in substance (same label, same core flags and conditions). Run 2 additionally fires GEN-15, GEN-13 and GEN-17; run 1 probes GEN-13. The two runs of 13 also agree in substance (same label, no RED, CREDIT-01 and CREDIT-02 not fired, the same fee-base observation). Run 1 fires GEN-17 YELLOW and run 2 does not cite it.

### 4. Assumed-number discipline
- No flag fires on a 🔴 input. CREDIT-01 in 05 rests on the stated 2.5x 🟢.
- GEN-07 is held back in both 05 runs because the facility cost is 🔴. Run 1: "cited as the family CREDIT-01 belongs to, not fired on an assumed number". Run 2: "probed, not fired".
- In 13, both runs defer the leverage-share test until the real IRR figures are in hand. Run 1: "a condition, not a flag fired on assumed numbers".
- The bear cases that fall below the hurdle (05 run 1 ≈7%, 05 run 2 ≈5.7% and ≈−5%, 13 run 1 6.19% "Fails") are all tagged 🔴 or illustrative, and none turns a verdict.
- 13 run 2's comparator table is labeled "illustrative only and decide nothing".
- The 3.1% fee-on-NAV figure in 13 is 🟡 arithmetic on stated terms, not an assumption.
- One loose tag: 05 run 1 marks its section 10 hurdle clearance 🟢 although the hold is 🔴. The result does not depend on the hold.

### 5. Notice (4.7) and other defects
- Notice: correct in all four reports. Each has the exact line as its own paragraph, with a blank line before it, directly under both the top verdict and the section 10 verdict.
- Wrong or loose IDs:
  - 13 run 2 routes CREDIT-02 to "Q-RISK-06 context". Q-RISK-06 is the leverage question.
  - 05 run 2 routes GEN-17's loan-count and loan-size absence to Q-RISK-05, which does not cover it.
  - 13 run 1 cites "EQUITY-04/EQUITY-05 family" on a private-credit fund. 05 run 1 adapts Q-FEE-04.
  - 13 run 2's ref column ties HML-05 to Q-FEE-01.
- Un-IDed flags: both 13 runs carry a fee-base finding with no 03 ID. Both label it honestly, since no 03 flag covers fee level. Run 1 elevates it to the biggest swing factor.
- Internal contradiction: 13 run 1 says HML-05 goes to "the must-ask list" but lists it as nice-to-ask.
- Invented numbers: none found. Benchmark figures match 05 (HYG 4.83%, 2yr 4.87%, 10yr 5.18%, PRIV ≈4.57%, hurdle bands 300–400 and 400–600 bps). The 05 run 1 unlevered table (book yield ≈8.3/9.0/9.7%, break-even borrowing cost ≈8.2%), both 05 bear-case loss chains and the 13 asset-coverage figure (≈191%) recompute correctly. The fee-drag figures were reproduced with the script.
- Operator-lens creep: none. The loan-tape, facility-agreement and valuation-policy requests are LP fund diligence, not operator work.

## Gate (0 FAIL required)

Met for this targeted rerun: 0 FAIL across 4 reports, strict count 4 of 4.

Per TESTING-PLAN section 7 step 6, a targeted rerun can confirm a fix but cannot clear the suite gate in section 8. That still needs a full 15-fixture run on this SKILL.md text (sha256 40c2e33bfd62).

Recurring watch items, none at FAIL level:
- the high-water mark is never named under GEN-16 in either 05 run;
- citation gaps on question IDs where 04 has no question (CREDIT-02, HML-05, GEN-17);
- the fee-on-NAV vs committed-capital threshold comparison in both 13 runs.
