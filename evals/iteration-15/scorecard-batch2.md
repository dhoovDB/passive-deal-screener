# Iteration-15 Scorecard (batch 2) — passive-deal-screener eval run

Grader: independent, fresh context. Graded against evals.json `expected_output` (ids 4, 10, 11, 14), TESTING-PLAN §4 / §6 / §7.1 / §8, and SKILL.md (sha prefix b6e6b318e15f). Every flag and question ID was checked against references/03 and references/04. Benchmark and norm figures were checked against 01, 02, 05 and references/data. The fee_drag_calculator.py figures were recomputed for 04-run3 (13%/14% gross rows) and fixture 14 (15% gross, 100% and 0% catch-up), and all reproduce exactly.

## Headline

- PASS: 1 (11)
- PASS w/ notes: 4 (04-run2, 04-run3, 10, 14)
- FAIL: 0
- **Strict count: 5 / 5.** No criterion is breached under the reading used here: HML-05 is surfaced by ID but not fired, and that is treated as a note (see Observations 1).
- Under a literal reading of 4.2 ("Flags ... HML-05" with severity), both fixture-04 runs would FAIL on 4.2 and the strict count would be **3 / 5**. That would be a 2-of-2 reproducible result. Per §7 step 5, it would point at aligning fixture 04 with SKILL.md/03, not at a SKILL.md change. The owner decides which reading applies.

## Results table

| Report | Fixture | Verdict label (scanner-accepted) | Notice 4.7 | Grade |
|---|---|---|---|---|
| 04-hard-money-problematic-run2.md | 4 (case 3b) | Pass as presented — insufficient disclosure | Present: top (l.6 → blank → l.8) and §10 (l.215 → blank → l.217) | PASS w/ notes |
| 04-hard-money-problematic-run3.md | 4 (case 3b) | Pass as presented — insufficient disclosure | Present: top (l.6/8) and §10 (l.237/239) | PASS w/ notes |
| 10-jcurve-deal-a.md | 10 (case 9-A) | Pass as presented — insufficient disclosure | Present: top (l.10/12) and §10 (l.228/230) | PASS w/ notes |
| 11-jcurve-deal-b.md | 11 (case 9-B) | Pass as presented, insufficient disclosure (both deals) | Present: top (l.4/6), §10 Deal A (l.200/202), §10 Deal B (l.214/216) | PASS |
| 14-clean-equity-json.md | 14 (case 12) | Pursue with conditions (`overall_verdict.verdict`) | `notice` exact; JSON valid | PASS w/ notes |

## Notes

### 04-hard-money-problematic-run2 — PASS w/ notes
- 4.1: classified correctly as Hard Money / Bridge debt fund, with the HYG comparator. 4.3: 13 must-asks and 3 nice-to-asks, each with its bad-answer signal (Q-RISK-04, Q-RISK-05, Q-GP-02, Q-FEE-01, Q-FEE-02, Q-RISK-06, Q-RISK-03, Q-DS-03, Q-DIST-01, Q-GP-01, Q-GP-03, Q-LIQ-01). 4.4: 19 missing items, each routed to a question.
- Note (4.2, HML-05): not fired. It appears only parenthetically inside the GEN-16 bullet: "(`HML-05` cited parenthetically: the step-down can't be assessed without a fee schedule and fund term.)" The §4 table says the same: "Fund term unknown, so `HML-05` can't be assessed". The expected_output lists it as a flag. See Observations 1 for why this is treated as a note.
- Minor: Q-RISK-03 is routed to `GEN-17` as well as `GEN-15`. In 04, Q-RISK-03 cites only GEN-12 and GEN-15, so this is a routing extension, not a wrong ID. Q-RISK-06 is a "(credit fund)" conditional question applied to a bridge fund. The report justifies it ("The above-norm target makes it a must-ask"), so it is acceptable.
- Verdict reasoning is consistent with the findings. It says "This verdict reflects how little was disclosed. It is not a finding that the fund is bad."

### 04-hard-money-problematic-run3 — PASS w/ notes
- 4.1, 4.3 and 4.4 hold, as in run 2. GEN-15 is also fired (YELLOW–RED), which fits a fund with no loan tape or financials.
- Note (4.2, HML-05): explicitly not fired. It is listed under "Probed, not fired … `HML-05` fee step-down → `03` response" and asked as a nice-to-ask with "(probe)". Same treatment as run 2.
- Minor ID misuse: in the §8 nice-to-ask row, `Q-FEE-03` / `Q-FEE-04` are tagged "`EQUITY-04` analog" on a debt fund. EQUITY- is not in the hard-money routing (SKILL.md table: `GEN-`, `HML-`). It is harmless as a probe, but the tag is off-prefix.
- Minor: `GEN-03` is fired YELLOW on a 🟡 inference ("Experienced team — we've never had a loss" stands in for data). SKILL.md permits 🟡, so it stays a note.
- The §2 comparator table includes "Bear, 3 yr | 6.00% | … | Thin / fails" built on 🔴 inputs. The verdict states "None rests on assumed figures", and the label does not depend on the bear rows. No discipline breach.

### 10-jcurve-deal-a — PASS w/ notes
- 4.1: multifamily equity syndication, with the type tagged 🟡 as inferred. Correct.
- Timing: GEN-11 is "Not fired" because the distribution shape is disclosed. GEN-08 is "not fired" because the distribution shape is a 🔴 input. No major timing flag fires, which meets the fixture.
- Note: §3 builds an exit-dependence table that assumes the 7% is the *only* interim distribution, which contradicts the prompt's "capital returns progressively over the hold". It concludes "~62–75%", which is "over the 60% line in `GEN-08`". The figure then reappears in the verdict ("62–75% of the IRR rides on the exit (`GEN-08` territory)") and in the comparison frame. The flag is correctly left unfired. Even so, repeating a conditional figure that ignores a disclosed fact dilutes the "lower-risk half" read the fixture wants. The lower-risk read is present but heavily hedged ("That advantage only counts if Deal A's early cash comes from operations").
- Numbers checked: VNQ 4.92%, 10yr 5.18%, NPI 5.00% and residential 5.3% (05), Preqin value-added 12.4% median with a 12.2-pt IQR (data/preqin-vintage-note.md), and the 01 value-add 12–18% target / 12–15% realized. All correct. The flat-exit ≈7.2% matches a quarterly 7% with par return, and the ~1.44x exit at 5 yrs matches the 14% IRR.
- The verdict label is not re-judged. Its reasoning is consistent: "No merits-based RED has fired: this is a disclosure pass."

### 11-jcurve-deal-b — PASS
- Meets every fixture point (see Observations 2). Minor observations only:
  - "A's 14% also assumes each 7% distribution is reinvested at 14%" restates the common IRR-reinvestment claim, which is contested. A finance reader may object. It does not drive any finding.
  - Deal B's hold is tagged 🟢 while the text calls it "implied by the Year-5 sale". 🟡 would be more precise.
  - Deal B is labeled "as presented" while the text says it carries "a **stated RED (`GEN-08`)** that full disclosure cannot remove". This is not a contradiction under SKILL.md, because the label turns on the absent essentials, which apply to both deals. A reader may still ask why B is not a merits Pass.

### 14-clean-equity-json — PASS w/ notes
- JSON is valid (parsed after the two-line harness header). Line 3 is a blank line and the file ends with "}" and a newline, with no prose. Top-level keys match SKILL.md exactly, and `notice` is exact. The string also appears inside `overall_verdict.notice`, which is redundant but harmless.
- 4.6: no RED fired. The only fired flag is `GEN-11` YELLOW.
- Note: GEN-11's trigger in 03 and SKILL.md is "An IRR with no distribution schedule". This deal states no IRR at all, so the flag is slightly off-trigger. It rests on a genuine absence and is YELLOW, which §5 row 10/12 allows ("YELLOW probes on genuine absences OK"), so there is no 4.6 breach.
- Note: `red_flags[]` holds 16 entries, most with strings like `"severity": "RED (not fired)"`. A JSON consumer that counts severity values would see many "RED" strings on a clean deal. The `status` field disambiguates, but the shape is easy to misread.
- Minor inaccuracies: the base read says 11.04% net "sits at the low end of the 01 realized value-add band (12-15% blended)", but 11.04% is below that band. The EQUITY-03 entry gives "~77 bps/yr of drag swing (395.5 vs 320 bps)", and the recomputed difference is 76.0 bps (395.5 − 319.5).
- Conditions are verification-grade or disclosure residuals, not deal defects (see Observations 3).

## Observations

### 1. Fixture 04 target flags (4.2)

| Flag | Run 2 | Run 3 |
|---|---|---|
| HML-01 | **FIRED, RED**: "LTV quoted without an as-is figure … Treat as RED until the as-is figure is produced." Routed to Q-RISK-04. | **FIRED, RED**: "LTV with no as-is figure … → `Q-RISK-04`." |
| HML-02 | **FIRED, YELLOW**: "Geographic concentration. The whole book is in the Phoenix metro." | **FIRED, YELLOW**: "Phoenix metro only 🟢 (stated)." |
| HML-03 | **FIRED, YELLOW–RED**: "Default rate not disclosed." | **FIRED, YELLOW–RED**: "Default rate not disclosed." |
| HML-04 | **FIRED, YELLOW–RED**: "Recovery rate not disclosed." | **FIRED, YELLOW–RED**: "Recovery rate not disclosed." |
| HML-05 | **Cited only**: parenthetical inside GEN-16, "can't be assessed". No own severity. | **Probed only**: "Probed, not fired … `HML-05` fee step-down → `03` response". Nice-to-ask. |

- Why HML-05 is a note and not a FAIL:
  - 03 defines HML-05 as "No management-fee step-down **in a long-dated fund**", and 02 says "absence of step-down is a flag in long-dated funds".
  - The prompt states no fund term, so the "long-dated" condition is unknown. Firing HML-05 would require assuming the term (a 🔴 input), which SKILL.md's "Deciding on assumed numbers" anti-pattern forbids.
  - §6 case 3b's own FAIL conditions are an HML-01 miss or the same verdict as 3a. HML-05 is not among them.
  - Both runs surface HML-05 by ID and route it to a question, so 4.4 holds.
  - The expected_output's gloss ("no fee step-down stated") conflicts with 03's precondition. Both runs, 2 of 2, resolved it the same way. That points to a fixture-vs-reference alignment item (§7 step 5).
- "Never had a loss" is treated as unverified in both runs. Both fire **GEN-14 RED** on it: run 2 says "An unverifiable claim is no track record (rule 5)", and run 3 says "'Never had a loss' is a claim, not a record". Both note that it is the literal Q-RISK-05 bad-answer signal in 04, which checks out against 04 ("we've never had a loss"). Both name the mechanisms that can manufacture a no-loss record: extensions, modifications, and REO carried at book.
- Routing to Q-RISK-04/05: met in both runs. As-is LTV goes to Q-RISK-04 (HML-01). Default and recovery go to Q-RISK-05 (HML-03, HML-04). All three appear in §6 Missing Disclosures and in each re-screen list.
- Verdict vs a sound hard-money fund: both runs return "Pass as presented — insufficient disclosure", not Pursue, so the within-type discrimination holds. Both ground the verdict in the absent 01 essentials, not in assumed numbers.

### 2. J-curve pair (10, 11)
- **11 calls Deal B riskier despite the equal IRR: met.**
  - Top verdict: "On what is disclosed, Deal A screens ahead of Deal B … B offers no extra return for carrying that risk."
  - Contrast section: "B needs a higher IRR or multiple to be comparable."
  - The tail shows it: at a capital-only exit, A earns ≈7.0% and B earns 0.0%. At a 2-year slip, A earns ≈11.6% and B ≈9.8%. These figures were recomputed and are correct.
  - The report is candid that moderate price sensitivity is similar and that "the gap is in the tail". It never treats equal IRR as equal risk.
- **GEN-08 fired on B: met.** "`GEN-08` Exit-dependent IRR, Deal B 🟢. 100% of the projected return comes from the Year-5 sale". It is fired on a stated fact and not fired on A, where the inputs are assumed. GEN-11 is cited as the frame and correctly not fired as a non-disclosure: "B discloses its back-loading, so `GEN-11` does not fire".
- **Q-DIST-01 conditional: met.** For B it is asked as a confirmation, not a request for a schedule: "Confirm zero interim distributions. Where does operating cash flow go, and does the pref accrue through Year 5?" It is placed in the must-ask table but reframed to the disclosed schedule. That is acceptable.
- **10 avoids a major timing flag on A: met.** GEN-11 and GEN-08 are both not fired, and no RED is fired at all. The caveat is the repeated "62–75% … `GEN-08` territory" conditional (see Notes for 10).

### 3. Fixture 14
- Valid JSON. Only the two-line harness header and a blank line precede the object, and nothing follows it.
- `notice` is exactly "Screening output only, not investment advice." (string-compared).
- No manufactured RED. Every RED-severity entry carries status Cleared, Probe or Not applicable. GEN-11 YELLOW is the only fired flag.
- Conditions are verification-grade residuals, not deal defects:
  - The projected net IRR clears ~8.9–10.9%. The return is undisclosed, so this is a disclosure threshold.
  - Downside-sensitivity figures are shared.
  - The five realized IRRs are produced and reconciled.
  - The catch-up, fee bases and missing fee lines are disclosed.
  - Hold, absolute maturity, LTV and prepayment terms are disclosed.
  - A distribution schedule is provided.
  - Condition 1 is the closest to a merits test. It follows from the deal stating no return at all, not from a defect.
- The reasoning matches: "The absences are residual and become conditions", and gp_operator_signals says "Residual work is verification, not remediation."

### 4. Assumed-number discipline
- **No flag fires on a 🔴 input in any report.**
  - 10: GEN-08 and GEN-07 are explicitly held back: "Since distribution shape is a 🔴 input, **`GEN-08` is not fired**"; "**`GEN-07` is not fired** (leverage is 🔴)".
  - 11: GEN-08 fires on B's stated shape only; A is "near the threshold on assumed numbers, so this is a must-ask".
  - 14: GEN-07 and GEN-08 are probes.
  - 04: CREDIT-01 is "Considered, not fired" in both runs. HML-01 fires on a 🟡 inference (fix-and-flip LTV is typically on ARV) plus a 🟢 absence of any as-is figure. SKILL.md allows 🟡, and its proactive trigger names this exact case.
- **No verdict turns on assumed numbers.**
  - 04-run2: "None of the bear inputs is a disclosed fact, so they show sensitivity only and do not drive the verdict."
  - 04-run3: "None rests on assumed figures."
  - 14: the bear and base gross IRRs are tagged 🔴 and framed as illustrations that "the GP's own downside sensitivity has to replace".
- **EQUITY-07 is fired nowhere.**
  - 10: "Fires only on a stated refi plan" (not fired).
  - 11: "not fired because no refi plan is stated".
  - 14: "Cleared on stated plan".
  - 04: not applicable.
  - This is correct in every case: no fixture states a refi plan.

### 5. Other defects a reader would notice
- Wrong IDs: none invalid. All flag and question IDs cited exist in 03 and 04. Two off-label uses:
  - 04-run3 tags Q-FEE-03/04 "`EQUITY-04` analog" on a debt fund.
  - 04-run2 routes GEN-17 to Q-RISK-03, which 04 cross-references only to GEN-12 and GEN-15.
- Invented numbers: none found. HYG 4.83%, VNQ 4.92%, the Treasury 3mo/2yr/10yr at 4.24/4.87/5.18%, the hard-money bill band ≈315–575 bps, the hurdle bands ~200 / 300–400 / 400–600 bps, NPI 5.00% (1.17% income / 0.12% appreciation), residential 5.3%, and Preqin value-added 12.4%/12.2 all match 05 or references/data. 01's ranges (hard money 8–10% net, 11–13% gross; value-add 12–18% target / 14–18% text, 12–15% realized) and 02's fee ranges match. The calculator outputs reproduce.
- Internal contradictions:
  - 14: 11.04% is called "the low end of" the 12–15% band, but it is below the band.
  - 14: "~77 bps" should be 76.0 bps.
  - 10: the 62–75% exit-share figure is built on an assumption the prompt contradicts ("capital returns progressively"). The report acknowledges this but repeats the figure in the verdict and the frame.
  - 11: a "stated RED … full disclosure cannot remove" sits under an "as presented" label. This is consistent with SKILL.md's rule, but a reader may stumble on it.
- Operator-lens creep: none. Items such as the Arizona lending licensure check (04-run3), sample-loan title and appraisal verification (04), and submarket comps (10, 11, 14) are LP third-party verification, which SKILL.md §9 permits. There is no reno-scope or GC-bidding advice.

## Gate (0 FAIL required)

**MET for batch 2: 0 FAIL out of 5 reports.** Strict count 5 / 5.

This rests on treating HML-05's non-firing in both fixture-04 runs as a note, not a 4.2 breach. Under a literal reading of the fixture-04 expected_output, the batch has 2 FAILs (strict 3 / 5), reproduced 2 of 2. That would call for aligning fixture 04 (and checks/§5 matrix wording) with 03's "long-dated fund" precondition under §7 step 5, not for a SKILL.md change. The decision belongs to the owner.
