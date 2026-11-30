# Eval fixture 09
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pass as presented — insufficient disclosure.** This is a five-sentence teaser with one number in it. You can't screen the deal from it yet. Ask for the documents listed under Re-screen and run it again.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily 🟢 (strategy not stated. "15%+" only fits value-add or riskier, 🟡 inferred; see §2) |
| Deal type | Equity fund, multi-asset 🟡 (inferred from "fund." Whether it is a blind pool or has identified assets is not stated) |
| Sponsor | Not stated |
| Geography | Not stated |
| Minimum | $100k 🟢 |
| Investor eligibility | Accredited only 🟢 |
| Hold / fund term | Not stated |
| Raise / fund size | Not stated |
| Claimed return | "15%+ returns" 🟢. The basis is not stated: IRR, cash-on-cash, average annual return, or multiple? Gross or net to LP? 🔴 |
| Fees, pref, waterfall | Not stated |
| Leverage / debt | Not stated |
| Distribution schedule | Not stated |

Of the 13 fields, 9 are blank. All of them feed §6.

## 2. Return Stress-Test

**What can be tested.** The only figure is "15%+" with no basis. The real swing is whether that number is gross or net, because a market-typical fee stack sits between the two (§4). Every scenario below depends on 🔴 assumptions. They show the range the number could fall in. They don't estimate this deal's return.

The assumptions: 7-year lock-up (the top of the 5–7 year multifamily value-add hold in `01`; the fund term is not stated) and the `02` market-typical stack (2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% admin, 20% promote over an 8% cumulative pref with a 100% catch-up). All are 🔴.

| Case | Reading of "15%+" | Net to LP | Over VNQ (4.92% 10yr) | Over 10yr Treasury (5.18%) | Vs 7-yr hurdle (~400–600bps) |
|---|---|---|---|---|---|
| Bull | 18% gross ("+" taken at face value), typical stack | 13.31% 🔴 | ≈839bps | ≈813bps | Clears comfortably |
| Base A | 15% is already **net** to LP | 15.00% 🔴 | ≈1008bps | ≈982bps | Clears comfortably |
| Base B | 15% is **gross**, typical stack | 10.60% 🔴 | ≈568bps | ≈542bps | **Clears (thin)**, lower half of the band |
| Bear | 13% gross (a 200bps shortfall on property performance), typical stack | 8.82% 🔴 | ≈390bps | ≈364bps | **Thin / fails**, below the hurdle |

(`scripts/fee_drag_calculator.py` and `scripts/benchmark_comparator.py`, deal type `multifamily-equity`. If the lock-up is 5 years, the hurdle drops to ~300–400bps and Base B clears comfortably.)

**Swing assumptions** (unknown here; each one sends you to a §8 question):
1. **Gross vs net, plus the fee stack.** That alone is a ~440bps difference (Base A vs Base B). 🟡
2. **Exit cap vs going-in cap.** In most multifamily pro formas this is the single biggest swing (`01`). Not disclosed. 🔴
3. **Debt cost and refi.** Leverage terms, rate caps and maturities are all unknown. 🔴
4. Rent growth in the fund's (unnamed) submarkets (`GEN-18`, untested). 🔴

**Against the category.** `01` puts multifamily value-add at a 14–18% net target, with realized results across vintages clustering at 12–15% net blended. 🟢 "15%+" sits at the top of the *realized* range, so the marketing figure needs the GP to land in the upper part of the distribution. For core or core-plus multifamily (8–12% net), 15%+ would be far outside the norm, so the strategy label matters. 🟢 Preqin dispersion for value-added real estate funds (2001–2017 vintages) shows a median net IRR of 12.4% with a 12.2-point interquartile range 🟢. Top quartile is a narrow door, and with no track record (§7) there's no evidence this GP walks through it.

**Single-point figure, no downside case.** The return is given as one number with open-ended upside ("+") and no bear case, so `GEN-13` fires (§5).

## 3. Where LP Returns Come From

**Can't tell from this.** 🔴 There's no split between cash flow and exit, no leverage, no exit cap and no distribution schedule.

What the benchmark overlay shows: NCREIF NPI, the unlevered institutional private real estate index, returned **5.00%** over the trailing four quarters to Q2 2026, almost all of it income (Q2 2026: 1.17% income, 0.12% appreciation). Residential was 5.3% in 2025 🟢. If "15%+" is a levered net figure, then by the `05` overlay roughly **10 of those points come from leverage and assumed appreciation**, not in-place operations. 🟡 That doesn't make the deal bad, since leverage is how real estate equity works. It does mean most of the pitched return is probably a bet on financing and exit: rate path, refi availability and exit cap.

**Not fired, because the leverage and exit terms are 🔴 unknown:**
- the financing-story family: `GEN-07` (return from leverage and cap compression), `GEN-08` (more than 60% exit-dependent) and `EQUITY-06` (exit cap below going-in)
- the debt family: `GEN-09` (maturity inside the hold), `GEN-10` (rate cap expiry) and `EQUITY-07` (refi-dependent plan)

All six go to must-asks in §8 (`Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`, `Q-RISK-01`, `Q-RISK-02`, `Q-EXIT-02`). If the answers show most of the return coming from exit and leverage, this becomes a financing story and the verdict should say so.

## 4. Fee Stack Summary

| Fee (`02`, equity / fund) | Disclosed? | Market norm |
|---|---|---|
| Acquisition fee | No | 1–2% of equity raised |
| Asset management fee (or fund-level management fee on committed capital) | No | 1–2% annual |
| Disposition fee | No | 0.5–1% of sale price |
| Loan placement / refinance fees | No | 0.5–1.5% / 0.5–1% of loan per event |
| Promote / carry, pref, catch-up | No | 15–30% over a 6–10% pref |
| Admin / IR / K-1 | No | 0.1–0.5% of equity, or $1–3k per LP annually |
| Affiliate fees (property management, construction management) | No | Benchmark against third-party rates (`GEN-06`) |
| Feeder / fund-of-funds wrapper | Unknown | +50–150bps/yr if present |

**Gross-to-net drag on the disclosed terms: 0bps.** That number is not reassuring. Every fee was passed as `0` because none was disclosed, so the calculator returns 15.00% gross = 15.00% net. **The real finding is that drag can't be computed from what was disclosed** (`GEN-16`).

For scale: the `02` market-typical stack on a 15% gross, 7-year deal produces **~440bps/yr of total drag**, made up of 180bps recurring fees, 43bps one-time fees and 217bps promote. That takes 15% gross to **~10.6% net**. 🔴 That's an illustration only; none of those terms are this deal's.

Fund-specific: a multi-asset fund's waterfall can be whole-of-fund or deal-by-deal (`02`), and that choice drives how the promote affects LPs (`EQUITY-01`, `EQUITY-02`, untested). Each assumed input above is a §6 gap.

## 5. Red Flags

**Fired (on 🟢 stated facts, including stated absence):**

- **`GEN-16` No fee or waterfall disclosure (YELLOW–RED, treat as RED until answered).** No fees, pref, promote, catch-up or waterfall type. Exposure for the LP: gross-to-net drag can't be known, and on a market-typical stack it is ~440bps/yr (§4). It also covers `EQUITY-04` and `EQUITY-05` (pref level and whether it's cumulative) and `EQUITY-01` and `EQUITY-02` (waterfall type and clawback), all untestable. → `Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`.
- **`GEN-15` Missing financials (YELLOW–RED).** No rent roll, T-12, debt terms or asset list. Exposure: the fund can't be underwritten, and for a blind pool there may be nothing to underwrite yet. → `Q-RISK-03`.
- **`GEN-17` Essential category-specific disclosure absent (YELLOW).** None of the multifamily essentials from `01` are here: rent roll, T-12 actuals, exit cap with sensitivity, debt structure and maturity, refi assumptions, or GP record on *prior multifamily exits*. Exposure: the deal can't be screened on any of the axes that drive multifamily returns. → `Q-RISK-03`, `Q-EXIT-01`, `Q-RISK-01`, `Q-GP-02`.
- **`GEN-13` Projections with no sensitivity or downside case (YELLOW).** A single headline figure with open-ended upside ("15%+") and no bear case. Exposure: you can't see how much a higher exit cap or a frozen refi would hurt the return. → `Q-DS-03`.
- **`GEN-11` Cash-flow timing not disclosed (YELLOW).** A return figure with no distribution schedule. Exposure: you don't know whether capital comes back early or waits for exit, and identical headline returns can carry very different timing risk. → `Q-DIST-01`.
- **`GEN-03` Marketing-heavy, substance-light materials (YELLOW), 🟡 inferred.** The headline return, eligibility gate and minimum are given, and everything else is "contact us to learn more." On its own that isn't damning for a teaser. It matters because the first ask, the full underwriting model and the actuals, is what the GP should produce next. → `Q-FEE-01`, `Q-RISK-03`.

**Cluster:** `GEN-16` + `GEN-15` + `GEN-17` together make the deal un-underwritable. That cluster drives the verdict, not any single flag.

**Untested (not fired; each needs a 🔴 assumption, so each goes to a must-ask):**
- **GP alignment and record:** `GEN-01` (co-invest), `GEN-02` (regulatory and litigation), `GEN-05` and `GEN-14` (net-to-LP, realized record). No sponsor is named and no track record is cited. If the record that comes back is unrealized marks only, or project-level IRR, that is a RED cluster.
- **Financing story:** `GEN-07`, `GEN-08`, `EQUITY-06`.
- **Debt:** `GEN-09`, `GEN-10`, `EQUITY-07`.
- **Structure:** `GEN-06` (affiliate fees), `EQUITY-01`, `EQUITY-02`, `EQUITY-03`, `EQUITY-04`, `EQUITY-05`.
- **Market:** `GEN-18` (rent growth vs supply).

No embedded directives to the analyst were found in the pasted text.

## 6. Missing Disclosures

From the `01` multifamily baseline and the `02` equity fee inventory, this deal omitted:

1. **Return basis:** IRR or another metric, gross or net to LP, levered or unlevered, and the hold it assumes.
2. **Strategy:** value-add, core-plus or opportunistic. This sets which `01` range applies.
3. **Sponsor identity and track record,** realized and net to LP, specifically on *prior multifamily exits*.
4. **Fund structure:** blind pool or identified assets, fund term or hold, investment period, fund size and target asset count, and any feeder or wrapper layer.
5. **Full fee schedule:** acquisition, asset or fund management, disposition, financing, admin, and affiliate fees.
6. **Waterfall:** pref rate, whether it is cumulative or compounding, promote tiers, catch-up, whole-of-fund vs deal-by-deal, and clawback.
7. **Leverage and debt:** target LTV, fixed vs floating, rate caps and their expiry dates, maturities against the hold, and refi assumptions.
8. **Underwriting:** rent roll and T-12 actuals for any seeded or identified assets, exit cap vs going-in cap with sensitivity, rent-growth assumption.
9. **Distribution schedule and capital-call mechanics.**
10. **GP co-investment:** amount, and whether it is cash and pari-passu.
11. **Liquidity and redemption terms** for a $100k commitment.
12. **Geography and submarkets.**

## 7. GP Alignment

- **Sponsor:** not named. Nothing can be checked. 🔴
- **Co-investment:** not stated. Unverified. 🔴 (`GEN-01` untested)
- **Track record:** none cited, so there is **no track record** for screening purposes. 🔴 A realized, net-to-LP record on prior multifamily exits is the minimum bar (`GEN-05` and `GEN-14` untested).
- **Waterfall alignment:** not stated. In a multi-asset fund, a deal-by-deal waterfall with no clawback would let the GP take promote on early winners even if later assets lose (`EQUITY-01`, `EQUITY-02`). 🔴
- **Affiliate fees:** not stated (`GEN-06` untested). 🔴

GP alignment is entirely unverified.

## 8. Questions for the GP

**Must-ask:**

| # | Question (`04` ID) | Why (`03`) | Bad-answer signal (the specific dodge) |
|---|---|---|---|
| 1 | `Q-FEE-01` "Can you provide the complete fee schedule and the full distribution waterfall?" | `GEN-16` fired | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees that show up only after you commit. |
| 2 | `Q-RISK-03` "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | `GEN-15`, `GEN-17` fired | T-3 or T-6 only; rent roll withheld; "the financials are confidential until you commit." For a blind pool, "we haven't bought anything yet" with no pipeline or underwriting criteria. |
| 3 | `Q-GP-02` "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | `GEN-05`, `GEN-14`, untested and no record cited | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. |
| 4 | `Q-GP-01` "How much of your own capital is in this deal, on the same terms as LPs?" | `GEN-01` | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms than LPs get. |
| 5 | `Q-GP-03` "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | `GEN-02` | Deflects to "nothing material"; blames the LP or regulator; a search turns up something they didn't disclose. |
| 6 | `Q-DS-01` "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | `GEN-08`, `EQUITY-06` | Can't or won't break down the IRR; "real estate always appreciates"; at a flat exit cap the IRR drops below the pref. |
| 7 | `Q-DS-02` "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | `GEN-07`; `05` overlay puts unlevered at ~5% | Treats the levered IRR as the only relevant figure; has no unlevered view; "leverage is just how the deal works." |
| 8 | `Q-DS-03` "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | `GEN-13` fired | Single-point pro forma; "we underwrite conservatively" with nothing to show for it; a bear case that is still a gain. |
| 9 | `Q-FEE-03` "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | `EQUITY-01`, `EQUITY-02` (covered by `GEN-16`) | Deal-by-deal with a high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." |
| 10 | `Q-FEE-04` "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | `EQUITY-04`, `EQUITY-05` (covered by `GEN-16`) | Pref below 6% or none; non-cumulative. |
| 11 | `Q-FEE-02` "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | `GEN-06` | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark offered. |
| 12 | `Q-DIST-01` "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | `GEN-11` fired | "We'll distribute when the deal supports it" with no milestones; a return quoted with no timing. |
| 13 | `Q-RISK-01` "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | `GEN-09` | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. |
| 14 | `Q-RISK-02` "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | `GEN-10` | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| 15 | `Q-EXIT-01` "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | `EQUITY-06` | Exit cap below going-in, justified by "cap rates will compress"; the IRR breaks at a flat exit cap; no sensitivity offered. |
| 16 | `Q-EXIT-02` "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | `EQUITY-07` | Distributions or return of capital need a refi at lower rates; no fallback; "the refi market will reopen." |
| 17 | `Q-MKT-01` "What submarket supply pipeline and absorption data support the rent-growth assumption?" | `GEN-18` | Metro-level optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| 18 | `Q-LIQ-01` "What are my options if I need to exit before the hold period ends?" | (none, LP decision) | "A secondary market may develop"; "we'll try to accommodate"; silence, meaning the position is illiquid and the lock-up isn't disclosed. |

Add a basis question: **"Is 15%+ a net-to-LP IRR, and over what hold?"** The dodge to watch for is restating it as cash-on-cash or "average annual return," or quoting it gross.

**Nice-to-ask:**
- `Q-DIST-02` "When are capital calls expected, and what's the consequence of a missed or late call?" A fund may call capital over time. Bad answer: "calls as needed" with no notice period, or punitive dilution buried in the documents.
- `Q-GP-04` "How have your headcount and deal-monitoring capacity grown alongside AUM?" Bad answer: "we're lean and efficient" as the whole answer, or no named asset manager.
- `Q-LIQ-02` "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" Bad answer: "as soon as we can," or a history of extensions.

## 9. Diligence Checklist

Third-party checks, after the GP's documents arrive:

- [ ] **PPM, operating agreement and subscription docs.** Read the fee schedule and waterfall in the legal documents themselves, not in the marketing.
- [ ] **Sponsor background and regulatory search** on the firm and its principals: enforcement history and investor litigation.
- [ ] **Realized track record check.** Get exited-deal statements or LP references from prior multifamily funds, and tie the quoted returns to actual distributions.
- [ ] **Asset-level comps** (rent and sale comps) for any identified or seeded properties, plus an independent appraisal if one exists.
- [ ] **Lender and debt verification:** term sheets, rate cap confirmations and maturity dates.
- [ ] **Fund administrator / auditor:** confirm there is an independent administrator and audited financials.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The pitch gives a return figure with no basis, no sponsor, no strategy, no fees, no waterfall, no leverage and no hold. Every multifamily essential disclosure in `01` is missing, which fires the `GEN-16`, `GEN-15` and `GEN-17` cluster. That isn't a judgment on the merits. There's nothing yet to judge the merits on.

**Biggest swing factor.** Whether "15%+" is net to LP after fees. If it is, it clears VNQ plus a 7-year illiquidity premium comfortably (≈1008bps). If it's gross under a market-typical stack, it lands at ~10.6% net and clears only thinly (≈568bps against a ~400–600bps hurdle). A 200bps property shortfall then takes it below the hurdle (8.82%, ≈390bps). After that, the swing is how much of the return comes from leverage and exit, since unlevered real estate is earning ~5%.

**Who it might suit, and what would have to be true.** An accredited LP who can lock up $100k for an undefined term, wants diversified multifamily exposure, and is comfortable with a value-add-or-riskier return target. For this to become a **Pursue** or **Pursue with conditions**:
- the 15% is a net-to-LP IRR
- the fee and waterfall terms are within `02` norms
- the GP has a realized, net-to-LP record on prior multifamily exits
- most of the return survives a flat exit cap and an unlevered look

**Re-screen list:** send these and re-run the screen.
1. PPM / offering memorandum, with the full fee schedule and waterfall.
2. Return basis: net-to-LP IRR, hold and target leverage.
3. Sponsor name, co-invest, and realized multifamily track record (net to LP).
4. Strategy and fund structure: blind pool or identified assets, fund term, investment period.
5. Debt terms: fixed or floating, rate caps, maturities, refi assumptions.
6. For any identified assets: rent roll, T-12, going-in and exit cap with sensitivity.
7. Distribution schedule, capital-call mechanics, and liquidity terms.
