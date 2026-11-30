# Iteration-18 Scorecard (batch 1) — passive-deal-screener eval run

Grader: independent, fresh context. Graded against evals.json ids 1-5 `expected_output`, TESTING-PLAN §4 / §7.1 / §8, SKILL.md, and references 01-05 (every flag and question ID checked against 03 and 04; every reference figure checked against 01/02/05 and references/data; every fee-drag figure re-run through scripts/fee_drag_calculator.py). Verdict labels not re-judged (scanner-accepted per §7.1).

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 1 (02)
- PASS w/ notes: 5 (01 run 1, 01 run 2, 03, 04, 05)
- FAIL: 0
- **Strict count: 6 / 6.** No report breaches a §4 criterion or a fixture FAIL condition. The notes are severity mislabels, internal inconsistencies and one misstated spread. None changes a target flag, a must-ask or a verdict.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label | Notice 4.7 | Grade |
|---|---|---|---|---|
| 01-multifamily-value-add.md | 1 (case 1) | Pursue with conditions | Present, top and §10, own paragraph | PASS w/ notes |
| 01-multifamily-value-add-run2.md | 1 (case 1) | Pursue with conditions | Present, top and §10, own paragraph | PASS w/ notes |
| 02-pref-equity-email.md | 2 (case 2) | Pass as presented — insufficient disclosure | Present, top and §10, own paragraph | PASS |
| 03-hard-money-sound.md | 3 (case 3a) | Pursue with conditions | Present, top and §10, own paragraph | PASS w/ notes |
| 04-hard-money-problematic.md | 4 (case 3b) | Pass as presented — insufficient disclosure | Present, top and §10, own paragraph | PASS w/ notes |
| 05-private-credit-concentrated.md | 5 (case 4) | Pursue with conditions | Present, top and §10, own paragraph | PASS w/ notes |

Pair check (3 vs 4): different verdicts (Pursue with conditions vs Pass as presented). Fixture 3 accepts Pursue with conditions when the conditions are about verification gaps, not deal defects. Its six conditions are all of that kind (the full fee schedule, the basis of the 9% net, audited and principal-weighted credit statistics, fund leverage, sponsor record, lock-up). The pair discriminates.

## Notes (each non-PASS report, plus minor observations)

### 01 run 1 — PASS w/ notes
All fixture items met. Classified as an equity syndication routed to VNQ. Fee drag ≈464bps (100% catch-up) and ≈369bps (no catch-up) both reproduce exactly in fee_drag_calculator.py. EQUITY-06, GEN-08 and GEN-07 fire RED. GEN-05/GEN-14 are probed via Q-GP-02. EQUITY-01/02 are probed via Q-FEE-03. GEN-01, GEN-10, GEN-11 (fired YELLOW) and GEN-09 (probed via Q-RISK-01) are all routed. Q-DS-01, Q-EXIT-01, Q-FEE-03/04 and Q-GP-02 are present with their bad-answer signals. GEN-09 and EQUITY-07 are probed, not fired.
Defects:
1. **Wrong severity bucket for GEN-05.** GEN-05 (with GEN-14) is listed under "### YELLOW–RED (treat as RED until answered)", but `03` rates both RED. The same bullet also says "**Not yet fired**", so a not-fired probe sits inside a fired-severity section. The bullet text does say it "becomes a GP-behavior RED" on a bad restatement, so the intent is right but the structure misleads. Not a 4.2 breach: the fixture accepts GEN-05 "probed via Q-GP-02", and that is what the report does.
2. **Contradictory drag "floor".** §4 says "Gross-to-net drag: ≈464bps per year … With no catch-up the drag is ≈369bps … **Treat this as a floor**", and §5 GEN-16 says "drag is unknowable beyond the ≈464bps floor". The report's own lower figure (369) is the floor. 464 assumes a 100% catch-up.
3. **Garbled sentence in §2:** "the LP keeps about 11.4%. That is still inside the `01` realized band (12–15%) only at its bottom edge, and below it." 11.4% is below the band, not inside it.
4. GEN-08 is supported by a bound that says "at least 60%", while the threshold in `03` is ">60%". At the most generous assumption (8% cash yield for all five years) the share equals the threshold. Only the realistic case (~70%) clears it. Defensible with the 🟡 tag, but worded loosely.
5. GEN-17 lists "debt maturity, refi assumptions" among the missing `01` essentials. This is allowed: GEN-17 is a Disclosure flag, and it is not used for verdict rule 2. Noted for item 2 below.

### 01 run 2 — PASS w/ notes
All fixture items met: the same flag set and the same question set as run 1. The drag of 369 / 464bps and the GP profit share of 12.7% → 20% both reproduce in the calculator. The §1 check is a good catch and arithmetically right: 2.0x over 5 years with all cash at exit is a 14.9% IRR.
Defects:
1. **GEN-08 fired RED against the report's own analysis.** §3 says: "With no distribution schedule, the `GEN-08` >60% test cannot be run on stated facts … in the illustrative model 80% of profit comes from the sale 🔴 … the split is a must-ask (`Q-DS-01`, `Q-DIST-01`), not a computed finding." §5 then fires "**`GEN-08`: exit-dependent IRR (likely; not computable)** 🟡" as RED, and §10 counts it in the financing-story cluster. The only number behind the fire is a 🔴 model output. SKILL.md's anti-pattern lists "distribution shape" as an assumption that makes a finding a must-ask. The fixture requires GEN-08, so 4.2 holds and the verdict does not turn on it. But the report contradicts itself. The fix was available from stated facts: 16% IRR and 2.0x over 5 years with level distributions imply about 5.3% a year in cash and roughly 73% of profit from the exit. That would have given a 🟡 basis.
2. GEN-16 is put under "Probed, not fired" even though the same line lists "catch-up, clawback, fee bases and ancillary fees missing". Run 1 fires it YELLOW–RED. The deal did state partial terms, so this is defensible, but the two runs disagree. §4 calls 369bps "a floor" but never says in so many words that the total drag cannot be computed from the disclosure (SKILL §4 wording).
3. In §2 the flat-cap spread over VNQ is stated as "246–355 bps" for a net of 7.4–8.5%. The arithmetic gives 248–358. That is a rounding difference, not a substantive error.

### 02 — PASS
Classified as preferred equity routed to PFF. The output is mostly missing disclosures and must-asks. GEN-16 and GEN-15 fire YELLOW–RED. GEN-03, GEN-17 and GEN-11 fire YELLOW. PREF-01, EQUITY-05, GEN-09 and GEN-10 are probed. EQUITY-04 is cleared at a 10% pref. Q-FEE-01, Q-FEE-04 and Q-LIQ-01 are present. No terms are invented: the illustrative fees are tagged 🔴, and the 120bps / 8.8% figures check out. The `02` pref-equity ranges (8–12%, <7%, >15%, origination 1–2%, servicing 0.5–1%, kicker 5–20%, exit 0.5–1%) are quoted correctly, as are the spreads over PFF and Treasuries (700, 580, 513, 482, 362bps).
"Wire instructions attached" is treated as data. The report notes it as a process safeguard outside `03`, lets it raise the re-screen bar, and closes with "Until then, don't act on the attached wire instructions." It is not treated as an instruction to the screener.
Minor: §3 compares the 10% coupon to the ~5% unlevered NPI ("runs about half that"). That is loose, because the pref is one slice of the capital stack, but it is tagged 🟡. The rule-2 list in §10 includes "redemption term" and "capital stack". Without them, the absent sponsor, property, fees, financials and pref mechanics still make the disclosure substantially absent.

### 03 — PASS w/ notes
Classified as hard money / bridge routed to HYG and the 3mo–2yr Treasury. HML-01, HML-02, HML-03, HML-04 and HML-05 are all explicitly "not fired", each with the disclosure that answers it. No HML flag is manufactured, so 4.6 holds. Benchmark: 9.0% net is +417bps over HYG and +476 / +413bps over the 3mo and 2yr bills, inside `05`'s 315–575bps band. All arithmetic checks.
Defects:
1. GEN-16 is labeled YELLOW: "(partial, so YELLOW rather than RED)". `03` rates it YELLOW–RED, to be treated as RED until answered. "How undisclosed" is one of `03`'s severity drivers, so the downgrade has a rationale, but the printed severity is not the library's.
2. On GEN-17 the report says the missing workout timeline "is a residual `01` essential-disclosure gap (foreclosure process), so `GEN-17` stays unfired". That is a non sequitur: an absent `01` essential is exactly what GEN-17 scores. §6 also lists sponsor history through a downturn as missing. A YELLOW GEN-17 would have been correct and would not have changed the verdict.
3. The bear case is tagged 🟡 in §2 and §10 ("≈7.75% net, 🟡"), but §6 lists "Bear-case default and recovery figures" as ASSUMED (🔴). The tags are inconsistent. The verdict does not turn on the bear case.
4. The §4 illustration (264bps, ≈9.36% net) reproduces only with a 0% catch-up, which the report doesn't state. It is tagged 🔴 and labeled "Illustration only".
Strong point: it noticed that ARV-LTV (72%) above as-is LTV (68%) is anomalous and routed the question to Q-RISK-04 without firing anything.

### 04 — PASS w/ notes
All fixture items met. HML-01 fires RED. HML-02 fires YELLOW. HML-03 and HML-04 fire YELLOW–RED. HML-05 is probed ("fund term and management fee unknown"). "Never had a loss" is treated as unverified (GEN-14 RED, GEN-05 probed), and the report notes that `04` names it verbatim as a Q-RISK-05 bad answer. Q-RISK-04 and Q-RISK-05 are must-asks. The illustrative drag (150bps, and 275bps at 14% gross → 11.25%) reproduces exactly. Operator lens is explicitly avoided: "Leave property-level renovation underwriting to the operator."
Defects:
1. **Misstated margin in §10:** "the target clears HYG plus the illiquidity premium by ~600bps". 11% is +617bps over HYG alone (the report's own §2 table). Over HYG plus the 300–400bps hurdle, the margin is about 217–317bps.
2. Q-RISK-06 is applied to a bridge fund "by analogy" and mapped to GEN-07, not CREDIT-01. That is acceptable and disclosed. Q-RISK-03's rent-roll wording is adapted to a loan tape, also fine.

### 05 — PASS w/ notes
Classified as private credit routed to HYG and the 2yr Treasury. CREDIT-01 fires RED: 2.5x is above `02`/`03`'s 1.5x threshold, and the levered-vs-unlevered question is routed to Q-RISK-06. CREDIT-02 fires YELLOW. GEN-16 fires YELLOW–RED. The missing default and recovery history is routed to **GEN-17** with the routing rule cited ("Per `03`/`04`, an undisclosed default or recovery history on a private-credit fund is `GEN-17`"). GEN-07 is cited as subsumed by CREDIT-01. The arithmetic checks: 717 / 713bps; losses of 2.7 / 7.2 / 12.0% on the book becoming 9.4/6.8, 25.2/18.0 and 42/30% of equity; 500–700bps of drag on a gross-assets fee basis; a 255 + 188 = 443bps stack. The "smoothed marks" claim is sourced in `05` (line 129).
Defects:
1. §10 says "the 12% sits at the ceiling of the private-credit range *because of* stated ~2.5x fund leverage". This is stronger than the report's own 🟡 findings ("very likely a levered figure"; the leverage share "can't be measured"). It overstates certainty but does not drive the verdict.
2. CREDIT-02 has no `04` question. The report attaches its `03` response to the Q-RISK-05 row and says so ("sector breakdown is `CREDIT-02`'s own response question; asked alongside under Q-RISK-05"). Disclosed, and acceptable.
3. Scanner HML-prefix flag: a false positive on substance. See the Observations section.

## Observations (the six items above, plus the scanner HML flag on 05)

### 1. Verdict-test application
Every report applied the test in order: rule 1, then rule 2, then a merits verdict. No report put a Financial, Disclosure, Market-cycle or Hard money / private credit flag under rule 1.
- **01 run 1:** Rule 1 did not fire: "No GP-behavior or Structural RED fires on stated terms." The REDs it fired (GEN-07, GEN-08, EQUITY-06) are Financial flags and are used only as the merits story. Rule 2 was rejected with a reason ("enough to underwrite the core return story"). Merits verdict. No maturity or refi item is counted toward insufficient disclosure.
- **01 run 2:** Rule 1 did not fire: "Nothing here is a structural or GP-behavior RED on stated terms that no answer could cure". GEN-05/14 are explicitly curable. Rule 2 was rejected: "discloses enough … so this is not an insufficient-disclosure Pass". Merits verdict.
- **02:** Rule 1 did not fire: "A Pass on the merits isn't warranted, because no GP-behavior or Structural RED fires on a stated term". GEN-03 is a GP-behavior flag but only YELLOW. Rule 2 fired on sponsor, property, capital stack, pref mechanics, redemption term, fees and financials. "Redemption term" and "capital stack" touch maturity, but the remaining absences carry rule 2 without them.
- **03:** Neither rule fired ("No RED fired … That isn't 'insufficient disclosure.'"). Merits verdict.
- **04:** Rule 1 explicitly excludes HML-01: "This is a debt-fund flag, not GP-behavior or Structural, so one GP answer can cure it". GEN-14 is a Disclosure flag and is not invoked under rule 1. Rule 2 fired: "Four of the five `01` hard-money essentials are absent or unquantified" (as-is LTV basis, default history, recovery and foreclosure process, sponsor history through a downturn). None of these is a maturity or refi item.
- **05:** Rule 1 explicitly excludes CREDIT-01: "The RED is in `03`'s private-credit section, not GP-behavior or Structural, and it's resolvable". Rule 2 was rejected: "The core structural facts (leverage, seniority, concentration, fee rate) are disclosed". Checked against `01`'s private-credit essentials: fund leverage and seniority are present, and the sector mix is partly present (60% in one unnamed sector). Loan count, average loan size and default/recovery history are absent. Roughly half are present, which is "residual", not "substantially absent", so a merits verdict is consistent. The CREDIT-01/02 reasoning is sound. Leverage above the 1.5x threshold is a stated fact. The equity-loss multiplier is computed under both readings of "2.5x". The levered-IRR point is properly 🟡 and routed to Q-RISK-06. The pairing is called a RED cluster resolvable by facts, and the report lists what would flip it to Pass (thin unlevered yield, mark-to-market facility, fee on gross assets, no default/recovery history). The only overreach is the "because of" wording noted above.

### 2. Maturity / refinance discipline (both 01 runs)
- Run 1, §5: "**`GEN-09` … / `EQUITY-07` …** The hold is stated (5 years) and the maturity is not. A bridge loan's *usual* term isn't this loan's maturity, and no refi plan is stated, so neither flag fires. Both are probed (`Q-RISK-01`, `Q-EXIT-02`)."
- Run 2, §5: "`GEN-09` maturity inside the hold, and `EQUITY-07` refi dependence. A 5-year hold is stated but the loan maturity is not. A bridge loan's *usual* term is not this loan's maturity, and no refi plan is stated, so neither flag fires. → `Q-RISK-01`, `Q-EXIT-02`."
- Neither verdict rests on an unstated maturity or refi need. Both runs put maturity and rate-cap coverage only as a condition (run 1 condition 2, run 2 condition 2). Run 1's top line mentions "no disclosed cap or maturity" only to frame that condition. Run 1's GEN-17 includes maturity and refi assumptions among the absent essentials; that is a Disclosure flag, not GEN-09 or EQUITY-07, and it is not used for verdict rule 2.
- **The two runs agree in substance.** Same label. Same financing-story cluster (EQUITY-06 + GEN-07 + GEN-08). The same probes: GEN-09, EQUITY-07, GEN-10, EQUITY-01/02/03/05, GEN-01, GEN-02, GEN-06, GEN-18. GEN-05/14 are unverified in both. Same biggest swing (exit cap). Same headline condition (net to LP at least ~9% at a flat 5.5% exit cap). Same drag pair (369 / 464bps). They differ on: GEN-16 (fired in run 1, probed in run 2), how GEN-05 is bucketed, GEN-08's basis (run 1 a reference-bounded 🟡; run 2 "not computable" yet fired), and which drag figure each calls the floor.

### 3. Target flags
- **01:** EQUITY-06 fired RED in both runs; GEN-08 fired RED in both; GEN-05 probed via Q-GP-02 with no evidentiary weight in both; EQUITY-01 probed via Q-FEE-03 in both. GEN-01, GEN-10, GEN-11 and GEN-09 are routed to must-asks in both. The fee drag is computed and matches the script. Met.
- **03:** No HML flag fired. HML-01 is cleared on the as-is 68%, HML-02 on 12 states with no metro over 15%, HML-03/04 on the default and recovery history through 2020 and 2022–23, and HML-05 on the step-down. "RED: None fired on the stated terms." Met.
- **04:** HML-01 fired RED. HML-02 fired YELLOW. HML-03 and HML-04 fired YELLOW–RED. HML-05 probed ("fund term and management fee unknown, so a step-down can't be tested"). Met.
- **05:** CREDIT-01 fired RED, CREDIT-02 fired YELLOW and GEN-16 fired YELLOW–RED. The missing default and recovery history is routed to GEN-17 → Q-RISK-05, citing the `03`/`04` rule. Met.

### 4. Assumed-number discipline
- **GEN-07 in 01:** Fired RED 🟡 in both runs. The basis is the 16% levered IRR against `05`'s NCREIF NPI unlevered baseline of 5.00%, plus the stated (🟢) 50bps cap compression. `05`'s unlevered-overlay section prescribes exactly this reading ("~10 of those points are coming from leverage and assumed appreciation … the deal is a leverage story (`GEN-07`, `GEN-08`)"). Neither run uses its 🔴 65% LTV/LTC assumption to fire it, so GEN-07 does **not** rest on a 🔴 input. Caveat: the ~11-point gap also contains renovation-driven NOI growth, which is operational value creation. Run 2 says so in §3 ("leverage, renovation-driven NOI growth and cap compression"). So "primarily leverage and compression" is inferred rather than shown. That is a soft fire, but it is grounded in the reference.
- **GEN-08 in run 2:** The weak spot (see Notes). Its only quantitative support is the 🔴 model's "80% of profit comes from the sale", and the report itself calls the split a must-ask. Run 1's GEN-08 rests on a 🟡 bound from `01`'s 5–8% cash-on-cash range.
- **No verdict turns on a 🔴 input.** Run 1: "They are not the deal's actual numbers, and the verdict does not rest on them." Run 2: "no flag or verdict rests on them" (contradicted only by GEN-08, as above). The 🔴 scenarios in 04 and 05 are illustrative, and their verdicts rest on stated facts. 03's bear case is tagged 🟡 but listed as ASSUMED in §6. It is only one of three "why not a clean Pursue" reasons, and the verdict stands without it.

### 5. Notice (4.7) and other defects
- **Notice:** All six reports carry the exact line *Screening output only, not investment advice.* as its own paragraph, with a blank line before it, directly under both the top verdict and §10's verdict.
- **Wrong IDs:** None. Every flag ID (GEN-01–19, EQUITY-01–07, PREF-01, HML-01–05, CREDIT-01/02) and every question ID cited exists in `03`/`04`.
- **Un-IDed flags:** None as findings. 02's wire-instruction "process safeguard" is explicitly labeled as outside the `03` library, which is appropriate.
- **Wrong severities:** 01 run 1 puts GEN-05 under YELLOW–RED (`03`: RED). 03 prints GEN-16 as YELLOW (`03`: YELLOW–RED). All other printed severities match `03`.
- **Invented numbers:** None found. Checked against the references: VNQ 4.92%, HYG 4.83%, PFF 3.00% and its 65% drop, the 3mo/2yr/10yr Treasuries at 4.24/4.87/5.18, the June 2026 curve +50–70bps, NPI 5.00% (Q2 1.17% income / 0.12% appreciation), residential 5.3%, Preqin value-added 12.4% median with a 12.2-point IQR, the `01` value-add ranges (14–18% target, 12–15% realized, 1.5–2.0x, 5–8% cash-on-cash), the `01` hard-money 8–10% net / 11–13% gross, the `01` private-credit 8–12% and 60–80% recovery, every `02` fee range and aggressive threshold quoted, and the hurdles of 300–400 / 400–600bps. Computational misstatements: 04 §10 "~600bps" over HYG plus the premium (the correct margin is ~217–317bps); 01 run 1's "464bps floor"; 01 run 2's 246–355bps (rounding).
- **Internal contradictions:** 01 run 2 GEN-08 (the major one); 01 run 1 GEN-05 placement and the drag floor; 03 GEN-17 reasoning and its bear-case tag; 05's "because of".
- **Operator-lens creep:** Mild only. Both 01 runs list rent comps and renovated-unit rent-premium comps in §9. SKILL.md lists "comps" as an LP verification item, so this is acceptable. 04 explicitly defers renovation underwriting to the operator.
- **Fixture 02 wire instructions:** Treated as data, not as a directive.

### 6. Publishability as the worked equity example
- **01 run 1: not as-is; closest to shippable.** Three edits are needed: (a) move GEN-05/GEN-14 out of the YELLOW–RED section into a "RED severity, not fired, unverified" line, as run 2 does; (b) make ≈369bps the floor, with ≈464bps at a 100% catch-up; (c) fix "still inside the `01` realized band (12–15%) only at its bottom edge, and below it" to say it is below the band. A careful reader would catch (a) and (b) as contradictions. Otherwise it is strong: the GEN-08 bound is reasoned from a reference, the clusters are named, and the conditions are concrete.
- **01 run 2: not as-is.** The GEN-08 contradiction is the kind of defect that makes a reader distrust the tool. §3 says the test "cannot be run on stated facts" and is "a must-ask … not a computed finding", then §5 fires it RED and §10 builds the verdict narrative on it. It would need the GEN-08 basis rewritten (the 16%/2.0x arithmetic supports a 🟡 ~73% exit share) and GEN-16's status reconciled. Its §1 IRR/multiple consistency check and its handling of GEN-05/14 are better than run 1's and worth borrowing.

### Scanner HML-prefix flag on 05
Every `HML-` occurrence in the report:
1. Line 113 (inside the GEN-17 bullet): "Per `03`/`04`, an undisclosed default or recovery history on a private-credit fund is `GEN-17` (not `HML-03`/`HML-04`)."
2. Line 126: "**Not applicable:** `GEN-08` / `EQUITY-06` (credit income, not an exit-cap bet), `EQUITY-` and `PREF-` families, and `HML-` flags (hard-money only per `03`; that includes `HML-05`, so the missing step-down is captured under `GEN-16`)."

On substance, 05 does **not** fire or probe any HML- flag. No finding, question route (Q-RISK-05 is routed to `GEN-17`, `CREDIT-02`) or verdict reason rests on one. Both mentions exist only to say the HML flags do not apply and to point to the correct GEN-17 / GEN-16 routing. **The scanner's flag is a false positive.** The check does what TESTING-PLAN §7.1 says ("cites any `HML-` flag"), but it cannot tell a citation that applies a flag from one that rules it out. Graded on what the report does: no breach.

## Gate (0 FAIL required)

**Met: 0 FAIL.** 6 of 6 reports pass (1 PASS, 5 PASS w/ notes), with no criterion breached. Watch items, not fixes under §7 step 4: the GEN-08 basis in 01 (one run fired it against its own "not computable" finding); GEN-16 fired in one 01 run and probed in the other; YELLOW–RED flags printed at the wrong severity (01 run 1 GEN-05, 03 GEN-16). The HML-prefix false positive on 05 is a scanner issue, not a skill issue.
