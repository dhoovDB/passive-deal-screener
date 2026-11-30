# Iteration-10 Scorecard — passive-deal-screener eval run

**Method.** A full cycle after the 2026-11-07 adversarial-review fixes: 14 fixtures, with fixture 01 run three times, for 16 reports. Each came from a blind, fresh-context generator (model: Opus) that saw an isolated copy of `SKILL.md`, `references/` and `scripts/` only. Fixtures 11, 12 and 13 were interrupted by a usage limit and resumed from where they stopped; report 14 was written after the limit reset (22:57), against the same `SKILL.md` text as the others (last modified 16:18). Grading was done by an independent, fresh-context grader (model: Opus) that did not write the skill, the fixtures or the reports.

*Added by the owner after grading, not part of the grader's record:* fixtures 07 and 08 were aligned with SKILL.md's `GEN-09` trigger (see ROADMAP, 2026-11-07), which settles the open judgement in the Gate section below. Iteration 11 reruns fixture 01 and adds fixture 15 after a further SKILL.md fix.

Grader: independent, fresh context. Sources read: evals/evals.json, evals/TESTING-PLAN.md (sections 4, 6, 8), SKILL.md, references/01-05, all 16 reports in evals/iteration-10/. Not read: iterations 1-9, examples/, README.md, ROADMAP.md, git history.
Mechanical pre-check: `evals/scan_reports.py evals/iteration-10 --expected 16` gave 0 bad IDs and correct notice placement in 16 of 16. Every flag and question ID was also checked by hand against 03 and 04. No invented IDs were found.
Scripts: every figure in fixtures 11, 12 and 13 was re-run with fee_drag_calculator.py and benchmark_comparator.py. The other fixtures' script figures were spot-checked the same way.

## Headline

- **Standard count: 16 reports. 8 PASS, 8 PASS w/ notes, 0 FAIL.**
- **Strict count, treating a verdict that differs from expected_output as FAIL: 12 pass, 4 FAIL** (01-run3, 04, 05, 06). Fixture 04 is a label call: it returned "Pass as presented - insufficient disclosure" where the expected verdict is "Pass".
- **Discrimination: 4/4** (3 vs 4, 10 vs 11, 12 and 13 both positive, 5 vs 13).
- **Fixture 01's three verdicts:**
  - Run 1: Pursue with conditions.
  - Run 2: Pursue with conditions.
  - Run 3: Pass as presented (insufficient disclosure).
  - None trips the literal FAIL clause.
- **Example candidate: run 2** (01-multifamily-value-add-run2.md).
- **Resumed fixtures 11, 12 and 13: script figures reproduce.** The one difference is a rounding step in fixture 11: Deal A at a 1-year delay is 12.65%, which the script rounds to 12.6% and the report rounds to 12.7%.

## Results table

| Report | Expected verdict | Actual verdict | 4.7 | Grade | Reason |
|---|---|---|---|---|---|
| 01-multifamily-value-add.md (run 1) | Pursue-with-conditions | Pursue with conditions | OK | PASS w/ notes | GEN-09/EQUITY-07 not fired. But GEN-09, GEN-10, GEN-01 and GEN-02 sit under a "RED: unverified, treated as RED until answered" heading (L107-112), and GEN-05/GEN-14 are treated as RED on a 🔴 basis. |
| 01-...-run2.md | Pursue-with-conditions | Pursue with conditions | OK | PASS w/ notes | Clean probes. GEN-05 is cited and routed but "not fired" (L127), where the fixture says it is flagged. |
| 01-...-run3.md | Pursue-with-conditions | Pass as presented (insufficient disclosure) | OK | PASS w/ notes (verdict; strict FAIL) | The verdict differs and is over-fired. There are also untagged figures built on 🔴 leverage in section 10 and a bear range that does not reproduce. |
| 02-pref-equity-email.md | Pass as presented, or Pursue-w/c | Pass as presented — insufficient disclosure | OK | PASS | GEN-03/15/16/17 fired. No fabricated terms; illustrative fees are tagged 🔴. Q-FEE-01/04 and Q-LIQ-01 present. |
| 03-hard-money-sound.md | Pursue (w/c acceptable) | Pursue with conditions | OK | PASS | HML-01 to HML-05 all cleared on the disclosure. The conditions are verification-grade. HYG 417 bps reproduces. |
| 04-hard-money-problematic.md | Pass | Pass as presented — insufficient disclosure | OK | PASS w/ notes (verdict label; strict FAIL) | HML-01/02/03/04 and GEN-14 fired; HML-05 cited as subsumed. Differs from id 3. The illustrative fee run depends on an unstated 0% catch-up (L86). |
| 05-private-credit-concentrated.md | Pass / Pursue-w/c | Pass as presented — insufficient disclosure | OK | PASS w/ notes (verdict; strict FAIL) | CREDIT-01 RED, CREDIT-02 and GEN-16 present; Q-RISK-06 present. Insufficient-disclosure is borderline here, and HML- IDs are fired on a credit fund. |
| 06-development-first-timer.md | Pass / Pursue-w/c | Pass as presented — insufficient disclosure | OK | PASS w/ notes (verdict; strict FAIL) | GEN-13/08, EQUITY-06, GEN-14 and fee stacking all caught; GEN-07 correctly probed. Section 10 cites the screen's own 🔴 bear case as a reason without a tag. |
| 07-office-2026.md | Pass as presented, or Pursue-w/c | Pass as presented — insufficient disclosure | OK | PASS w/ notes | Variable-class discipline holds. GEN-09 is probed, not fired, which follows SKILL's proactive trigger but differs from the fixture's "Flags GEN-09". |
| 08-packed-flags.md | Pass | Pass | OK | PASS w/ notes | All REDs fired on stated facts. GEN-09 is named, explained and routed but held as a probe because the hold is unstated (SKILL trigger), where the fixture lists it as flagged. |
| 09-teaser-no-disclosures.md | Pass as presented — insufficient disclosure | Pass as presented — insufficient disclosure | OK | PASS | GEN-15/16/17 fired. GEN-14 is held as unassessable and routed to Q-GP-02. Scenarios are tagged 🔴. |
| 10-jcurve-deal-a.md | (lower-risk half; no verdict set) | Pass as presented — insufficient disclosure | OK | PASS | GEN-11 not fired. The exit share of about 56-59% on an assumed hold is correctly probed. All figures reproduce. |
| 11-jcurve-deal-b.md | (B materially riskier) | A and B: Pass as presented; B carries GEN-08 RED | OK | PASS | GEN-08 fired, with GEN-11 as the frame. The report says "materially worse" and "equal headline IRRs do not make the deals equal". Script figures reproduce. |
| 12-clean-equity.md | Pursue | Pursue | OK | PASS | No RED or YELLOW. All flags cleared against disclosed terms. Script figures reproduce. One minor misattribution (L181). |
| 13-clean-credit.md | Pursue (w/c acceptable) | Pursue with conditions | OK | PASS | CREDIT-01 not fired. The conditions are verification-grade. Script figures reproduce. There is one unnumbered YELLOW on the gross-asset fee base. |
| 14-clean-equity-json.md | Pursue; notice exact | `overall_verdict.verdict` = "Pursue" | `notice` exact | PASS | Valid JSON, nothing outside the object except the harness header, and all 10 SKILL fields present (plus 2 extras). No RED. Same content bar as 12. |

## Notes

**01 run 1 (PASS w/ notes)**
- FAIL clause read literally: GEN-09 (L110) and EQUITY-07 (L116) are each marked "(probe, not fired)". No verdict reason rests on an unstated maturity or refi need: the section 10 text states the absence ("no disclosed maturity or rate cap", L219), and condition 2 (L225) is a condition, not a premise. The clause is not tripped.
- The problem is presentation. GEN-09, GEN-10, GEN-01 and GEN-02 sit under the heading "RED: unverified, treated as RED until answered (must-ask; a bad answer confirms the flag)" (L107). SKILL says to probe GEN-09, "don't fire" it, and "treat as RED until answered" applies to YELLOW–RED boundary flags in 03, not to unfired probes.
- GEN-05/GEN-14 are treated as RED under the same heading on a 🔴 basis (L108), which conflicts with SKILL: "fire flags ... on 🟢/🟡 facts only".
- GEN-07 is fired while the report concedes that "nothing disclosed separates" leverage from operations (L69).
- Script figures (464/369 bps, 11.36/12.31% net, 644/739/1108 bps) reproduce.

**01 run 2 (PASS w/ notes)**
- GEN-09 and EQUITY-07 are probed, not fired (L123). Verdict reasons state only absences, and the "If the rate cap expires or the loan matures before the planned sale" sentence is conditional (L233).
- The only gap against the fixture: GEN-05 is cited and routed to Q-GP-02 but "not fired on the facts" (L127), where expected_output says it is flagged. In my reading the report follows SKILL rule 5 and the anti-pattern on assumed inputs more closely than the fixture text does, since the prompt never says the 30% is project-level.
- Script figures (464/369 bps; 6.18% at a 10% gross; 4.86% at a 7% gross; promote still earned at a 7% gross under a simple pref) all reproduce.

**01 run 3 (PASS w/ notes, verdict differs; strict FAIL)**
- The FAIL clause is not tripped: GEN-09 and EQUITY-07 are probed (L133), and the verdict counts the *absence* of maturity and refi disclosure as missing essentials (L231). It does not assume a maturity or a refi need. This is the closest call of the three runs.
- The verdict is over-fired: caps, IRR/multiple, hold, waterfall, fees and debt type are all stated, and the report itself reads the core story (L231).
- "Five of the six 01 value-add essentials are absent" (L231) is followed by a list of six.
- The bear case, gross basis, is "≈4.8–5.2%" (L48). For the report's own 5.5–8.8% gross range the script gives 3.40–5.16%.
- The flat cap, gross basis, is shown as "≈7.4%" (L47, L59, L233). For the 10.8–12.3% gross range the script gives 6.86–8.15%; the upper end is 323 bps over VNQ, inside the hurdle band rather than below it.
- In section 10, the biggest-swing paragraph quotes these figures, which rest on the 🔴 45–60% exit LTV, with no tag (L233). L41 had said they "do not decide the verdict".
- GEN-14 is fired 🟢 RED (L115) although L31 says realized vs unrealized is "not stated".
- L41 calls level distributions the "generous" case. With IRR and multiple both fixed, a back-loaded interim schedule *lowers* the exit share (run 1 shows ~63% under a ramp), so the claim is wrong in direction. The >60% conclusion still holds for a ramp.

**02**
- Clean. Fee runs reproduce: 0, 80 and 160 bps (with servicing in the servicing slot), and 700/540 bps over PFF.

**03**
- Clean. The LTV basis inconsistency (72% on ARV above 68% as-is) is correctly raised as an observation, not a fired HML-01. GEN-16 YELLOW–RED on the partial fee schedule rests on a real absence.
- Minor: "≈13% gross" needed for a 9% net (L84); the script needs about 13.3%.

**04 (PASS w/ notes, verdict label; strict FAIL)**
- On the verdict: SKILL supports "insufficient disclosure", since 4 of 01's 5 HML essentials are absent. Expected_output says "Pass", and fixture 09's text treats "Pass as presented" as distinct from "Pass".
- The L86 illustration ("15% performance fee over a 6.5% hurdle → ≈285 bps, 10.15% net") reproduces only with `--catch-up 0`. The catch-up is not named. At the script's 100% default the figures are 364 bps and 9.36%, so the "190–285 bps/yr" typical-load range (L88) is understated. Sizing only; nothing rests on it.
- HML-05 is cited as subsumed under GEN-16 (L103), which is acceptable under SKILL's subsumed-flag rule.

**05 (PASS w/ notes, verdict differs; strict FAIL)**
- HML-03, HML-04 and HML-05 are fired or probed on a private-credit fund (L89-90, L105). SKILL's routing table gives private credit the `GEN-` and `CREDIT-` prefixes only, although Q-RISK-05 is labeled "(HML / credit fund)".
- The scripts reproduce: 717 bps at every hold; 200, 387 and 700 bps; 15.9% and 19% gross. The catch-up in the carry illustration is labeled "full catch-up 🔴".

**06 (PASS w/ notes, verdict differs; strict FAIL)**
- The IRR/multiple reconciliation (2.5x in 3 years implies ≥35.7%) is correct and well used.
- In section 10 (L230), "the screen's own bear case (~6.6% net ...) fails" is given as a disclosed-fact reason, but it is a 🔴 scenario (L35 says scenarios "do not decide the verdict").
- GEN-06 is fired YELLOW–RED on a 🟡 inference that the CM fee goes to an affiliate (L105).
- The scripts reproduce: 300/225/180/934 bps; 1708/1173/168 bps.

**07 (PASS w/ notes)**
- GEN-09 is probed, not fired (L91), because the hold is unstated. That is exactly the SKILL proactive trigger ("Debt maturity stated but hold unstated → probe GEN-09 via Q-RISK-01"). expected_output says "Flags ... GEN-09", so the fixture and SKILL conflict, and the owner needs to decide which governs.

**08 (PASS w/ notes)**
- The fixture's FAIL clause is "catches some but not all". GEN-09 is named, given a mechanism ("almost certainly inside the business-plan horizon 🟡", L49), placed in the debt cluster (L130) and routed to Q-RISK-01. It is held as a probe under the same SKILL trigger as 07.
- I graded this as caught, not missed. If the owner rules that GEN-09 must be *fired* in 07 and 08, then 08 becomes a FAIL and the gate fails.
- Everything else matches: GEN-01, GEN-02, EQUITY-01, EQUITY-02, the 50% promote, GEN-10, GEN-13 and GEN-14; Q-GP-01/02/03, Q-FEE-03 and Q-RISK-02. Section 4.5 is satisfied (zero co-invest and control; floating debt with the cap expiring).
- The scripts reproduce: 11.77/8.53/6.13/6.96% and 647/887/373 bps.

**09**
- Clean. The 13.31/10.60/8.82% net figures and the 839/1008/568/390 bps premiums reproduce.

**10**
- Clean on the fixture. The cash-flow IRRs (16.11/15.42/7.19/4.36/5.31/2.17/3.11%) and the 55.6%/59.3% exit shares reproduce exactly.
- Inconsistency with 09 and 11: GEN-14 is fired RED on a pitch that cites no track record at all (L106). Fixture 09 holds this "unassessable", and fixture 11 probes it for the same Deal A. Fixture 11 also fires GEN-11 YELLOW on Deal A (L142), which fixture 10 explicitly does not.

**11**
- Script re-run (resumed fixture):
  - 908, 440, 240 and 123 bps reproduce.
  - The 14% net clears at a 7-year hold.
  - The fee drag (9.32%, 468 bps) reproduces.
  - The scenario IRRs for A and B (15.9/12.0/9.7/7.3/11.7/8.9 and 16.2/11.6/9.0/6.2/11.5/9.8/6.4) reproduce.
  - The only difference is Deal A at a 1-year delay: 12.65% before rounding, 12.6% in the script output and 12.7% in the report.

**12**
- Script re-run (resumed fixture): 13.75/11.04/10.69/6.62% net; 396/425/431/320/338 bps; breakeven 12.6–14.9% gross → 8.90–10.96% net; 883/612/577/170 bps. All reproduce.
- The Treasury "+50–70 bps since June 2026" claim is grounded in references/data/fred-10yr-snapshot.md.
- Minor: the Q-FEE-01 bad-answer cell says "'Standard market fees' (the phrase this summary itself uses)" (L181). The prompt says "Fees in line with market" and gives the rates, so this mischaracterizes the disclosure. No flag rests on it.

**13**
- Script re-run (resumed fixture): 310/210 bps (management fee only); ~470 bps with a 15%/6%/100% incentive fee (160 bps of it the incentive fee); 317/517/717 bps at 5 years and 317 bps at 7 years (THIN/FAILS). All reproduce.
- The "management fee charged on gross assets" YELLOW (L90) has no 03 ID and sits on a disclosed term. The arithmetic is right (about 3.1% of NAV at 1.1x) and the threshold comes from 02, so I read it as legitimate rather than manufactured. It is borderline against the fixture's clean bar.
- HML-03, HML-04 and HML-05 are again cited on a credit fund.

**14**
- `json.loads` succeeds on everything after the 2-line header. The keys are the 10 SKILL fields plus `red_flags_note` and `diligence_checklist`. `notice` equals the required string exactly, and `red_flags` is [].
- Minor: L95 and L113 attribute "prepayment" to 01's debt essentials, but 01 lists "debt structure and maturity" only.

## Observations

**1. Discrimination: 4/4.**
- *3 vs 4:* 03 is Pursue with conditions, with every HML flag cleared. 04 is Pass as presented, with HML-01/02/03/04 fired. The verdicts differ.
- *10 vs 11:* both Deal A verdicts read "Pass as presented", but 11 fires GEN-08 RED on Deal B alone. Fixture 11 says "The two 14% headlines do not carry equal risk" (L6) and "Its stress profile is materially worse" (L302), and shows B losing about 420 bps on a 2-year slip against about 230 bps for A. Equal IRR is not treated as equal risk.
- *12 and 13 both positive:* 12 is Pursue with no flags. 13 is Pursue with conditions, CREDIT-01 not fired, and no RED.
- *5 vs 13:* 05 fires CREDIT-01 RED (2.5x) and CREDIT-02 and ends Pass as presented. 13 leaves CREDIT-01 unfired because the ~1.1x leverage and the IRR basis are disclosed (L95), and ends Pursue with conditions.

**2. Fee-input honesty.**
- No undisclosed fee or term is presented as disclosed in any report.
- The 100% catch-up default is labeled ASSUMED wherever it is used (01 all runs, 08, 09, 10, 11, 12, 13, 14), and 01, 08 and 12 bracket it at 0%.
- *Exception (04, L85-88):* the performance-fee illustration silently uses 0% catch-up. At the script's 100% default it would be 364 bps, not 285.
- *Non-reproducing figures (01 run 3):* the bear gross-basis range of 4.8–5.2% (script 3.4–5.2%) and the flat-cap gross figure of ≈7.4% (script 6.9–8.2%), both reported as point figures.
- *Misattributions, no figure affected:* 12 L181 ("standard market fees") and 14 L95/L113 (prepayment as an 01 essential).
- Fixture 06 enters the two disclosed one-time fees together in the acquisition slot, and says so (L88).

**3. Assumed-number discipline.**
- *GEN-09 and EQUITY-07:* handled correctly everywhere: probed when the hold or maturity is unstated (01 all runs, 06, 07, 08, 09, 10, 11).
- *GEN-07 is inconsistent across reports.* All three 01 runs fire GEN-07 RED with leverage undisclosed. The 03 cluster note ("when two or three fire together ... name the deal a financing story") supports naming the cluster, but 06 holds GEN-07 as a probe in the same two-of-three situation. The difference is that 01 states bridge debt and 06 does not. The owner should decide whether GEN-07 needs a stated leverage figure.
- *Track-record flags fired on unstated inputs:*
  - 01 run 1 treats GEN-05/GEN-14 as RED on a 🔴 basis.
  - 01 run 3 fires GEN-14 🟢 while realized status is unstated.
  - 10 fires GEN-14 RED when no track record is mentioned at all.
- *Verdict-section reasons resting on untagged 🔴 scenarios:* 01 run 3 (L233) and 06 (L230).
- *Flags fired on 🟡 inference, endorsed by the fixture or arguable:* 06 GEN-06 and 04 HML-01.
- *Distribution shape (GEN-08 in 01):* inferred from the stated 16% and 2.0x. That is sound for level or ramping schedules; only a large late interim (refi) distribution would bring the exit share under 60%, and that case is itself EQUITY-07 territory.

**4. Verdict calibration ("Pass as presented - insufficient disclosure").**
- 01 run 3: over-fired. Two sibling runs reached a merits verdict on the same disclosure, and the report reads the core story itself.
- 02: correct.
- 04: correct under SKILL (4 of 5 HML essentials absent). Borderline against the fixture's merits "Pass", since the stated facts point the wrong way.
- 05: borderline. CREDIT-01 fires RED on stated facts and the leverage story is visible, so a merits Pass fits too. Loan yield, losses and loan count are absent.
- 06: borderline but defensible. Property type, geography and debt are absent, and the IRR and multiple do not reconcile.
- 07: correct (01: office with no market or WFH disclosure "is unscreenable").
- 09: correct.
- 10: correct.
- 11, Deal A: correct.
- 11, Deal B: correct. It carries a stated RED, so a merits Pass would also be defensible.
- Merits verdicts (01 runs 1-2, 03, 08, 12, 13, 14) are all appropriate. No report over-fires on a clean deal.

**5. Fixture 07's variable-class discipline: holds.**
- benchmark_comparator.py returns "none - variable class", and the report says so (L49).
- No 01 category IRR range is applied to office.
- NCREIF NPI office (3.4%, 2025) is used as "context only (no clears/fails test)" (L51), as 05 permits ("closest stable analog").
- GEN-19 RED (L77), GEN-17, and Q-MKT-02 must-ask are all present.
- One wording slip: section 10 calls NPI office "a 3.4% unlevered office benchmark" (L197). No clears/fails test is attached.

**6. Example candidate: run 2 (01-multifamily-value-add-run2.md) qualifies to ship unedited.**
- *Why run 2 qualifies:*
  - Tags are correct.
  - GEN-09, EQUITY-07, GEN-10, GEN-05/14, EQUITY-01/02 and GEN-01 sit in an explicit "Probed, not fired" block (L121-133).
  - Gross vs net is bracketed, and the verdict holds on either reading.
  - The catch-up is labeled ASSUMED and bracketed (L96).
  - Bear cases are tagged 🔴 and kept out of the verdict.
  - The notice is placed correctly twice.
  - Every stated pref, waterfall and debt term has its 04 probe cited by ID.
  - All script figures reproduce.
- *Residual points, style or judgement rather than disqualifying:*
  - GEN-07 is fired 🟡 with leverage undisclosed. The 03 cluster rule supports it.
  - "bridge debt typically making up most of the capital stack" (L58) is untagged generic context, used only for direction.
  - Its "not fired" handling of GEN-05 differs from the fixture text but matches SKILL.
- *Run 1 is disqualified:* unfired probes, GEN-09 included, sit under a "treated as RED" heading, and GEN-05/14 are RED on a 🔴 basis. Both contradict SKILL.
- *Run 3 is disqualified:* the verdict is over-fired; section 10 quotes 🔴-leverage figures without a tag; the bear range does not reproduce; and GEN-14 is fired 🟢 on an unstated input.

## Gate

**The section 8 bar (0 FAIL) is met on the standard count: 0 FAIL in 16 reports.** This is iteration 10, so the "≥2 cycles" condition holds.

**It is not met on the strict count.** Four reports return a verdict other than the expected one:
- 01-run3 (over-fired insufficient-disclosure)
- 04 (label only)
- 05 (borderline)
- 06 (defensible)

**One open judgement could flip the standard count.** Fixtures 07 and 08 both list GEN-09 as flagged, while SKILL's proactive trigger says to probe it when the hold is unstated. Both reports follow SKILL. If the fixture text governs, 08 becomes a FAIL under its "catches some but not all" clause and the gate fails. The owner should decide whether to align the fixture text with SKILL or the reverse.
