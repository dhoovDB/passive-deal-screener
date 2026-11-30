# Eval fixture 12
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal Screen: Multifamily Value-Add Syndication

**Verdict: Pursue.** On structure and alignment this is unusually clean. No RED flag fires and none was close. The open items are about economics the summary doesn't give: the return target, the hold period and the leverage. They are document requests for the next round of diligence, not reasons to walk away.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated in the deal or taken from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | Not stated |
| Geography / submarket | Not stated |
| Minimum investment | Not stated |
| Hold period | Not stated. There is a "planned exit," but no year is given. The category norm is 5–7 years (`01`). |
| Raise / equity size | Not stated |
| Claimed return | Not stated. No target IRR, equity multiple or cash-on-cash figure is given. |
| GP co-invest | 10% of equity, in cash, pari-passu with LPs 🟢 |
| Waterfall | Whole-of-fund with a secured clawback; 8% cumulative, compounding pref; 20% promote 🟢. The catch-up is not stated. |
| Fees | 1% acquisition, 1.5% asset management, 1% disposition 🟢. The basis for each fee is not stated. |
| Debt | Fixed rate, maturing two years after the planned exit 🟢. LTV, rate, amortization and prepayment terms are not stated. |
| Exit cap | Equal to the going-in cap 🟢 |
| Financials | Full T-12, rent roll and a downside sensitivity, all provided 🟢 |
| Track record | Five fully exited deals, each with a disclosed net-to-LP IRR 🟢. The asset class of those deals is not stated. |

---

## 2. Return Stress-Test

The deal states no return, so every IRR below rests on an **assumed** gross IRR and hold (🔴). The scenarios show how the disclosed fee and waterfall terms convert a gross outcome into LP net. They are not the deal's own projections. Inputs: the stated fees (1% / 1.5% / 1% treated as % of equity), 8% pref, 20% promote, 0% admin (not disclosed) and a 7-year hold (🔴, mid-point of the `01` 5–7 yr norm). The catch-up is not disclosed, so 100% is shown as the conservative case.

| Case | Assumed gross IRR 🔴 | Est. net LP IRR (`fee_drag_calculator.py`) | vs VNQ 4.92% (`benchmark_comparator.py`, 7-yr hurdle ~400–600 bps) | vs 10yr Treasury 5.18% |
|---|---|---|---|---|
| Bull | 18% | 13.75% | +883 bps, **clears comfortably** | +857 bps |
| Base | 15% | 11.04% (11.80% with no catch-up) | +612 bps, **clears comfortably** | +586 bps |
| Bear | 10% | 6.62% | +170 bps, **thin / fails** the hurdle | +144 bps |
| Base, 5-yr hold | 15% | 10.69% | +577 bps vs a ~300–400 bps hurdle, **clears comfortably** | +551 bps |

**What drives the swing:**

1. **Exit cap.** The pro forma holds the exit cap flat to going-in (🟢), which is the honest baseline. The remaining exit-cap risk sits on the *upside* of that number. Cap rates expanding past going-in between now and the exit would cut the terminal value. The downside sensitivity they provided should show IRR at an exit cap above going-in. If it doesn't, that is the first follow-up (Q-EXIT-01, Q-DS-03).
2. **Rent growth and value-add execution.** With a flat exit cap, any terminal-value gain has to come from NOI growth: renovation premiums and operations. That makes this an execution bet, which is the right kind of bet for value-add. Submarket supply is the external threat (GEN-18 territory; no rent-growth figure was given to test, so it doesn't fire).
3. **Prepayment cost and maturity buffer, not refinancing.** Debt maturing after the planned exit means the plan doesn't need a refinance (GEN-09 and EQUITY-07 clear 🟢). The specific failure mode moves to the sale: fixed-rate debt sold two years before maturity usually carries a prepayment cost (yield maintenance, defeasance or a step-down), and that cost grows if rates fall before the exit. Assumption by a buyer is the alternative. The prepayment terms aren't disclosed, so their cost to LPs at exit can't be sized. The buffer also has a limit. If the exit slips more than two years, which many 2022–24 deals did, the maturity falls inside the business plan and GEN-09 becomes live. Routes to Q-RISK-01 and Q-RISK-03.

**Bear-case read.** At an assumed 10% gross the estimated net (6.62%) does not pay for a 7-year lock-up. It clears VNQ by only 170 bps and the Treasury by 144 bps. Two caveats (🟡):

- The calculator models promote additively. Under this deal's whole-of-fund waterfall with a compounding 8% pref, an LP net below 8% means no promote would be earned. The bear-case net is therefore somewhat understated.
- LP capital survives the bear case. The return falls short of the illiquidity premium but stays positive.

**Dispersion caveat.** Clearing the spread is necessary, not sufficient (`05`). The *median* fund of a type earns well below the marketed figure. The realized multifamily value-add band of 12–15% net (`01`) is the right yardstick for whatever target the GP quotes.

---

## 3. Where LP Returns Come From

Exact split: **can't tell from this.** There is no cash-flow schedule and no stated leverage, so the share of return from in-place cash flow vs exit vs leverage can't be computed. What the stated terms do establish:

- **Exit / cap compression: structurally neutralized 🟢.** The exit cap equals going-in, so the projection contains no baked-in cap compression. EQUITY-06 does not fire. The cap-compression leg of the financing story (GEN-07) is absent.
- **Exit dependence (GEN-08): not determinable, likely below the flag 🟡.** Value-add returns lean on the sale, because the business plan's NOI lift is realized through the sale price. A flat exit cap means that terminal value reflects operational NOI growth, not a multiple bet. Whether more than 60% of the IRR comes at exit depends on the distribution schedule (not given). Q-DS-01 asks for the split.
- **Leverage: unknown 🔴.** The unlevered institutional baseline (NCREIF NPI) is ~5.0% trailing, almost all income; residential returned 5.3% in 2025 (`05`). An ~11% levered net would mean roughly 6 points come from leverage plus value-add NOI growth. Leverage on fixed-rate debt that doesn't need refinancing is a much smaller financing risk than floating-rate or refi-dependent leverage. LTV is still needed to size it (Q-DS-02, Q-RISK-03).

**Read:** on stated terms this is an asset/execution story, not a financing story. The GEN-07 / GEN-08 / EQUITY-06 cluster does not fire.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` market range | Read |
|---|---|---|---|
| Acquisition | 1% 🟢 | 1–2% of equity, or 0.5–1.5% of purchase price | In range. **Basis not stated.** |
| Asset management | 1.5% annual 🟢 | 1–2% of equity raised, annual | In range. Equity raised or invested capital? |
| Disposition | 1% 🟢 | 0.5–1% of sale price | In range (top of band if on sale price) |
| Promote | 20% over 8% cumulative compounding pref 🟢 | 15–30% over 6–10% pref | In range. Compounding pref is LP-favorable (most deals use simple). |
| Catch-up | Not stated | 50/80/100% common | Unknown. 100% would be EQUITY-03 territory. |
| Loan placement / refinance | Not stated | 0.5–1.5% of loan | Unknown |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity or $1–3k/LP | Unknown |
| Property management / construction management (affiliates?) | Not stated | 3–5% of hard costs for CM | Unknown (GEN-06 check) |

**Gross-to-net drag: ~396 bps/yr** (base case: assumed 15% gross, 7-yr hold, 100% catch-up). Components: 150 bps recurring, 29 bps one-time fees, 217 bps promote. With no catch-up it falls to ~320 bps (promote 141 bps). The **disclosed fees alone** (excluding promote) come to ~179 bps/yr. That figure depends only on the assumed hold, so it is the most reliable number here.

**Fee basis.** If the 1% acquisition and 1% disposition fees are charged on purchase and sale *price* rather than equity, their equity-equivalent cost scales by roughly 1 / (1 − LTV). At an illustrative 65% LTV (🔴), that is ~2.9% each, and total drag rises to ~450 bps/yr: one-time fees 83 bps, net LP ~10.50%. "Fees in line with market" is only verifiable once each fee's basis is written down.

**Inputs passed as 0, because they were not disclosed:** admin fee, loan placement fee, refinance fee. These are §6 gaps. Each one, if it exists, adds to the drag figures above.

**Compounding pref.** The calculator does not model a compounding pref. Compounding favors LPs, so promote drag is if anything slightly overstated 🟡.

---

## 5. Red Flags

**RED:** none.

**YELLOW**

- **GEN-17: essential disclosure absent (hold, return target, leverage) 🟢.** `01` treats an omitted hold period or return expectation as a flag, not a neutral silence. Debt structure is a multifamily value-add essential, and this summary gives the debt type and maturity but not LTV. LP exposure: the deal can't be benchmarked on its own numbers, and the leverage behind the return can't be sized. This is curable with one document (the offering memo or pro forma) and doesn't touch the structure. Routes to Q-DS-01, Q-DS-02, Q-RISK-03 and Q-DIST-01.

**Checked and cleared on stated terms** (cited so the clean result is traceable):

- **GP behavior**
  - GEN-01 (co-invest): 10% cash, pari-passu.
  - GEN-05 and GEN-14 (track record): net-to-LP figures on realized exits.
  - GEN-02 (regulatory history): unknown, not fired. Q-GP-03 is asked regardless.
  - GEN-03 and GEN-04: no evidence.
- **Structural**
  - EQUITY-01 and EQUITY-02 (waterfall and clawback): whole-of-fund, with a *secured* clawback.
  - EQUITY-04 and EQUITY-05 (pref): 8%, cumulative, compounding.
  - EQUITY-03 (catch-up): not stated, so it cannot fire. Asked via Q-FEE-03.
  - GEN-06 (affiliate fees): no evidence of affiliates, but none ruled out. Asked via Q-FEE-02.
- **Financial**
  - GEN-07, GEN-08 and EQUITY-06 (financing-story cluster): exit cap = going-in. GEN-08 can't be measured precisely (§3).
  - GEN-09 (maturity vs hold): matures two years after exit.
  - EQUITY-07 (refi dependence): no refi plan stated or needed.
  - GEN-10 (rate cap expiry): not applicable, because the debt is fixed-rate.
  - GEN-11 (J-curve): no IRR was quoted, so there is nothing to time, and it doesn't fire. The distribution schedule is still a §6 gap.
  - GEN-12 and GEN-15 (financials): full T-12 and rent roll provided.
  - GEN-13 (no downside case): downside sensitivity provided.
- **Disclosure**
  - GEN-16 (fee and waterfall disclosure): fees and waterfall disclosed. The partial items (catch-up, admin, placement, fee basis) are §6 gaps, not a GEN-16 fire.
- **Market-cycle**
  - GEN-18 (rent growth vs supply): submarket and rent-growth assumption not stated, so nothing to test. Asked via Q-MKT-01.

No embedded directives were found in the deal text.

---

## 6. Missing Disclosures

Against the `01` multifamily value-add essentials and the `02` equity fee inventory:

1. **Return target:** target net IRR, equity multiple, cash-on-cash. This is the GEN-17 trigger.
2. **Hold period:** the planned exit year. Without it, the two-year maturity buffer has no anchor.
3. **Leverage and complete debt terms:** LTV/LTC, rate, amortization or interest-only period, prepayment structure (yield maintenance / defeasance / step-down), assumability. Prepayment cost at a sale two years before maturity is the live debt question.
4. **Distribution schedule:** when distributions start and what gates them (Q-DIST-01).
5. **Fee basis:** whether acquisition is on equity or purchase price, disposition on sale price, and asset management on raised or invested capital.
6. **Undisclosed fee lines:** catch-up rate, loan placement / refinance fee, admin / IR / K-1 fee, construction management fee on the renovation budget.
7. **Affiliate relationships:** whether property management or construction management is GP-affiliated, and at what rates.
8. **Track-record composition:** whether the five exits are multifamily (the `01` essential is "prior *multifamily* exits"), and whether they are *all* the GP's exits or a selection.
9. **Vehicle scope:** "whole-of-fund" on a single-asset syndication. If the vehicle holds one property, whole-of-fund and deal-by-deal are economically the same for this deal, and the clawback only matters if promote is paid on interim events such as a supplemental loan or partial sale. If it is a multi-asset program, which assets are in it?
10. **Sponsor identity, geography/submarket, minimum and raise size.** None are given, and sponsor identity is needed to run the background check in §9.
11. **Downside sensitivity contents:** which variables it stresses (exit cap above going-in, flat rents, slower lease-up) and what LP IRR / equity multiple it shows.

---

## 7. GP Alignment

- **Co-invest: strong 🟢.** 10% of equity, in cash, pari-passu. This matches the Q-GP-01 good-answer signal exactly: meaningful dollars on LP terms, not a fee waiver or sweat equity. Confirm the 10% is funded at close and not financed by fees taken at acquisition.
- **Track record: realized and net-to-LP 🟢, but small and unverified 🔴.** Five fully exited deals with net-to-LP IRRs is the format Q-GP-02 asks for, and it clears GEN-05 and GEN-14 on its face. Three open points:
  - The figures are self-reported until checked against LP distribution statements or K-1s.
  - Five exits is a short record. Ask whether any exited deal lost money and whether any deals remain unexited.
  - The asset class of the exits is not stated.
- **Waterfall alignment: LP-favorable 🟢.**
  - Whole-of-fund with a secured clawback is the institutional standard, and less common in retail real estate (`02`).
  - A cumulative, *compounding* pref is better than the typical simple pref.
  - The one unknown is the catch-up. A 100% catch-up would move the final split to 80/20 of total profit. A lower or no catch-up leaves the LP a larger share: 86.8% at 15% gross in the calculator.
- **Affiliate fees: unknown.** Not disclosed either way (GEN-06 check, Q-FEE-02).

On stated terms the GP is paid mostly when LPs are paid, and it has 10% of its own cash at risk alongside them.

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 1 | Q-DS-01: "What share of projected LP IRR comes from in-place cash flow versus the exit?" Also ask for the target net IRR, equity multiple and hold period, since none is stated. | Can't or won't break down the IRR; no target is offered until after commitment; "real estate always appreciates." | GEN-08, GEN-17 |
| 2 | Q-DS-02: "Strip out leverage — what is the unlevered, in-place return?" Also ask for the LTV. | The levered IRR is treated as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." | GEN-07, GEN-17 |
| 3 | Q-DS-03: "Walk me through the downside sensitivity: does it stress flat rents and an exit cap *above* going-in, and what is LP IRR there?" | The "downside" is still a gain; it only flexes one variable; "we underwrite conservatively" with nothing behind it. | GEN-13 |
| 4 | Q-EXIT-01: "Your exit cap equals going-in. What's the IRR at going-in +50 / +100 bps?" | No sensitivity above going-in; the IRR breaks below the pref at a modest expansion. | EQUITY-06 |
| 5 | Q-RISK-01: "Debt matures two years after the planned exit. What extension options exist if the sale slips past that?" | No extension options; "we'll refinance" with no terms; no plan if the sale and refi markets are both shut. | GEN-09 |
| 6 | Q-RISK-03: "Provide the complete debt terms: LTV, rate, amortization / IO, and prepayment structure. What does prepaying cost at the planned exit, and is the loan assumable?" | Prepayment cost not modeled in the exit proceeds; debt terms "summarized" but not produced. | GEN-15, GEN-17 |
| 7 | Q-EXIT-02: "Confirm the plan does not rely on a refinance or supplemental loan to return capital." | A supplemental or cash-out refi appears in the model after all; capital return hinges on it. | EQUITY-07 |
| 8 | Q-GP-02: "Restate the five exits as net-to-LP IRR and equity multiple, by asset class. Are these all of your exits, and are any deals unexited or underwater?" | Only project-level IRR in the backup; "these are our representative deals"; can't say whether others exist. | GEN-05, GEN-14 |
| 9 | Q-GP-03: "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a background search turns up something undisclosed. | GEN-02 |
| 10 | Q-GP-01: "Confirm the 10% co-invest is cash funded at close, on identical terms, and not sourced from the acquisition fee." | The co-invest is netted against fees, or carries better terms than LP units. | GEN-01 |
| 11 | Q-FEE-01: "Provide the complete fee schedule, with the basis for each fee, plus admin, loan placement, and any construction management fee." | "Standard market fees" as the whole answer; "the PPM has it" without producing it; fees surface only after commitment. | GEN-16 |
| 12 | Q-FEE-02: "Which service providers are GP-affiliated (property management, construction), what do they charge, and are those rates benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed. | GEN-06 |
| 13 | Q-FEE-03: "What is the catch-up rate? Is this vehicle one asset or several, given the whole-of-fund label? How is the clawback secured: escrow, holdback, or guarantee, and by whom?" | Can't explain the catch-up; the clawback is "secured" by an unfunded personal guarantee from a thinly capitalized entity. | EQUITY-01, EQUITY-02, EQUITY-03 |
| 14 | Q-FEE-04: "Confirm the 8% pref is cumulative and compounds annually on unpaid balances, from the date capital is contributed." | Compounding turns out to apply only after a start date or only to part of the balance; "simple in practice." | EQUITY-04, EQUITY-05 |
| 15 | Q-MKT-01: "What submarket supply pipeline and absorption data support the renovation rent premiums?" | Metro-level optimism instead of submarket data; supply pipeline not acknowledged. | GEN-18 |
| 16 | Q-DIST-01: "What is the projected distribution schedule, and when does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones. | GEN-11, GEN-17 |
| 17 | Q-LIQ-01: "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; the lock-up is never stated plainly. | — |

**Nice-to-ask**

- **Q-GP-04:** "How has headcount grown alongside AUM?" Bad answer: AUM multiplied while the team stayed flat. (GEN-04)
- **Q-DIST-02:** "Are capital calls possible, and what is the penalty for a missed call?" Bad answer: "calls as needed," with punitive dilution in the docs. (—)
- **Q-LIQ-02:** "When are K-1s delivered, and have they historically arrived before the filing deadline?" Bad answer: a history of extensions. (—)

---

## 9. Diligence Checklist

- **PPM / operating agreement:** confirm the waterfall exactly as summarized (whole-of-fund, catch-up, compounding pref mechanics) and the clawback security (escrow amount, guarantor, survival period). Confirm the full fee schedule and the basis for each fee.
- **Loan documents / term sheet:** LTV, rate, amortization, prepayment formula, assumability, extension options, any recourse carve-outs. Model the prepayment cost at the planned exit.
- **Track-record verification:** for the five exits, get LP distribution statements or K-1s, or a reference from an LP in those deals. Confirm asset class and whether the list is complete.
- **Background / regulatory:** SEC, FINRA BrokerCheck and state securities regulator searches on the sponsor and principals; litigation search.
- **Third-party property checks:** appraisal or broker opinion of value; rent comps for the post-renovation rents; submarket supply pipeline; property condition report against the renovation budget.
- **T-12 and rent roll tie-out:** check that rent roll totals reconcile to T-12 revenue, and that concessions and delinquency are visible.
- **Downside sensitivity:** confirm it stresses an exit cap above going-in, flat rents and slower lease-up together, not one at a time.
- **Insurance and tax:** property tax reassessment on sale is reflected in the pro forma NOI; insurance quotes are current.

---

## 10. Verdict

**Pursue.**

*Screening output only, not investment advice.*

**Reasoning.** This deal scores well on every structural test the screen applies:
- The GP has 10% of its own cash in the deal on LP terms.
- The waterfall is LP-favorable: whole-of-fund, a secured clawback, and a cumulative, compounding 8% pref.
- Fees sit inside market ranges.
- The track record is realized and net-to-LP.
- The pro forma assumes no cap compression.
- The debt is fixed-rate and outlasts the business plan.
- T-12, rent roll and downside sensitivity are all on the table.

The two failure modes behind most 2022–24 multifamily syndication losses don't apply on stated terms: floating debt whose rate cap expired, and a business plan that needed a refi. No RED fires. The single YELLOW (GEN-17) is a missing return target, hold period and leverage, which one document can fix.

**Biggest swing factor.** Execution of the value-add NOI lift, measured against an exit cap that might move *above* going-in. The deal assumes no help from cap compression, so the return depends on renovation premiums and operations. The second swing factor is the debt terms the summary leaves out: leverage, and the prepayment cost of selling two years before maturity.

**Who it suits.** An LP who can lock capital up for the hold (likely 5–7 years, per `01`) with no reliable early exit, and who wants operator-driven multifamily returns with institutional-grade structural protections rather than a leverage-and-cap-compression bet.

**What would have to be true to commit:**
- The stated target net IRR sits within or near the realized 12–15% band for the category (`01`), not just the 14–18% marketing band.
- At that target the deal clears VNQ plus the ~400–600 bps 7-year illiquidity hurdle (the assumed base case does, at ~612 bps).
- LTV is moderate, and the prepayment cost at the planned exit is modeled in the proceeds.
- The five exits verify as multifamily, complete and net-to-LP.
- The catch-up and affiliate fees come back in line.
- The downside sensitivity keeps LP capital whole with an exit cap above going-in.
