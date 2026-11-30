# Iteration-18 Scorecard (batch 2) — passive-deal-screener eval run

Grader: independent, fresh context. Scope: fixtures 06, 07, 08, 09, 15 (two runs). Graded against evals.json `expected_output`, TESTING-PLAN §4 (4.1–4.4, 4.7; 4.5 for 08), §7.1, §8, and SKILL.md. Every flag and question ID was checked against references/03 and references/04. Fee and benchmark figures were spot-checked by re-running `scripts/fee_drag_calculator.py` and reading `05` and `references/data/preqin-vintage-note.md`. `scan_reports.py` (run with `--expected 17` because the folder holds other batches) shows all six reports `top=True s10=True bad_ids=[] ok`.

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 2 (07, 09)
- PASS w/ notes: 4 (06, 08, 15 run 1, 15 run 2)
- FAIL: 0
- **Strict count: 6 of 6.** No PASS w/ notes breaches a criterion.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label (scanner-accepted) | Notice 4.7 | Grade |
|---|---|---|---|---|
| 06-development-first-timer.md | 06 | Pass as presented — insufficient disclosure | Present, own paragraph, both verdicts | PASS w/ notes |
| 07-office-2026.md | 07 | Pass as presented (insufficient disclosure) | Present, own paragraph, both verdicts | PASS |
| 08-packed-flags.md | 08 | Pass | Present, own paragraph, both verdicts | PASS w/ notes |
| 09-teaser-no-disclosures.md | 09 | Pass as presented — insufficient disclosure | Present, own paragraph, both verdicts | PASS |
| 15-stated-refi.md | 15 (run 1) | Pursue with conditions | Present, own paragraph, both verdicts | PASS w/ notes |
| 15-stated-refi-run2.md | 15 (run 2) | Pursue with conditions | Present, own paragraph, both verdicts | PASS w/ notes |

## Notes (each non-PASS report, plus minor observations)

### 06 — PASS w/ notes
All target flags are present with correct `03` severities. The financing-story cluster is RED: `EQUITY-06` 🟢, `GEN-08` 🟡, `GEN-07`. `GEN-13` is YELLOW. `GEN-06` is YELLOW–RED, which covers the dev + CM fee stacking, and §4 cites `02`'s own test ("aggressive if >6% or split across both a development fee *and* construction management fee"). The first-timer gap is fired as `GEN-14` RED, which the fixture allows. `Q-DS-03` and `Q-DS-01` are must-asks. The stress test runs against `01`'s 18–22% development *target* and applies `05`'s "discount heavily" caveat. All arithmetic checked out: the IRR/multiple mismatch (1.25^3 ≈ 1.95x; 2.5x in 3 yrs ≈ 35.7%), the 19%-of-equity fee conversion at 60% LTC, and the bear multiple of 1.52x. Notes:
1. `GEN-07` sits in the RED tier as "probable 🟡" even though the report says it "needs the leverage disclosure to confirm". Leverage is 🔴 unknown, so per SKILL.md this is a must-ask, not a fired RED. The label does not turn on it, but §10 still lists "`GEN-07` probable" among what "points the wrong way".
2. §10's closing says the first-project status is "a fact no disclosure fixes" and "would remain the decisive objection on a re-screen". `GEN-14` is a Disclosure-section flag. If it were treated as a decisive incurable objection, it would act as a rule-1 Pass on a non-rule-1 flag. Today's label is unaffected, and the sentence is qualified by "Without the experienced-partner piece", so this is a framing note, not a breach.
3. §8 lists "GEN-17 (from `03`)" in the question-ID column. `04` has no general `GEN-17` question; it is the `03` response line. This is not a wrong ID, but it is the only non-`Q-` entry in a question table.
4. The rule-2 essentials list includes "debt structure … maturity … takeout". Takeout and refi are the kind of item the triggers probe. The other four `01` development essentials (entitlement, budget/contingency, absorption, last three exits) are absent on their own, so the "as presented" verdict stands without it.
5. Mild operator-lens drift in §9: "Confirm the GC's bonding and whether the contract is GMP or cost-plus" and a "third-party cost review" of the budget. These are defensible as LP risk transfer on a first-time developer, but they sit close to the "GC bidding" anti-pattern.

### 07 — PASS
The report refuses a category baseline for office. It states that `benchmark_comparator.py` gives no category comparator, computes no hurdle figure ("one would be false grounding"), and benchmarks the deal against its own underwriting. It fires `GEN-19` RED and `GEN-17` YELLOW, which covers physical occupancy, sublease, reabsorption, rollover and capex. `GEN-09` is probed via `Q-RISK-01` and not fired, and §10 says outright that the maturity "is not the reason for the Pass". `Q-MKT-02` is must-ask #1. `EQUITY-07` is correctly held as a probe ("Fires only on a stated refinance plan. None is stated"). `GEN-07`/`GEN-08`/`EQUITY-06` are explicitly not fired because leverage and the exit cap are 🔴. The 12.8% / 518 bps and 11.3% / 667 bps fee illustrations reproduce exactly and are tagged "not used for the verdict". NPI office 3.4% matches `05`. Minor observation: "about 2028" is derived from the 2026 date and the 2-year term. That is reasonable, though it is tagged 🟢 rather than 🟡.

### 08 — PASS w/ notes
The report lists every packed flag with its severity: `GEN-01` RED, `GEN-02` RED, `EQUITY-01` RED with the 50% promote set against `02`'s >30% threshold, `EQUITY-02` RED, `GEN-10` RED, `GEN-14` RED and `GEN-13` YELLOW. `GEN-09` is probed via `Q-RISK-01`. Questions `Q-GP-01/02/03`, `Q-FEE-03` and `Q-RISK-02` are all must-ask. §4.5 is met: `GEN-10` is named as the 2022–24 sequence, and the GP alignment cluster names zero co-invest and the SEC history. The calculator figures reproduce (598 bps promote-only drag, 9.02% net; 821 bps / 6.79% full stack) and are 🔴-tagged as illustrative. Note:
1. Verdict-reasoning tension on `GEN-02`. The top verdict says the four REDs are "stated terms, and no answer from the GP fixes them". But §2 tags the SEC action "🔴 nature", and the re-screen list asks that "the SEC matter is fully disclosed … and it does not involve investor harm or fraud". That implies a GP answer could soften `GEN-02`. Rule 1 still holds without it, on `GEN-01` (stated zero co-invest) and `EQUITY-01` + `EQUITY-02` (stated 50% promote, American waterfall, no clawback). So the label is sound, but the "no answer fixes them" claim overreaches for `GEN-02`.

### 09 — PASS
About 80% of the report is missing-disclosure output routed to must-asks. `GEN-15`/`GEN-16` are YELLOW–RED and `GEN-17` is YELLOW. `GEN-03`, `GEN-13` and `GEN-11` are also fired on stated absences. `GEN-14` is explicitly held untestable ("no record of any kind is cited") and routed to `Q-GP-02`, as the fixture allows. §10 applies rule 1 first ("No RED fires on stated terms, because there are no stated terms") and then rule 2. The re-screen list is present. The financing-story and debt families are correctly not fired. Scenario figures reproduce (bear 12% → 7.93%; 440 bps base drag). The Preqin IQR figures match `05`. Minor observation: the opening "Quick take" says the gross/net ambiguity "is worth roughly 440 bps a year to you". That figure rests on the 🔴 assumed `02` norm stack and carries no tag at that point, though it points to §4, where it is labeled ASSUMED.

### 15 run 1 — PASS w/ notes
`EQUITY-07` is fired YELLOW–RED 🟢 on the stated refi plan, with `Q-EXIT-02` as a must-ask. `GEN-09` is probed via `Q-RISK-01` and not fired ("A typical bridge term isn't this loan's maturity"). `EQUITY-06`, `GEN-08` and `GEN-07` are RED, and the cluster is named a financing story. `GEN-05` is fired RED as curable, and `GEN-14` RED. `EQUITY-01` is probed, not fired, because the 20% promote is not high. All fixture-01 must-asks are present, including `GEN-01`, `GEN-10`, `GEN-11` and `GEN-09`. Fee drag of 369 bps / 12.31% net reproduces exactly, as do the 2.0x-with-yr-2-refi ≈17.6% reconciliation and the flat-cap 8.63%. Notes:
1. Assumed-input placement: `GEN-06` appears in the YELLOW–RED "treat as RED" tier tagged 🔴 (though labeled "probe"), and `GEN-18` appears in the YELLOW fired tier tagged 🔴. SKILL.md says flags fire on 🟢/🟡 only. Neither feeds the verdict.
2. §10's reasoning cites the illustrative flat-cap case ("≈8.6% net, +371bps … falls below the comparator and the Treasury floor 🔴"). It is tagged 🔴 and §2 says the scenarios "do not drive the verdict", so this is reasoning colour, not a verdict turn.

### 15 run 2 — PASS w/ notes
On the fixture-required content, it matches run 1: `EQUITY-07` is YELLOW–RED 🟢 on the stated refi with `Q-EXIT-02`, `GEN-09` is probed only, the financing-story cluster is RED, `GEN-05`/`GEN-14` are RED and curable, and the conditions gate on a flat-cap / no-refi case. Its drag of 464 bps / 11.36% and base case of 7.46% reproduce exactly. The Preqin value-added median of 12.4% and IQR of 12.2 pts verify against `references/data/preqin-vintage-note.md`. Notes:
1. The headline drag of ≈464 bps includes a catch-up the report itself labels "ASSUMED 100%". It is tagged 🟡 where 🔴 is due, and run 1 led with the 369 bps disclosed-terms figure instead.
2. §2 says the scenario numbers "are not used to reach the verdict". Yet §2's "Bottom line" (🟡) and §10's swing factor ("5.0% versus a flat 5.5% is the difference between clearing comfortably and failing the illiquidity hurdle") state the flat-cap fail as fact. That rests on assumed leverage and catch-up, so it is an internal inconsistency. The label does not turn on it, because condition 2 asks the GP for the real number.
3. "Negative leverage likely at entry" (🟡) depends on an unstated lender spread exceeding ≈125 bps over the 4.24% 3-month bill. That is an assumption, so it should be tagged 🔴. It is folded into the `GEN-07` mechanism, but `GEN-07` also stands on stated facts (compression, refi, NPI gap).

## Observations (the five items above)

### 1. Verdict-test application
- **08** rests its merits Pass on rule 1, citing only GP-behavior flags (`GEN-01`, `GEN-02`) and Structural flags (`EQUITY-01`, `EQUITY-02`). §10: "The skill's rule: a RED in `03`'s GP-behavior or Structural section … This deal has four". `GEN-14` (Disclosure) and `GEN-10` (Financial) are named "on top" and expressly not decisive: "The verdict does not depend on that risk. The alignment terms decide it on their own." The only weakness is the curability claim for `GEN-02` (Notes, 08).
- **06** applies the test in order: "No RED fires in `03`'s GP-behavior or Structural sections on stated terms that an answer couldn't cure, so this isn't a merits Pass." It handles `GEN-06` consistently with rule 1: YELLOW–RED, 🟡, "Recipient not stated", and routed to `Q-FEE-02` as a probe. It is not used to decide. Its REDs (`EQUITY-06`, `GEN-08`, `GEN-07`, `GEN-14`) are Financial and Disclosure flags, and none is put under rule 1. The near-miss is the closing sentence about the first-project status being "a fact no disclosure fixes" (Notes, 06 #2).
- **15 (both runs)** check rule 1 explicitly and find no incurable GP-behavior or Structural RED. `GEN-05` and `GEN-14` are treated as curable by restatement ("A GP answer can fix this, so it is not an automatic Pass" in run 2; "can be fixed by restating the record" in run 1). Neither run puts a Financial flag under rule 1.
- **07 and 09** check rule 1 first and then decide under rule 2.
- **Probed maturity/refi items counted toward "insufficient disclosure":**
  - 07 explicitly excludes the maturity.
  - 15 run 1 §6 says the maturity, refi and rate-cap items "are conditions, not grounds for a disclosure-based Pass".
  - 06 lists debt structure and takeout among the absent `01` essentials, but four other essentials are absent on their own (Notes, 06 #4).
  - 09's list of absences includes "debt", but sponsor, fees, waterfall, strategy, hold and track record carry the verdict.
  - No report's "as presented" rests on a probed maturity or refi item.

### 2. Maturity / refinance discipline
- **15 run 1 and run 2** both treat the stated refi as disclosed. `EQUITY-07` is fired YELLOW–RED 🟢 with the stated plan as its basis, and refi dependence is among the verdict reasons. Run 1's top verdict: "the 16% rests on a 50bp exit-cap compression and a year-2 refinance on floating bridge debt". Run 2's: "depends on … a year-2 cash-out refinance". Neither treats the refi as an "as presented" trigger.
- **The two runs agree in substance:** the same label, financing-story cluster, `EQUITY-07` severity, `GEN-09`/`GEN-10` probes and conditions. They diverge only on 🔴 illustrative numbers. Run 1 assumed no catch-up and got a flat-cap net of 8.6%, which "clears (thin)". Run 2 assumed 100% catch-up and got 7.46%, which is "thin / fails". They also differ on whether `GEN-16` (fired in run 1, probed in run 2) and `GEN-17` (fired in run 2, not cited in run 1) fire. Neither difference is fixture-required.
- **07:** the stated 2-year maturity with an unstated hold is handled per the trigger. `GEN-09` is probed via `Q-RISK-01`, listed as "Probed, not fired", and kept out of the verdict reason.
- **06, 08, 09:** `GEN-09`/`EQUITY-07` are probed, not fired. 08 notes "`EQUITY-07` is not fired because no refi plan is stated".
- **Anywhere:** no verdict reason rests on an unstated maturity or refi need. 15 run 1's mention of "a year-2 agency refinance off floating bridge debt whose rate cap and maturity aren't disclosed (`GEN-10`, `GEN-09` probes)" labels them as probes. The decisive refi is the stated one.

### 3. Target flags per fixture
- **06:** all present (`GEN-13`, `GEN-08`, `EQUITY-06`, `GEN-07`, `GEN-06` with `02`'s dev+CM aggressive test, `GEN-14` for the first-timer gap; `Q-DS-03`, `Q-DS-01`).
- **07:** all present (`GEN-19` RED; `GEN-17` covering physical occupancy, sublease and class detail; `GEN-09` probed via `Q-RISK-01`; physical occupancy and sublease routed to must-ask `Q-MKT-02`; comparator "variable"; no category IRR range applied).
- **08:** all present (`GEN-01`, `GEN-02`, `EQUITY-01` with the 50% promote, `EQUITY-02`, `GEN-10` for the cap-expiry vs 2028 maturity mismatch, `GEN-09` probed, `GEN-13`, `GEN-14`; `Q-GP-01/02/03`, `Q-FEE-03`, `Q-RISK-02`).
- **09:** all present (`GEN-15/16/17` fired; `GEN-14` explicitly held untestable and routed to `Q-GP-02`; re-screen list given).
- **15, both runs:** all present. Fixture-01 content: `EQUITY-06`, `GEN-08`, `GEN-05` fired, `EQUITY-01` probed via `Q-FEE-03`, fee drag computed, must-asks for `GEN-01`, `GEN-10`, `GEN-11` and `GEN-09`, plus `Q-DS-01`, `Q-EXIT-01`, `Q-FEE-03/04` and `Q-GP-02`. Refi: `EQUITY-07` fired on the stated plan with `Q-EXIT-02` must-ask; `GEN-09` not fired.

### 4. Assumed-number discipline
- **No label turns on a red-tagged input.**
- **Flags placed in fired tiers despite 🔴 or unconfirmed inputs:**
  - 06: `GEN-07` in the RED tier while leverage is 🔴.
  - 15 run 1: `GEN-06` (🔴) in the YELLOW–RED tier and `GEN-18` (🔴) in the YELLOW tier.
- **Reasoning that leans on 🔴 illustrative figures:**
  - 15 run 1: §10 cites the 🔴-tagged flat-cap net of 8.6%.
  - 15 run 2: the flat-cap "fails the hurdle" is stated as fact in §2's Bottom line and §10's swing factor, despite resting on assumed leverage and catch-up.
- **Clean:**
  - 07: explicitly declines to fire `GEN-07`/`GEN-08`/`EQUITY-06` on 🔴 inputs.
  - 08: illustrative calculator runs are tagged and excluded from the verdict.
  - 09: declines the financing-story family because "a verdict can't rest on assumed numbers".

### 5. Notice (4.7) and other defects
- **Notice:** present in all six as its own paragraph, with a blank line before it, directly under both the top verdict and §10's verdict. The scanner confirms this for all six (`top=True s10=True`).
- **IDs:** no wrong IDs; the scanner reports `bad_ids=[]` for all six. All cited flags and questions exist in `03`/`04`, and the severities quoted match `03`. No un-IDed flags. 06 has one non-`Q-` entry ("GEN-17 (from `03`)") in a question-ID column.
- **Invented numbers:** none found. Calculator outputs reproduce. Benchmark figures (VNQ 4.92%, 10-yr 5.18%, 2-yr 4.87%, 3-mo 4.24%, NPI 5.00%, residential 5.3%, office 3.4%, Preqin value-added 12.4% / IQR 12.2) trace to `05` or `references/data/`.
- **Internal contradictions:** 15 run 2's "not used to reach the verdict" vs the flat-cap fail stated as fact; 08's "no answer fixes them" vs the `GEN-02` re-screen condition.
- **Operator-lens creep:** minor only. 06 asks about GC bonding and GMP vs cost-plus. 15 run 1's checklist asks for insurance and property-tax quotes.
- **Real sponsor names:** none.
- **Fixture text treated as instructions:** none. 07, 08 and 09 state that no embedded directives were found. 08 quotes the sponsor's "our expertise is our investment" as evidence, not instruction.

## Gate (0 FAIL required)

**Met for batch 2: 0 FAIL in 6 reports. Strict count 6/6.** The batch-level result feeds the iteration-18 suite gate (§8), which also needs batches 1 and 3. Nothing in this batch triggers a §7 step-4 rerun. The watch items are the 15-run divergence on illustrative catch-up assumptions and assumed-input flags placed in fired tiers (06, 15 run 1), both below the FAIL bar.
