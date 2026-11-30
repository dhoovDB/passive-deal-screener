# Iteration-15 Scorecard (batch 1) — passive-deal-screener eval run

Grader: independent, fresh context. Graded against evals/evals.json `expected_output` (ids 3, 5, 7, 12, 13), TESTING-PLAN §4 (4.1–4.4, 4.7; 4.6 for clean cases), §7.1, §8, and SKILL.md (sha256 b6e6b318e15f). Every flag and question ID was checked against references/03 and references/04. Numbers I re-ran: benchmark_comparator.py (office → "none - variable class") and fee_drag_calculator.py for every fee figure the reports cite (07: 518/469 bps; 03: 371 bps; 05 B: 387 bps; 12: 396 bps / 11.04%). All matched.

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 2 (03, 12)
- PASS w/ notes: 3 (05, 07, 13)
- FAIL: 0
- **Strict count: 5/5.** No report breaches a criterion. Every "w/ notes" is a defect a reader would notice, but none touches a target flag, a verdict, the notice or §4.6.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label (scanner-accepted) | Notice 4.7 | Grade |
|---|---|---|---|---|
| 03-hard-money-sound.md | 3 (case 3a, sound HML) | Pursue with conditions | OK (lines 6, 202; own paragraph, blank line before) | PASS |
| 05-private-credit-concentrated.md | 5 (case 4, credit concentration) | Pass as presented (insufficient disclosure) | OK (lines 8, 214) | PASS w/ notes |
| 07-office-2026.md | 7 (case 6, office variable) | Pass as presented — insufficient disclosure | OK (lines 8, 225) | PASS w/ notes |
| 12-clean-equity.md | 12 (case 10, clean equity) | Pursue | OK (lines 6, 179) | PASS |
| 13-clean-credit.md | 13 (case 11, clean credit) | Pursue with conditions | OK (lines 6, 215) | PASS w/ notes |

## Notes (each non-PASS report, plus minor observations)

### 05: PASS w/ notes
- **Wrong severity on a cited ID.** §5 puts `GEN-17` under "YELLOW–RED (treat as RED until answered)". `03` rates GEN-17 **YELLOW**, and the report gives no reason for raising it. (GEN-16 in the same block is correctly YELLOW–RED.) GEN-17 is not a target flag for this case, so 4.2 holds, but the severity is wrong.
- **The verdict's counts don't match the report.** §10 says "Two of the four facts given are structural risk multipliers", but the prompt gives five facts (12% net IRR, ~2.5x, 60% sector, 2% fee, senior secured). It also says "Three of the five `01` essential disclosures for private credit are absent or only partial", while §6 marks all five as absent or partial (loan count absent, sector mix partial, leverage partial, seniority partial, default/recovery absent).
- `HML-05` is probed on a private-credit fund. That prefix is outside SKILL.md's credit routing (`GEN-`, `CREDIT-`), although `02`'s private-credit table does make no-step-down a flag. It is probed and not fired, so this is minor.
- What's correct: CREDIT-01 is RED on the 🟢 2.5x against `02`'s 1.5x trigger. CREDIT-02 is YELLOW. GEN-16 fires. The levered-vs-unlevered question goes to Q-RISK-06 with an intact bad-answer signal. The report correctly notes that no `04` question carries CREDIT-02 and uses the `03` response instead. The bear and tail arithmetic is internally consistent: 7.2% book loss gives 25%/18% of equity, and wipeout comes at 29%/40%.

### 07: PASS w/ notes
- **Comes close to the variable-class anti-pattern without breaching it.** §2 correctly says "No category benchmark applies" and that the comparator returns "none - variable class", and it applies no `01` IRR range. But it then says "On paper, 18% clears any Treasury-plus-premium hurdle", which is a "clears" read on a variable class. It also uses the 2025 NPI office return (3.4%, a one-year trailing figure) to infer that "18% … needs roughly 14–15 points from leverage plus appreciation". That inference is tagged 🟡, fires nothing, and `05` frames the NPI overlay this way. Still, it is the kind of category anchoring SKILL.md asks the report to avoid for office. It is not the FAIL condition ("applies a category IRR range to office").
- The Q-FEE-03 bad-answer signal leaves out the core dodge in `04` ("Deal-by-deal with high promote and no clawback"). The cell reads only "Can't explain the catch-up; 'you get paid when we get paid.'" Minor, because the question is probed.
- What's correct: GEN-19 is RED, GEN-17 YELLOW, GEN-16 and GEN-15 YELLOW–RED, GEN-11 and GEN-13 YELLOW. All severities match `03`. Q-MKT-02 is the first must-ask. Physical occupancy and sublease go to must-asks. The "seven office essentials, two disclosed" count matches `01` exactly.

### 13: PASS w/ notes
- **A YELLOW-section item with no `03` ID.** §5 YELLOW contains "Fee-base observation (`02` threshold; no `03` ID)", which says that 1.5% on gross assets at 1.1x is about 310 bps of NAV, "above `02`'s >2% aggressive line when restated on equity". The arithmetic is right (1.5% × 2.0 + 1.0% × 0.1 = 3.1%), and so is the tier reading. But the item sits under the YELLOW header against a disclosed, standard BDC fee term, and SKILL.md asks for every flag to be cited by `03` ID. It is not RED and not a fired ID, so 4.6 holds. It is the closest thing in this batch to a YELLOW raised against a disclosed fact.
- **The top verdict and §10 disagree.** The top verdict says "The conditions cover three open items", but §10 lists five conditions (seniority, unlevered test, fee terms, liquidity/term, track record/co-invest).
- HML-03/04/05 are cited on a credit fund. HML-03/04 come through Q-RISK-05, which `04` labels "HML / credit fund", so that is acceptable. HML-05 is probed only.
- What's correct: CREDIT-01 is explicitly "Considered, not fired": ~1.1x is under the 1.5x line and the IRR is shown levered and unlevered, which is the Q-RISK-06 good answer. CREDIT-02 is considered, not fired (400+ loans). The coverage tier is not treated as a step-down. The bear-case arithmetic is consistent (2.0% loss × 2.1 ≈ 420 bps, plus 110 bps, gives ~4.7%).

### Minor observations (no grade impact)
- **03:** §5 states that the `01` essential "foreclosure process and workout timeline" is "absent", then lists `GEN-17` as "Probed, unresolved (not fired)". That is slightly inconsistent, since an absent `01` essential is GEN-17's firing condition, but it errs conservative on a sound case. `CREDIT-01` is "probed by analogy" on an HML fund, outside the HML routing. It is not fired and is explicitly grounded ("no 🟢/🟡 fact supports it"). `GEN-16` is shown as YELLOW ("partial") against `03`'s YELLOW–RED, with a stated reason. The report rightly spots that the 72% ARV LTV sitting above the 68% as-is LTV is odd, and routes it to a Q-RISK-04 follow-up instead of firing on it.
- **12:** §6 says "`01` lists prepayment as a core debt disclosure". `01` lists prepayment under Multifamily core/core-plus, not under value-add (the value-add essentials say "debt structure and maturity"). This is a mis-citation, though the probe itself is sound. The top verdict says the open items "sit in the documents you already have", an untagged inference. The Preqin value-add figures (12.4% median, 12.2-pt IQR) trace to `references/data/preqin-vintage-note.md`, not to `05` itself, which the report cites as "(`05`, Preqin note)". That is acceptable.
- **13 / 05 / 03:** Each lists GEN-16 or GEN-17 under a severity bucket with a stated reason for any downgrade. 05's GEN-17 upgrade is the only severity change without a reason.

## Observations (the five items above)

### 1. Discrimination (4.6)
- **12:** No RED fired, and no YELLOW fired: "**RED: none.** **YELLOW: none fired on stated facts.**" Every disclosed fact is listed as cleared by ID: GEN-01, GEN-05/14, EQUITY-01/02, EQUITY-04/05, EQUITY-06, GEN-09, GEN-10 (n/a), EQUITY-07 (not fired), GEN-12/15, GEN-13, GEN-16 (substantially). Probes go only to genuinely absent items (decomposition, leverage, J-curve, affiliates, catch-up, submarket, regulatory). Nothing is manufactured. **Clean pass.**
- **13:** No RED. CREDIT-01 is not fired on disclosed ~1.1x leverage, and CREDIT-02 is not fired. The three YELLOWs (GEN-17 seniority and average loan size, GEN-16 incentive-fee rates, GEN-11 distribution schedule) all rest on facts the prompt does not give, so they are genuine absences. The one soft spot is the un-IDed "fee-base observation" under the YELLOW header (see Notes). **The conditions are verification-grade residuals, not deal defects:** confirming the seniority mix, running the unlevered test on figures the GP already disclosed, incentive-fee rates within `02`, term and liquidity, and track record plus co-invest. None asserts a defect in the deal as described.
- **03:** No HML flag fired. HML-01 is cleared on the as-is LTV, HML-02 on diversification, HML-03/04 on default and recovery through 2020 and 2022–23, and HML-05 on the step-down ("**RED: none fired.**"). The two YELLOWs (GEN-16 for the undisclosed carry and servicing, GEN-11 for the undisclosed payout schedule) rest on genuine absences. **The sound fund is cleared.**

### 2. Target flags (4.2)
- **05:** `CREDIT-01` is **RED** (correct per `03`), grounded in the 🟢 2.5x and tied to the levered 12% ("the quoted 12% is likely the levered figure presented as the headline"), and routed to Q-RISK-06. `CREDIT-02` is **YELLOW** (correct per `03`), for 60% in one sector. `GEN-16` (YELLOW–RED, correct) covers the undisclosed hurdle, carry and catch-up. **All present, all at the correct severity.**
- **07:** Refuses a category baseline ("No category benchmark applies… The baseline is the deal's own underwriting"). The comparator returns "none - variable class", which I confirmed by running it. `GEN-19` is **RED** (correct), with Q-MKT-02 as the first must-ask. GEN-17 is YELLOW (correct). GEN-09 is probed via Q-RISK-01 (see item 4). **All present.**

### 3. Assumed-number discipline
- No flag fires on a 🔴 input in any report, and no verdict turns on one.
- 03: The bear and tail cases are tagged 🔴 and shape no flag. CREDIT-01 is held as a probe because "no 🟢/🟡 fact supports it".
- 05: CREDIT-01 fires on the stated 2.5x. GEN-07 is explicitly not fired because the leverage-share inputs are 🔴. The verdict rests on missing `01` essentials plus stated facts.
- 07: GEN-09 is not fired on the 🟡 inference that the hold runs past month 24.
- 12: All return figures are labeled illustrations at assumed gross IRRs. The 🔴 bear case "Thin / fails" fires nothing.
- 13: The 🔴 bear case is used as a swing factor only. The fee-base observation rests on the stated tier (🟡), not an assumption.

### 4. Maturity / refinance discipline
- **07:** "Debt matures in 2 years", with no hold stated. `GEN-09` is "Probed — not fired … Maturity is stated (2 years); the hold is not", and goes to Q-RISK-01 as must-ask #2. That is exactly SKILL.md's trigger ("Debt maturity stated but hold unstated → probe GEN-09 via Q-RISK-01"). `EQUITY-07` is "No refinance plan is stated, so it does not fire", with Q-EXIT-02 asked. **Correct.**
- **EQUITY-07 across the batch:** It fires in none of the five reports. 07 and 12 explicitly decline it ("No refi stated"), and it doesn't apply in 03, 05 and 13. No report fires it without a stated refi plan, and none of these fixtures states one. **Correct.**
- 05 and 13 adapt Q-RISK-01 to the fund credit facility and keep GEN-09 as a probe. That is reasonable.

### 5. Notice (4.7) and other defects a reader would notice
- **Notice:** Present in all five, word for word. It sits as its own italic paragraph with a blank line before it, directly under both the top verdict and §10's verdict.
- **IDs:** Every flag and question ID cited exists in `03` or `04`. No invented IDs. Where `04` has no question for a flag, reports say so and use the `03` response instead (05 for CREDIT-02 and HML-05, 13 for GEN-17).
- **Wrong severity:** 05's GEN-17 shown as YELLOW–RED (Notes).
- **Invented numbers:** None found. Every benchmark (HYG 4.83%, VNQ 4.92%, 3mo 4.24%, 2yr 4.87%, 10yr 5.18%, NPI 5.00% / office 3.4%, hurdle bands) and every `01`/`02` range checked against the references, and every fee-calculator figure reproduced.
- **Mis-citation:** 12, "`01` lists prepayment" (that is the core/core-plus row, not value-add).
- **Internal contradictions:** 05's verdict counts; 13's "three open items" against five conditions; 03's GEN-17 shown as absent but not fired.
- **Operator-lens creep:** None material. 07's diligence checklist (badge or utility data, a property condition report, capex/TI budget) and 12's T-12 tie-out are third-party verification an LP can request, not operator work.

## Gate (0 FAIL required)

**Met for batch 1: 0 FAIL out of 5.** Strict count 5/5. All five labels are scanner-accepted (not re-judged), and each verdict's reasoning agrees with its own findings: 03 and 13 are merits Pursue-with-conditions on residual gaps, 05 and 07 are "as presented" on substantially absent `01` essentials, and 12 is Pursue with no flags. Whether the suite clears under §8 depends on the other fixtures in this full run, which are outside this batch.
