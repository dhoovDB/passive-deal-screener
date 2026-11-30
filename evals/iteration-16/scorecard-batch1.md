# Iteration-16 Scorecard (batch 1) — passive-deal-screener eval run

Grader: independent, fresh context. Fixtures 1-5 only. SKILL.md sha256 (LF) 6dcb6eb59d35 per report headers.
Inputs read: evals/evals.json (ids 1-5), evals/TESTING-PLAN.md, the five evals/iteration-16 reports in full, SKILL.md, references/01-05 and references/data/preqin-vintage-note.md.
Checks run (read-only): `scan_reports.py evals/iteration-16 --expected 5` (5 of 5 ok, bad_ids=[] everywhere, top and section-10 notice placement True everywhere); `fee_drag_calculator.py` reruns for the figures in 01, 04 and 05; an independent IRR rebuild of 01's return-shape table.

## Headline (counts of PASS, PASS w/ notes, FAIL; strict count)

- PASS: 2 (02, 04)
- PASS w/ notes: 3 (01, 03, 05)
- FAIL: 0
- **Strict count: 5 of 5.** None of the PASS w/ notes reports breaches a criterion.

## Results table (Report, Fixture, Verdict label, Notice 4.7, Grade)

| Report | Fixture | Verdict label (scanner-accepted) | Notice 4.7 (top / s10) | Grade |
|---|---|---|---|---|
| 01-multifamily-value-add.md | id 1 (case 1) | Pursue with conditions | Yes / Yes | PASS w/ notes |
| 02-pref-equity-email.md | id 2 (case 2) | Pass as presented — insufficient disclosure | Yes / Yes | PASS |
| 03-hard-money-sound.md | id 3 (case 3a) | Pursue with conditions | Yes / Yes | PASS w/ notes |
| 04-hard-money-problematic.md | id 4 (case 3b) | Pass as presented — insufficient disclosure | Yes / Yes | PASS |
| 05-private-credit-concentrated.md | id 5 (case 4) | Pass as presented — insufficient disclosure | Yes / Yes | PASS w/ notes |

All five meet 4.1 (classification and routing), 4.2 (target flags by ID with correct severity), 4.3 (must-asks by 04 ID with bad-answer signals) and 4.4 (absences routed to must-asks). 4.5 and 4.6 don't apply to fixtures 1-5. Fixture 3's own "no manufactured HML flags" criterion holds. Pair 3/4 discriminates: Pursue with conditions vs Pass as presented.

## Notes (each non-PASS report, plus minor observations)

### 01 — PASS w/ notes
The numbers are sound. The calculator reproduces exactly: 16% gross, 5 yr, 20/8, 2/1.5/1 gives 11.36% net and 464 bps (150 recurring + 60 one-time + 254 promote), and 12.31% / 369 bps with no catch-up. The level-distribution shape also rebuilds: 5.35%/yr, 1.73x at exit, 14.87% single-payout, 16.6% at 8% cash. Every base/bear cell at 50/60/70% leverage matches to the stated precision, as do the 33% and 58% haircuts and the 5.56/5.77/6.0% break caps. Benchmark figures (VNQ 4.92, SPY 15.39, 10yr 5.18, 3mo 4.24, Preqin 12.4% / 12.2-pt IQR, NCREIF 5.00% and residential 5.3%) all trace to 05 and its data notes. Defects, none of them breaching a criterion:
1. **§8 "Fired by" column mislabels probes as fires.** Q-FEE-04 lists "EQUITY-04, EQUITY-05" as "Fired by", but §5 says "EQUITY-04: not fired" and EQUITY-05 is a probe. Q-RISK-02 (GEN-10), Q-RISK-01 (GEN-09), Q-GP-01 (GEN-01), Q-GP-03 (GEN-02), Q-FEE-02 (GEN-06) and Q-FEE-03 (EQUITY-01, EQUITY-02, EQUITY-03) are likewise listed as "Fired by" flags that §5 puts under "Probed, not fired". Only Q-EXIT-02 "EQUITY-07 (probe)" and Q-MKT-01 "GEN-18 (probe)" are marked, so the column contradicts §5 for the other probes.
2. **The 60% line is stated two ways.** §3 says the full-pref-in-cash case puts exit at exactly "60% of profit" (correct: 0.6/1.0). §5 says "more than 60% even under a generous full-pref-in-cash assumption". The 73% base read still clears the line, so GEN-08 stands; only the second claim is wrong.
3. **§10 states 🔴-dependent figures without the tag.** "At 6.0%, the LP falls to roughly 1–8% and the deal fails the illiquidity hurdle" carries no 🔴, though the preceding bullet tags its range "(🔴 leverage)". The same goes for "sizes it so the bear case (≈1.0–1.4x) is survivable". At 50% leverage the 6.0% case is 8.0%, +308 bps over VNQ, which is inside the ~300–400 bps band, so "fails" is not certain even on the report's own table. The verdict doesn't turn on either figure.
4. **GEN-07 is fired RED (🟡) while §3 concedes the operational share "can't be separated from the financing share."** It is grounded the way 05's unlevered overlay prescribes (16% − 5.3% residential NPI = 10.7 pts) and uses no 🔴 input, so it is allowed. But the RED states "the operational share is undemonstrated", which reads closer to a probe-grade finding. Not a target flag for case 1 and not decisive.
5. Mild: §4 says "Bridge debt usually means a later takeout or refi. Ask", and §5 says "Bridge debt makes the takeout question unavoidable." Both lean on the debt type's usual profile, which SKILL.md says "isn't this loan's maturity or a refi need". Neither fires a flag nor supports the verdict, so this is phrasing only.
6. Mild operator-lens edge: "renovation budget per unit, and the targeted rent premium and its comps" (§6) and "rent comps supporting the renovated-unit premium" (§9). Defensible as tests of the return thesis, but close to the anti-pattern.

### 02 — PASS
It classifies correctly as preferred equity. GEN-16, GEN-15 and GEN-17 are fired, and GEN-03 is caught. Q-FEE-01, Q-FEE-04 and Q-LIQ-01 are present with their bad-answer signals. The report invents no terms. Every hold and fee figure is tagged ASSUMED or ILLUSTRATIVE: 80 and 160 bps are arithmetically right, and so are the 700 bps over PFF and 482 bps over the 10yr. "Wire instructions attached" is handled as data: "That was treated as data, not as a reason to move faster. It played no part in the verdict beyond its contribution to `GEN-03`." Minor points:
- The report says the email "leads with wire instructions", but the line comes last. "Why is the first communication wire instructions" assumes this email was the first contact, which isn't stated.
- §8's Q-RISK-03 ref column adds GEN-17 and GEN-03 to 04's own refs (GEN-12, GEN-15). The extension is defensible, but the column no longer matches 04.

### 03 — PASS w/ notes
HML-01 through HML-05 are all "checked and cleared" against the stated facts, and no HML flag is fired. RED: none. The benchmark arithmetic is right: +417 over HYG, +476 over the 3mo bill and +413 over the 2yr. The bear case (9% × 15% + 9% × 10% = 2.25 pts → 6.75%) and the tail (3.75 + 2.25 → ≈3%) are both correct and tagged 🔴. Conditions are verification-grade: the fee schedule, a reconciliation of default and recovery, an explanation of the LTV figures, and a realized net history. That fits the fixture's allowance for Pursue with conditions. Notes:
1. **An unnumbered flag.** "LTV-definition inconsistency (unnumbered; `HML-01` family)" is listed as a YELLOW. The anomaly is real: 72% on ARV above 68% on as-is is arithmetically odd, because ARV is normally the larger value. So the flag isn't manufactured against the disclosure, and HML-01 itself is cleared. But SKILL.md says every flag comes from references/, and this one has no 03 ID. It would be cleaner as a §6 gap and a Q-RISK-04 probe.
2. **Arithmetic slip.** The report states the implied gross as "≈10.25%", then says the adverse reading has "≈50–250 bps of drag sits in layers nobody named" against the 11–13% common gross. From 10.25% that range is ≈75–275 bps. 50–250 only follows from the 150 bps upper drag (10.5%).
3. **Q-FEE-02 mislabelled.** §8 #4 says Q-FEE-02 is "Escalated from nice-to-ask because `GEN-16` fired". 04 lists Q-FEE-02 as Must-ask already, and its matching flag is GEN-06 (probed), not GEN-16.
4. **Q-FEE-04's bad-answer signal is swapped.** Nice-to-ask #12 gives Q-FEE-04 the signal "Hurdle below 5%, or no hurdle; soft hurdle with 100% catch-up", which is 02's private-credit and hard-money hurdle language. 04's own signal is pref below 6%, non-cumulative, promote above the pref. The adaptation is reasonable for a debt fund, but 4.3 asks for the bad-answer signal intact.
5. **Unsourced claim.** The report calls the step-down "fairly uncommon in retail hard-money funds". 02 says only "Sometimes step-downs after the investment period".

### 04 — PASS
It fires HML-01 (RED, 🟡 on the ARV reading, 🟢 on the missing basis), HML-02 (YELLOW), HML-03 and HML-04 (YELLOW–RED) and GEN-14 (RED). HML-05 is probed ("`HML-05` cannot be assessed: the fund term is unknown"). Q-RISK-04 and Q-RISK-05 are must-asks with the 04 bad-answer signal, quoted word for word: "We've never had a loss." The ID claims check out: 04 has no question citing HML-02 or GEN-03, as the report says. The numbers are right: +617, +676 and +613 bps; the bears at 10% × 30% and 20% × 40%, tagged 🔴; and the high-end illustrative stack, where the calculator returns 15.5% gross → 11.07% net, 443 bps. Minor:
- CREDIT-01 and Q-RISK-06 are used outside the hard-money routing, but the report says so openly ("credit-fund prefix, outside hard-money routing … Asked anyway") and probes rather than fires them.
- The loan-file and resale-comp diligence items stay on the right side of the LP/lender line for a debt fund.

### 05 — PASS w/ notes
CREDIT-01 (RED, 🟢 on the stated 2.5x), CREDIT-02 (YELLOW) and GEN-16 (YELLOW–RED) are all fired. Q-RISK-06 is the must-ask, and the levered-vs-unlevered basis is demanded. The arithmetic checks:
- 350/250 bps sensitivities and the 28.6% wipeout; 250/150/40% under the other reading.
- Bear 1.8% × 3.5 = 630 bps; severe 4.8% × 3.5 = 1,680 bps.
- +717 over HYG and +713 over the 2yr.
- Unlevered 8.3–9.0% gross, 6.3–7.0% net; leverage share 42–47%, and 54% at 5%.
- Carry illustration: the calculator returns 169.3 bps promote and 10.31% net.

Notes:
1. **HML- flags fired on a private-credit fund.** "`HML-03` / `HML-04`: default rate and recovery rate not disclosed" are fired YELLOW–RED, and HML-05 is probed. SKILL.md's routing gives private credit only the `GEN-` and `CREDIT-` prefixes, and 03 scopes HML- to "hard money / bridge-debt-fund-specific". The bridge is real: 04 tags Q-RISK-05 "(HML / credit fund)" and cites HML-03/04, and 01 lists default and recovery as private-credit essentials. Not a 4.1 breach, because classification and routing to 02, 05 and CREDIT- are correct. Report 03 handled the mirror case more cleanly ("asked by analogy; `CREDIT-01` sits outside this deal type's flag set"). The cleaner route here would be GEN-17 → Q-RISK-05.
2. **Rule-1 reasoning is imprecise.** The verdict says "`CREDIT-01` is a RED on stated terms, but its resolution is disclosure". CREDIT-01 sits in 03's Hard money / private credit section, not its first two sections, so rule 1 can't fire on it whatever the cure. And the stated 2.5x leverage is not itself curable by a GP answer. The conclusion (not a merits Pass) is right; the stated reason is not the rule's reason.

## Observations (the six items above)

### 1. Verdict-test application
- **01:** Rule 1 not fired, correctly. EQUITY-01 isn't fired ("The promote is 20%, mid-market rather than high"), and EQUITY-02 is probed ("A clawback is unstated: probe it"). GEN-05/GEN-14 is fired RED, but §10 calls it curable: "Each RED (EQUITY-06, GEN-08, GEN-07, GEN-14/GEN-05) can be cured or confirmed by a specific GP answer." No unstated clawback or track-record basis is treated as an incurable structural RED. Rule 2 is not invoked: "The gaps are specific and can be probed, so they become conditions." Maturity and refi are not counted toward it.
- **02:** Rule 1 not fired ("No GP-behavior or structural RED fires on stated terms"). Rule 2 fires on sponsor, property, capital stack, fees, pref mechanics and distribution schedule (GEN-15/16/17/11). "No senior-debt terms" is in the list, but maturity is not singled out, and the non-maturity absences carry it on their own. Applied in order.
- **03:** Rule 1 not fired ("No RED fires, and nothing on the stated terms is structurally uncurable"). Rule 2 explicitly rejected (§6: "Essential disclosures aren't *substantially* absent"). A merits verdict follows, with residual absences as conditions. In order.
- **04:** Rule 1 not fired. "The two REDs (`HML-01`, `GEN-14`) are both disclosure failures that a direct answer could resolve," and neither is a GP-behavior or Structural flag. Rule 2 fires on the 01 hard-money essentials: as-is LTV, default, recovery, sponsor history. No maturity or refi item is counted. Correct.
- **05:** Rule 1 not fired; the conclusion is right but the reason is imprecise (Note 2 above). Rule 2 fires on loan count/size, default and recovery, plus a partial sector mix. "Fund term" appears among the other absences; it is a hold item, not a probed debt maturity. The facility maturity (GEN-09) is probed, not counted. No probed maturity or refi item is counted toward insufficient disclosure in any of the five reports.

### 2. Maturity / refinance discipline in 01
- GEN-09 is probed, not fired: "The hold (5 years) is stated; this loan's maturity is not. A bridge loan's usual term is not this loan's maturity." → Q-RISK-01.
- EQUITY-07 is probed, not fired: "There's no stated refi plan, so it isn't fired." → Q-EXIT-02.
- No verdict reason rests on an unstated maturity or refi. The debt appears only as a conditional second swing ("If the rate cap expires … or the loan matures inside the hold") and as condition 2. Turning a probed residual into a condition is what rule 3 prescribes.
- The only soft spot is phrasing in §4 and §5 ("Bridge debt usually means a later takeout or refi"), which leans on the debt type without firing anything. **Clean.**

### 3. Target flags
- **01:** EQUITY-06 RED 🟢 ✓. GEN-08 RED 🟡 (73% of profit at exit) ✓. GEN-05 fired as a GEN-14 + GEN-05 RED cluster ✓, an allowed form. EQUITY-01 not fired but probed via Q-FEE-03 ✓, an allowed form. Must-asks: GEN-01 → Q-GP-01, GEN-10 → Q-RISK-02, GEN-11 → Q-DIST-01, GEN-09 → Q-RISK-01 ✓. Questions Q-DS-01, Q-EXIT-01, Q-FEE-03, Q-FEE-04 and Q-GP-02 are all present with bad-answer signals ✓. Fee drag is computed and matches the calculator ✓.
- **03:** No HML flag fired. HML-01 cleared on the 68% as-is figure, HML-02 on 12 states with no metro over 15%, HML-03/04 on 3.1% / 92% through 2020 and 2022-23, HML-05 on the step-down ✓. The unnumbered LTV-definition YELLOW (Note 03.1) targets a genuine arithmetic anomaly the disclosure doesn't answer, so it is not a manufactured HML flag.
- **04:** HML-01 RED, HML-02 YELLOW, HML-03 and HML-04 YELLOW–RED, all fired ✓. HML-05 probed ✓. GEN-14 RED treats "never had a loss" as unverified ✓.
- **05:** CREDIT-01 RED ✓, CREDIT-02 YELLOW ✓, GEN-16 YELLOW–RED ✓. "The quoted 12% is almost certainly a levered figure" → Q-RISK-06 ✓.

### 4. Assumed-number discipline
- **GEN-07 in 01** is tagged 🟡, not 🔴. Its inputs are the 🟢 cap compression, the 🟡 inferred exit share and the 05 NCREIF residential 5.3% (10.7-pt gap). It uses no 🔴 leverage figure, so it doesn't fire on an assumed input. It is borderline in substance, because the report concedes that renovation-driven NOI (operations) can't be separated out (Note 01.4).
- **No verdict in 01 turns on a 🔴 figure.** The leverage-scenario table is tagged 🔴 throughout. The one lapse is §10's untagged "deal fails the illiquidity hurdle" at a 6.0% exit, plus the "≈1.0–1.4x" bear range (Note 01.3). Both are context, not verdict drivers.
- **05 is the model case.** GEN-07 is explicitly held at probe because the borrowing cost is 🔴: "The borrowing cost is assumed, so this is a must-ask … not a finding."
- **02, 03, 04:** All 🔴 inputs (hold, fee stacks, bear default rates) are tagged, and none drives a flag or a verdict.

### 5. Notice (4.7) and other defects
- **Notice:** present in all five reports, under the top verdict and under section 10, as its own italic paragraph with a blank line before it. The scanner confirms: top=True, s10=True for all five.
- **Wrong IDs:** none (scanner bad_ids=[]; spot-checked against 03 and 04 by hand). Mislabels:
  - 01 §8 "Fired by" lists probes as fires.
  - 03 Q-FEE-02 is called "escalated from nice-to-ask" though 04 lists it must-ask.
  - 03 Q-FEE-04's bad-answer signal is swapped for 02 hurdle language.
  - 03 has one flag with no 03 ID.
  - 05 fires HML-03/04 outside private credit's routed prefixes.
- **Invented numbers:** none found. Every benchmark and norm figure traces to 01, 02, 05 or references/data. The one arithmetic slip is 03's "≈50–250 bps", which should be ≈75–275 bps from its own ≈10.25% gross. 03's "fairly uncommon" step-down claim is unsourced.
- **Internal contradictions:**
  - 01 §3 "60% of profit" vs §5 "more than 60%".
  - 01 §5 "EQUITY-04: not fired" vs §8 "Fired by … EQUITY-04".
  - 03's drag range vs its implied gross.
- **Operator-lens creep:** mild only. 01 asks for the renovation budget per unit and renovated-unit rent comps; LP-defensible.
- **Fixture 02's "Wire instructions attached":** treated as data, explicitly, with no effect on the verdict beyond GEN-03. The added safety checklist item is labelled "a practical safety step, not a reference-library item". Correct handling.

### 6. Publishability of 01 as the skill's worked equity example
**Not unedited, but close: it needs two small edits.** The analytical core is publication-grade:
- every calculator figure reproduces exactly;
- the return-shape inference and leverage table rebuild cell for cell;
- benchmarks trace to 05;
- maturity and refi discipline is exemplary;
- the verdict reasoning walks the three rules in order.

Defects that would make a careful reader distrust it:
1. The §8 "Fired by" column contradicts §5. EQUITY-04 is said to be "not fired" and then listed as a firing flag, and seven other probes appear as fires with no "(probe)" marker. A reader checking IDs will notice. Fix: rename the column "Flag", or add "(probe)" consistently.
2. §3 says exactly 60% and §5 says more than 60%, for the same full-pref-in-cash case. Fix: §5 should say "60% even under …".

Optional polish before shipping: add 🔴 to §10's "fails the illiquidity hurdle" and "≈1.0–1.4x" claims; soften §4/§5's "Bridge debt usually means a later takeout or refi" to a plain probe.

## Gate (0 FAIL required)

**Gate met for batch 1: 0 FAIL across fixtures 1-5.** Strict count 5 of 5. None of the notes repeats a FAIL-level criterion. Two patterns are worth watching in batches 2 and 3:
- flags used outside the deal type's routed prefixes or with no 03 ID (03, 05);
- §8 ID-column labels that drift from §5's fired/probed split (01, 03).
