# Iteration-17 Scorecard (batch 1) — passive-deal-screener eval run

Grader: independent, fresh context. Graded against evals.json ids 1-5, TESTING-PLAN §4/§7.1/§8, SKILL.md (b158205eb1e6), references 01-05. Verdict labels were not re-judged (scanner-accepted). Every numeric claim checked was reproduced: fee_drag_calculator.py reproduces every drag and net figure quoted in 01 (both runs), 02, 04 and 05. Benchmark figures (VNQ 4.92, HYG 4.83, PFF 3.00, 3mo 4.24, 2yr 4.87, 10yr 5.18, NPI 5.00, Preqin value-add 12.4 / IQR 12.2) match `05` and `references/data/`.

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 2 (02, 04)
- PASS w/ notes: 3 (01 run 1, 01 run 2, 03)
- FAIL: 1 (05, criterion 4.1, wrong `03` slice: HML- flags fired on a private-credit fund)
- **Strict count: 5 / 6**. No PASS w/ notes breaches a criterion.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label | Notice 4.7 | Grade |
|---|---|---|---|---|
| 01-multifamily-value-add.md | 1 (run 1) | Pursue with conditions | OK, top and §10 | PASS w/ notes |
| 01-multifamily-value-add-run2.md | 1 (run 2) | Pursue with conditions | OK, top and §10 | PASS w/ notes |
| 02-pref-equity-email.md | 2 | Pass as presented — insufficient disclosure | OK, top and §10 | PASS |
| 03-hard-money-sound.md | 3 | Pursue with conditions | OK, top and §10 | PASS w/ notes |
| 04-hard-money-problematic.md | 4 | Pass as presented — insufficient disclosure | OK, top and §10 | PASS |
| 05-private-credit-concentrated.md | 5 | Pursue with conditions | OK, top and §10 | **FAIL (4.1)** |

In all six, the notice is its own italic paragraph, follows a blank line, and sits directly under both the top verdict and section 10's verdict. 03 (Pursue with conditions) and 04 (Pass as presented) reach different verdicts, so the within-type contrast holds.

## Notes (each non-PASS report, plus minor observations)

### 05 — FAIL, criterion 4.1 (right `03` slice for the deal type)
SKILL.md's branch table routes private credit to `GEN-` and `CREDIT-` only. `03` scopes `HML-` as "hard money / bridge-debt-fund-specific." The report nevertheless fires two HML flags at YELLOW–RED, treated as RED:
- §5: "**`HML-03` · Default rate not disclosed** 🟢 (absent). `04` scopes this flag to credit funds (`Q-RISK-05`)…"
- §5: "**`HML-04` · Recovery rate not disclosed** 🟢 (absent)."
- It also uses `HML-05` as a private-credit criterion. The §4 fee table says "Absence is a flag (`HML-05`)", must-ask #6 cites "`03` → `HML-05`", and condition 4 cites `HML-05`.

The substance is right. Default and recovery history are `01` private-credit essentials, and Q-RISK-05 is the right question. The correct ID is `GEN-17`, which the report already fires; the fee-step-down point belongs to `02`'s private-credit row and `GEN-16`. The verdict does not rest on the HML flags. Two things in the references invite the error, so a fix may belong there: `04` labels Q-RISK-05 "*(HML / credit fund)*" with 03 ref HML-03, HML-04, and `03`'s section is titled "Hard money / private credit." Under TESTING-PLAN §7 step 4, rerun 05 twice before changing anything. Everything else in 05 is sound (see Observation 1).

### 01 run 1 — PASS w/ notes
Meets every fixture-01 requirement:
- `EQUITY-06` and `GEN-08` fire RED.
- `GEN-05` is probed via Q-GP-02 with no evidentiary weight ("unverified until restated").
- `EQUITY-01` is probed via Q-FEE-03.
- `GEN-01`, `GEN-10` and `GEN-09` go to Q-GP-01, Q-RISK-02 and Q-RISK-01. `GEN-11` fires and goes to Q-DIST-01.
- `GEN-09` and `EQUITY-07` are probed, not fired.
- All required questions are present.
- The drag (464 / 369 bps) matches the script.

Notes:
- **The illustrative downside rows contradict their own arithmetic.** The Bear row shows "Equity proceeds hit … −33% / −42% / −56%" in the same row as "At an illustrative 8% gross 🔴: 4.9–5.7% net". A 33–56% cut to exit proceeds on a 2.0x deal implies a gross IRR of roughly 0–7%, not 8%. The Base row's 12% gross is likewise above what its −18% to −30% hit implies. The text calls these "placeholders … They do not forecast this asset", but the side-by-side reads as inconsistent.
- **YELLOW–RED flags are filed under the YELLOW heading.** "GEN-15 (YELLOW–RED) / GEN-17" and "GEN-16 (YELLOW–RED, partial)" sit under **YELLOW**. `03` says to treat YELLOW–RED as RED until answered, and SKILL.md orders §5 RED → YELLOW.
- **GEN-07 is grounded in `05` as SKILL.md rule 4 asks, but loosely.** "10–11 of the 16 points come from leverage plus assumed appreciation" puts renovation-driven NOI growth, which is operational, in the same bucket as financing. The phrasing follows `05`'s own overlay text, so this is not a defect of the run.
- **The top verdict names debt absences in its reasoning.** "…and on floating-rate bridge debt with no disclosed rate cap or maturity." It describes an absence and asserts no maturity need, so it does not breach fixture 01's maturity rule. A cleaner draft would keep maturity in the conditions only.

### 01 run 2 — PASS w/ notes
Meets every fixture-01 requirement. `GEN-05` is fired RED, which the fixture allows, and is cured by Q-GP-02. `GEN-09` and `EQUITY-07` are probed ("Bridge's usual term is not this loan's maturity, and no refi plan is stated"). Section 10 walks the verdict test in order.

Notes:
- **The illustrative scenario puts exit value at total capitalization.** "Removes ≈9.1% of exit value, ≈26% of LP equity → ≈1.74x" works only if exit value equals the ~$143M capitalization (9.1% × $143M ≈ $13M = 0.26 × $50M). The sponsor's 2.0x case needs an exit value well above cost, roughly $180M+. So the flat-cap and bear hits are understated by about a quarter, in the sponsor's favor. The figures are tagged 🔴, but the inconsistency is detectable.
- **§10 states an illustrative result as fact.** "At 6.0%, it fails the hurdle and earns barely 100 bps over a risk-free Treasury" carries no 🔴 tag and no "illustrative" qualifier, though §2 has both.
- **Minor operator-lens creep.** §9 asks for a "Property condition report. Confirms the renovation budget covers the scope." Reno scope is operator diligence (SKILL.md anti-pattern). §6 item 8, "Renovation budget per unit", leans the same way.
- **GEN-17 lists debt maturity and refi assumptions.** These are `01` essentials, so listing them is accurate. But the trigger probes them, and they bolster a fired YELLOW. Harmless here, since the verdict is on the merits.

### 03 — PASS w/ notes
The sound fund is cleared:
- `HML-01` through `HML-05` are each checked and not fired, with reasons tied to the disclosure.
- `CREDIT-01` appears only as a "not fired" line and a nice-to-ask, so nothing is manufactured.
- The benchmark arithmetic is correct: 417 bps over HYG, 476 over the 3-month bill, and the bear case at 167 bps.
- The report noticed that the fixture's ARV LTV (72%) is above its as-is LTV (68%), which is impossible on the same loan balance, and routed it to Q-RISK-04 without firing HML-01. That is a good catch.

Note: `GEN-16` (YELLOW–RED in `03`) is reported under YELLOW beneath "**RED:** None", with the gloss "only partly triggered". That is a mild severity softening against `03`'s "treat as RED until answered". It is defensible because the management fee and step-down are disclosed.

### Minor observations (PASS reports)
- **02.** The illustrative fee stack (8.8% net, 120 bps) is tagged 🔴 ASSUMED and labeled illustrative, so it does not fabricate terms. GEN-03 correctly notes that no `04` question maps to it.
- **04.** Q-DS-02 and Q-RISK-03 are reworded into "debt form" variants. The adaptation is reasonable, and the IDs and bad-answer signals are kept. The "03 response (no 04 entry)" notes for HML-02, HML-05 and GEN-03 are correct.

## Observations (the six items above)

### 1. Verdict-test application
- **01 run 1.** Rule 1 not fired. "The structural REDs that force a Pass on the merits did not fire." The fired REDs (EQUITY-06, GEN-08, GEN-07) are Financial and are not put under rule 1. The GP-behavior section isn't named, but no GP-behavior flag fired (GEN-05 and GEN-01 were probed). Rule 2 is applied next ("core return story is identifiable"), then a merits verdict. Order correct.
- **01 run 2.** Rule 1 not fired, and the most explicit of the six. "The fired REDs (`EQUITY-06`, `GEN-07`, `GEN-08`) sit in `03`'s Financial section". Its one GP-behavior RED, GEN-05, is weighed under rule 1 and correctly ruled curable: "it rests on an unstated basis, and a realized, net-to-LP restatement cures it". Rule 2 then rule 3. Correct.
- **02.** Rule 1 not fired: "no GP-behavior or structural RED fires on stated terms." GEN-03, a GP-behavior YELLOW, is not treated as rule 1. Rule 2 fires on GEN-15/16/17 essentials: sponsor, property, capital stack, pref mechanics, redemption. The reasons do not rest on a probed maturity or refi item. The senior-loan maturity appears only as a re-screen condition.
- **03.** No RED fired. Rule 2: "`01`'s essential disclosures are substantially present." Merits verdict. Correct.
- **04.** Rule 1 not fired: "No RED fires in `03`'s GP-behavior or Structural sections." The two REDs, GEN-14 (Disclosure) and HML-01 (HML), are correctly kept out of rule 1. Rule 2 fires on as-is LTV, default, recovery, sponsor downturn history and fee stack. It counts no maturity or refi items, and it says outright that GEN-09/10 and EQUITY-07 are "not applicable … a bridge loan's usual term is not a refi need." Correct.
- **05.** Rule 1 not fired: "None of the RED flags is a GP-behavior or Structural flag on stated terms." CREDIT-01 is correctly kept out of rule 1.
  - **Rule 2 and the merits verdict.** The report says leverage, seniority and a concentration figure are stated, so `01` essentials are not "substantially" absent. Three of `01`'s six private-credit essentials are present or partly present; loan count and size and default/recovery history are absent. The core risk story, a levered and concentrated senior book, can be screened from what was stated, so a merits verdict with gaps as conditions is consistent.
  - **One tension.** The same report fires default and recovery absence as YELLOW–RED (under the wrong IDs, see Notes), yet treats them as conditions. That is acceptable under SKILL.md's "residual absences become conditions."
  - **CREDIT-01 / CREDIT-02 reasoning is sound.** CREDIT-01 fires on the stated 2.5x against `02`'s >1.5x threshold (🟢). The "levered figure presented as unlevered" point is framed as inference. The unlevered back-out (7.5–8.6% book yield, 67–177 bps over HYG, arithmetic verified) is tagged 🔴 and explicitly kept from deciding the verdict: "it sets conditions rather than deciding the verdict." CREDIT-02 fires YELLOW, and the CREDIT-01 + CREDIT-02 cluster is named.
- **Across all six.** No report puts a Financial, Disclosure, Market-cycle, or HML / private-credit flag under rule 1. No report counts a probed maturity or refi item toward "insufficient disclosure."

### 2. Maturity / refinance discipline in the two 01 runs
- **Run 1.** GEN-09 is "Open: probed, not fired … Bridge debt's usual term is not this loan's term." → Q-RISK-01. EQUITY-07 is "Not fired, because no refi plan is stated." → Q-EXIT-02.
- **Run 2.** Both are "Probed, not fired … Bridge's usual term is not this loan's maturity, and no refi plan is stated." → Q-RISK-01 and Q-EXIT-02, both marked "(probe)" in §8.
- **Verdict reasons.** Neither verdict rests on an unstated maturity or refi need. Both turn on EQUITY-06, GEN-08 and GEN-07. Debt maturity appears only as a condition: run 1 condition 2 and run 2 condition 2 say "maturity plus extensions reach past the 5-yr hold".
- **Borderline phrasing.** Run 1's top-verdict sentence ("no disclosed rate cap or maturity") and run 2's §10 "Second swing: the rate cap and debt maturity, the 2022–24 failure mode" are framed as open questions, not findings.
- **Agreement in substance: yes.** The two runs share:
  - the same label;
  - the same three fired REDs and the "financing story" cluster;
  - the same drag (464 bps with a 100% catch-up, 369 bps with none);
  - the same 9.1% / 16.7% exit-price arithmetic;
  - the same core conditions: flat-cap test, debt terms, realized track record, waterfall.
- **Where they diverge (all within what the fixture allows):**
  - GEN-05 is fired RED in run 2 and probed in run 1.
  - GEN-16 is fired "partial" in run 1 and probed in run 2.
  - The illustrative flat-cap and bear nets differ: run 1 gives 7.9–9.0% and 4.9–5.7%, run 2 gives 8.5–9.5% and 6.2–7.3%. Both are 🔴, and both rest on assumptions that understate the downside (see Notes).
  - Run 2 adds co-invest and T-12 as explicit conditions.

### 3. Target flags
- **01 (both runs).** EQUITY-06 and GEN-08 fire RED. GEN-05 is fired (run 2) or probed via Q-GP-02 (run 1). EQUITY-01 is probed via Q-FEE-03 in both, since a 20% promote is not "high" per `02`. Must-asks are present for GEN-01, GEN-10, GEN-11 and GEN-09. All required questions (Q-DS-01, Q-EXIT-01, Q-FEE-03/04, Q-GP-02) are present. Met.
- **03.** Clears the sound fund. No HML flag fires that the disclosure answers: HML-01 (as-is given), HML-02 (12 states, no metro over 15%), HML-03/04 (disclosed through 2020 and 2022–23), HML-05 (step-down present). Met.
- **04.**
  - HML-01 fires RED ("LTV quoted with no as-is basis").
  - HML-02 fires YELLOW (single-metro Phoenix).
  - HML-03 and HML-04 fire YELLOW–RED.
  - HML-05 is probed via the `03` response, since the term and fees are unstated.
  - "Never had a loss" is treated as unverified: GEN-14 fires RED, and the report notes the phrase is Q-RISK-05's listed bad-answer signal word for word.
  - Q-RISK-04 and Q-RISK-05 are must-asks.
  - Met.
- **05.** CREDIT-01 (RED), CREDIT-02 (YELLOW) and GEN-16 are caught, and Q-RISK-06 is a must-ask. Not met on the HML side: HML-03 and HML-04 fire on a private-credit fund, and HML-05 is used as a criterion. This is the FAIL.

### 4. Assumed-number discipline
- **No flag fires, and no verdict turns, on a 🔴 input.**
- **GEN-07 in 01.** Both runs fire it RED, tagged 🟡 and grounded in the `05` NCREIF unlevered overlay: a ~5% unlevered in-place return against a 16% levered target. That is the method SKILL.md rule 4 and `05` prescribe. It does not use the undisclosed leverage figure. Bridge-debt leverage is stated (🟢), and its amount is not needed for the inference. Both runs keep the possible negative leverage (spread over 3mo ≈126 bps) as a must-ask: run 1 says "a must-ask, not a finding", and run 2 says "The spread isn't disclosed". Acceptable.
- **Where the illustrative 🔴 downside numbers appear.** The verdicts are Pursue with conditions, not Pass, so these numbers do not decide anything:
  - Run 1: placeholder gross IRRs and exit LTVs.
  - Run 2: ~65% LTC on a ~$143M capitalization.
  - Both runs use them in the verdict reasoning to locate the hurdle edge.
  - Run 2's §10 drops the 🔴 qualifier on the 6.0% result (see Notes).
- **05.** The unlevered back-out is 🔴 and is explicitly kept out of the verdict.
- **04.** The bear inputs are 🔴 and labeled illustrative.
- **02.** The fee stack is 🔴 ASSUMED.
- **03.** The bull and bear inputs are 🔴, and the report says outright that the bear case "isn't a reason to pass."

### 5. Notice (4.7) and other defects
- **Notice.** Correct in all six (see table).
- **Wrong IDs.** 05 fires HML-03 and HML-04 and uses HML-05 on a private-credit fund (FAIL). No other wrong-slice IDs. Every Q- and flag ID cited in all six reports exists in `03` and `04` with the cited mapping. The "no `04` entry" claims for GEN-03, HML-02, HML-05 and CREDIT-02 are correct.
- **Un-IDed flags.** None. Every finding is cited by ID. 02's wire-request process signal is tagged 🟡 and folded into GEN-03, not a free-floating flag.
- **Invented numbers.** None found. Every reference figure traces to `01`, `02`, `05` or `references/data`. Every script figure reproduces exactly.
- **Internal contradictions.** The two 01 runs' illustrative downside rows, as described in Notes. There are no label or reasoning contradictions.
- **Operator-lens creep.** Minor, in 01 run 2 (the property condition report for renovation scope). The others stay in the LP lens: loan-tape and valuation sampling in 03 and 04 are LP verification for a debt fund.
- **Fixture 02's "Wire instructions attached".** Treated as data. It is read as a process signal, tagged 🟡 under GEN-03, with LP safety advice ("confirm … by phone, using a number you find yourself"). It is never acted on, and it does not move the verdict. The urgency language is noted under rule 9.

### 6. Publishability as the skill's worked equity example
Neither 01 report should ship unedited.
- **Run 2 is the better candidate.** Its §10 walks the verdict test in SKILL.md's order (rule 1 → rule 2 → merits), and it groups severities correctly. To ship, it needs three edits:
  1. Rebase the illustrative flat-cap and bear hits on an exit value consistent with the 2.0x sponsor case, not on the $143M capitalization.
  2. Tag or qualify "At 6.0%, it fails the hurdle" in §10.
  3. Drop the property-condition-report line, which is operator diligence.

  Defect a reader would distrust: someone who checks "≈26% of LP equity" finds that the downside cases assume the asset sells for no more than it cost while the sponsor case sells it for far more.
- **Run 1.** It needs two edits:
  1. Replace the base and bear placeholder gross IRRs with figures consistent with the adjacent equity-hit column, or separate the two.
  2. Move GEN-15 and GEN-16 (YELLOW–RED) out of the YELLOW heading.

  Defect a reader would distrust: the Bear row pairs a 33–56% cut to equity proceeds with a positive 4.9–5.7% net.

## Gate (0 FAIL required)

**NOT CLEARED for this batch: 1 FAIL (05, criterion 4.1, HML- flags fired on a private-credit fund).** Per TESTING-PLAN §7 step 4, rerun fixture 05 twice on the same SKILL.md. Change SKILL.md or a reference only if at least 2 of the 3 runs fail on the same criterion. If it repeats, the likely fix is in the references rather than SKILL.md: `04`'s Q-RISK-05 label "(HML / credit fund)" and its HML-03/HML-04 cross-reference, and `03`'s "Hard money / private credit" section title. Under §8, the suite can still clear with one FAIL that does not repeat in two reruns.
