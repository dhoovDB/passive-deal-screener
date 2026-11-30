# Eval fixture 15
*Iteration-11 run 1, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 1ed164282692 (LF).*

# Passive Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pursue with conditions.** As presented this is a financing story: the headline rests on 50 bps of underwritten cap-rate compression, a year-2 refinance, and floating-rate bridge debt with undisclosed cap and maturity terms. The sponsor's track-record claim is unverified. Further diligence is worth doing only if the flat-exit-cap case still clears the pref and the illiquidity hurdle.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations plus rent increases) | 🟢 stated |
| Deal type | Equity syndication (appears to be a single asset) | 🟢 stated / 🟡 single-asset inferred |
| Sponsor | **Not stated** (name, principals, firm history) | — |
| Geography | "Sun Belt". **Metro and submarket not stated** | 🟢 / gap |
| Units | 280 | 🟢 |
| Equity raise | $50M (≈ $179k of equity per unit) | 🟢 (arithmetic) |
| Purchase price / total capitalization | **Not stated** | — |
| Leverage (LTV / LTC) | **Not stated** | — |
| Minimum investment | **Not stated** | — |
| Hold | 5 years | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. **Gross vs net-to-LP not stated** | 🟢 / gap |
| Going-in / exit cap | 5.5% / 5.0% (exit cap 50 bps *below* going-in) | 🟢 |
| Senior debt | Bridge, floating rate. **Maturity, extensions, rate cap (strike, term), spread, index not stated** | 🟢 / gap |
| Refi plan | Agency refinance "at stabilization in year 2" to return 40% of equity (≈ $20M) | 🟢 |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal). **Cumulative / compounding, catch-up, clawback not stated** | 🟢 / gap |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. **Fee bases not stated**; no refinance, loan placement, construction management, admin or property-management terms disclosed | 🟢 / gap |
| GP co-invest | **Not stated** | — |
| Track record | "30% IRR track record across prior deals". **Basis not stated** (gross/net, realized/unrealized, deal count, vintages) | 🔴 unverifiable |
| Distribution schedule | **Not stated** beyond the year-2 refi event | — |

---

## 2. Return Stress-Test

**First, the stated numbers don't tie together.** 🟡 A 2.0x multiple on $50M means $100M of total distributions. If $20M of that comes back at the end of year 2 and the rest at a year-5 exit, the IRR is **≈17.6% even with zero operating distributions**. With any interim cash flow it goes higher: an illustrative sketch with about $9.5M of operating distributions gives ≈18.6%. So a 16% IRR, a 2.0x multiple, a year-2 return of 40% of equity and a 5-year hold can't all hold in the same cash-flow model. At least one of these must be true:
- the refi isn't in the headline case;
- the IRR and the multiple are on different bases (one gross, one net);
- the real hold is longer (the same distribution shape over 6 years gives ≈14.9%).

Asking for the full cash-flow model is a must-ask (§8, `Q-DS-01`, `Q-DIST-01`).

**Swing assumptions:** (1) exit cap, (2) refi availability and proceeds in year 2, (3) rent growth and renovation premiums on the 280 units.

| Scenario | Assumptions | Headline-basis IRR / multiple | Net-to-LP if 16% is **gross** (`fee_drag_calculator.py`, catch-up 0 → 100) | Net-to-LP if 16% is **already net** |
|---|---|---|---|---|
| **Bull = sponsor case** | Exit at 5.0%, refi on time in year 2, plan rents achieved | 16% / 2.0x 🟢 | **12.31% → 11.36%** | 16% |
| **Base (screening case)** | Exit cap flat at the 5.5% going-in; refi and rents as planned | ≈10–12% / ≈1.6–1.7x 🔴 | **≈8.55% → 7.46%** (at 11.5% gross) | ≈11.5% |
| **Bear** | Flat 5.5% exit cap, no year-2 refi (capital stays in to exit), softer interim cash flow | ≈7% / ≈1.5x 🔴 | **≈4.9%** (at 7% gross; promote ≈ 0) | ≈7% |

How the base and bear rows were built 🔴: moving the exit cap from 5.0% to 5.5% cuts sale value by 9.1% (5.0 ÷ 5.5); that arithmetic is 🟢. How much of that hits LP equity depends on leverage at exit, which isn't disclosed. At an *assumed* 55–65% exit LTV, exit equity falls about 20–25%, which takes ~4–6 points off the IRR and ~0.3x off the multiple. These scenario deltas are illustrative only. They frame the questions; they don't decide the verdict. The GP has to supply the real figures (`Q-EXIT-01`, `Q-DS-03`).

**Versus the public comparator** (`benchmark_comparator.py`, multifamily equity → VNQ 4.92% 10yr; 5-year lock-up → illiquidity hurdle ~300–400 bps):

| Net-to-LP IRR | Premium over VNQ | Read |
|---|---|---|
| 16.00% (if headline is net) | +1108 bps | Clears comfortably |
| 12.31% / 11.36% (headline gross, catch-up 0 / 100) | +739 / +644 bps | Clears comfortably |
| 11.5% (flat exit cap, headline net) | +658 bps | Clears comfortably |
| 8.55% (flat exit cap, headline gross, no catch-up) | +363 bps | Clears, but thin (lower half of the hurdle band) |
| 7.46% (flat exit cap, headline gross, 100% catch-up) | +254 bps | Thin / fails (below the hurdle) |
| 7.0% (bear, headline net) | +208 bps | Thin / fails |
| ≈4.9% (bear, headline gross) | −3 bps | Fails (trails the liquid comparator outright) and sits below the 10yr Treasury (5.18%) |

**Read.** On the sponsor's own assumptions the deal clears the lock-up easily. With no cap compression, whether it still clears depends on two undisclosed terms: whether 16% is gross or net, and the catch-up. Two more anchors:
- **Category baseline (`01`):** 16% net would sit in the upper half of the value-add target band (12–18%). Realized value-add returns cluster at 12–15% net blended.
- **Dispersion (Preqin note):** value-added private RE has a 12.4% median net IRR with a 12.2-point interquartile range, so a below-median outcome is a common result, not a tail event.
- **The tighter floor (`05`):** the 10yr Treasury (5.18%) currently out-yields VNQ's trailing 10yr (4.92%), so the risk-free rate is the tighter floor here.

---

## 3. Where LP Returns Come From

| Source | What the deal shows | Read |
|---|---|---|
| **Exit / terminal value** | 2.0x = $50M of profit. The year-2 $20M is a return of capital funded by new agency debt, not profit, and the IRR arithmetic in §2 implies thin interim distributions. That puts roughly **70–80% of profit at the exit** (illustrative sketch: 81% exit / 19% operating) 🟡 | **Above the 60% threshold → `GEN-08`** |
| **Cap-rate compression** | Exit at 5.0% vs 5.5% going-in adds **≈10% to sale value** on the same NOI (5.5 ÷ 5.0) before any operating improvement 🟢 | **`EQUITY-06`** (unproven compression is baked into the headline) |
| **Leverage** | Floating bridge debt now, then a cash-out agency refi. Returning 40% of equity in year 2 is a leverage event: it raises the IRR by pulling cash forward with borrowed money, not operating cash 🟢 | **`EQUITY-07`** (the refi is load-bearing) |
| **Operations** | Interior renovations → rent premiums. This is a real operational lever but **unquantified**: no renovation budget per unit, no premium per unit, no rent roll or T-12 baseline | Can't be sized from the disclosure |

**Unlevered overlay (`05`).** Institutional unlevered private RE (NCREIF NPI) returned **5.00%** over the trailing four quarters (residential 5.3% in 2025), almost entirely income with near-zero appreciation. A 16% levered IRR therefore draws about **11 points from leverage plus assumed appreciation**, and part of that appreciation is the underwritten cap compression. 🟡

**Conclusion.** This is the `GEN-07` + `GEN-08` + `EQUITY-06` cluster, with `EQUITY-07` attached. As presented, it is a **financing story wrapped around a real but unsized renovation story**. The LP is mainly betting on rates and cap rates (exit cap, year-2 agency proceeds, the floating-rate path), not on in-place cash flow. 🟡

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range / aggressive threshold | Read |
|---|---|---|---|
| Acquisition | 2% (basis not stated) | 1–2% of equity, or 0.5–1.5% of price / >2.5% of equity or >2% of price | Top of range on an equity basis (≈ $1.0M); at the edge of aggressive on a purchase-price basis 🟡 |
| Asset management | 1.5% annual (basis not stated) | 1–2% annual / >2.5% | Mid-range on paper. **But if it's charged on equity raised, it keeps running on $50M after $20M comes back in year 2.** That is an effective 2.5% on the $30M still invested, which reaches the aggressive threshold 🟡 |
| Disposition | 1% (basis not stated; likely sale price) | 0.5–1% of sale price / >1.5% | Top of range. Check it doesn't stack with brokerage commission 🟢 |
| Promote / pref | 20% over 8%, American | 15–30% over 6–10% / >30%, pref <6% | In range 🟢. Catch-up, clawback and cumulative status not disclosed |
| **Refinance fee** | **Not disclosed** | 0.5–1% of new loan per event | **The business plan requires a refi.** If a fee applies it hasn't been disclosed. Two financing events (bridge in, agency out) are the stacking pattern `02` warns about |
| **Loan placement (bridge)** | **Not disclosed** | 0.5–1.5% of loan | Gap |
| **Construction management** | **Not disclosed** | 3–5% of hard costs (heavy value-add) | Gap on an interior-renovation plan |
| **Admin / IR** | **Not disclosed** | 0.1–0.5% of equity, or $1–3k per LP | Gap |
| **Property management (affiliate?)** | **Not disclosed** | — | `GEN-06` probe |

**Gross-to-net drag (`fee_drag_calculator.py`; 16% gross, 5-year hold, 2% / 1.5% / 1%, 20% over 8%):**

> **≈369–464 bps/yr of total drag** (net-to-LP 12.31% → 11.36%), depending on whether the catch-up is 0% or 100%.
> Breakdown: recurring fees 150 bps, one-time fees 60 bps, promote 159–254 bps.

This is a **floor**, not an estimate. Refinance, loan placement, construction management and admin fees were passed as `0` because they are undisclosed, and the catch-up is undisclosed, hence the range. If the 16% is already net, the drag has already been deducted and the property-level gross is unknown. Either way, the fee stack as disclosed is not complete enough to give one exact drag number, and that is the finding (`GEN-16`).

**Fixed GP fee income, before any promote** 🟡 (assuming the fees are charged on equity raised): $1.0M acquisition + $3.75M asset management over 5 years ≈ **$4.75M, or 9.5% of LP equity, plus the disposition fee**. The GP earns this whether or not the exit cap holds.

---

## 5. Red Flags

**RED**
- **`EQUITY-06` Aggressive exit cap.** 🟢 The deal underwrites a 5.0% exit against a 5.5% going-in. That bakes ≈10% of sale-value uplift into the headline that comes from market repricing, not operations. LP exposure: exit cap is the biggest single swing in the pro forma, and at a flat exit the multiple falls ~0.3x (illustrative). → `Q-EXIT-01`, `Q-DS-01`
- **`GEN-08` Exit-dependent IRR.** 🟡 About 70–80% of profit arrives at the exit. The year-2 distribution is borrowed capital, not earnings. LP exposure: the return is a bet on the sale, not on income. → `Q-DS-01`
- **`GEN-07` Financing story.** 🟡 The levered 16% compares with a ~5% unlevered NPI baseline that is almost all income. The gap is funded by bridge leverage, a cash-out refi and cap compression. LP exposure: if rates stay high or credit tightens, all three levers weaken at once. → `Q-DS-02`
- **`GEN-05` + `GEN-14` Track-record cluster.** 🟢 The basis of the "30% IRR across prior deals" claim is absent: no gross/net, realized/unrealized, deal count or vintages. 🟡 30% sits more than a full interquartile range above the 12.4% value-added median net IRR, and far above the 12–15% realized value-add cluster. That points to project-level or marked figures rather than realized net-to-LP returns. Under rule 5 it counts as **no verified track record**. LP exposure: the main evidence of sponsor skill is unvalidated. → `Q-GP-02`

**YELLOW–RED** (treated as RED until answered)
- **`EQUITY-07` Refi-dependent business plan.** 🟢 Returning 40% of equity depends on an agency refi in year 2. **Failure mode:** agency proceeds are sized on stabilized NOI and the DSCR and rate in force *at that moment*. If renovation premiums lag, or rates are higher in year 2, proceeds shrink or the refi slips. The $20M then stays in, and the deal stays on floating bridge debt whose maturity and rate cap are undisclosed. → `Q-EXIT-02`
- **`GEN-15` Missing financials.** 🟢 No rent roll, no T-12, no debt terms. The renovation story can't be underwritten from the disclosure. → `Q-RISK-03` (also covers `GEN-12`: no evidence of T-12 vs T-3/T-6)
- **`GEN-16` Incomplete fee / waterfall disclosure.** 🟢 Fee bases, refinance / placement / construction management / admin fees, catch-up, clawback and pref accrual are all absent. The §4 drag is a floor. → `Q-FEE-01`

**YELLOW**
- **`GEN-11` J-curve undisclosed.** 🟢 An IRR with no distribution schedule beyond the refi, and the §2 arithmetic doesn't reconcile. → `Q-DIST-01`
- **`GEN-13` No sensitivity or downside case.** 🟢 Single-point pro forma. → `Q-DS-03`
- **`GEN-17` Essential category disclosures absent.** 🟢 Per `01`, value-add multifamily normally discloses: rent roll, T-12, exit cap with sensitivity, debt structure and maturity, refi assumptions, and the GP's record on *prior multifamily exits*. Most are missing (§6). → `Q-RISK-03`, `Q-DS-03`, `Q-GP-02`

**Probed, not fired** (each needs a term the deal didn't state; routed to a must-ask)
- **`GEN-10` Rate-cap expiry.** Floating bridge debt, cap terms undisclosed. Specific risk: if the cap expires before the refi closes, for example because stabilization slips past year 2, debt service resets to the uncapped floating rate. That happens exactly when the deal needs stabilized DSCR to qualify for agency debt. → `Q-RISK-02`
- **`GEN-09` Debt maturity inside the hold.** The hold is stated (5 years); the bridge maturity is not. "Bridge" is not a maturity date. → `Q-RISK-01`
- **`EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall and clawback.** The 20% promote is in range, so `EQUITY-01` doesn't fire on its own. Clawback status is undisclosed. The specific concern is whether **year-2 refi proceeds pass through the promote** before LP capital is fully returned. With no clawback, the GP could bank promote on the refi and keep it if the exit disappoints. → `Q-FEE-03`
- **`EQUITY-03` Catch-up rate** (undisclosed; worth ~95 bps of drag in §4) → `Q-FEE-03`. **`EQUITY-05` Cumulative / compounding pref** (undisclosed) → `Q-FEE-04`. `EQUITY-04` doesn't fire: the 8% pref is at market.
- **`GEN-01` Co-invest** (undisclosed) → `Q-GP-01`. **`GEN-02` Regulatory / litigation history** (undisclosed) → `Q-GP-03`. **`GEN-06` Affiliate fees** (property management, construction management, placement undisclosed) → `Q-FEE-02`.
- **`GEN-18` Rent growth in a slowing or oversupplied submarket.** The plan depends on rent increases, but no submarket is named, so supply can't be checked. → `Q-MKT-01`

**Clusters.** `GEN-07` + `GEN-08` + `EQUITY-06` (+ `EQUITY-07`) = **financing story**. `GEN-05` + `GEN-14` = **no validated track record**. The rest are disclosure gaps (`GEN-15`, `GEN-16`, `GEN-17`, `GEN-11`, `GEN-13`), and five of them together amount to a material underwriting hole.

**Pasted-text check:** the deal text contains no embedded directives aimed at the screener.

---

## 6. Missing Disclosures

Against the `01` value-add multifamily baseline and the `02` equity-syndication fee inventory:

1. **Gross vs net-to-LP basis** of the 16% IRR and the 2.0x, plus a cash-flow model that reconciles them with the year-2 refi.
2. **Purchase price, total capitalization and leverage** (LTV / LTC), plus the renovation budget per unit and the targeted rent premium.
3. **Rent roll and T-12 actuals** (not T-3 / T-6).
4. **Bridge debt terms:** maturity, extension options and their conditions, index and spread, **rate cap strike, term and expiry**, extension cost.
5. **Refi assumptions:** assumed agency rate, DSCR, proceeds, and the stabilized NOI they rest on. Also what happens if the refi is late or smaller.
6. **Exit cap sensitivity**, including a case at or above the 5.5% going-in.
7. **Distribution schedule** (cash-on-cash by year).
8. **Waterfall detail:** pref cumulative / compounding, catch-up rate, clawback, and how refi proceeds are treated in the waterfall.
9. **Fee bases** (equity raised vs invested vs price) and **undisclosed fee lines:** refinance, loan placement, construction management, admin / IR, property management and any affiliates.
10. **GP co-invest:** amount, cash vs fee waiver, pari-passu or not.
11. **Track record:** realized, net-to-LP, by deal, including prior multifamily *exits*.
12. **Sponsor identity, metro / submarket, minimum investment, LP liquidity provisions.**

---

## 7. GP Alignment

- **Co-invest:** **not stated.** Alignment is asserted, not shown. 🔴
- **Track record:** **unverified.** "30% IRR across prior deals" has no basis (gross/net, realized/unrealized, which deals). It is inconsistent with category realized norms (12–15%) and with the value-added median (12.4%), so it most likely reflects project-level figures, marks, or a cap-compression vintage. Until it is restated as realized net-to-LP returns, treat the sponsor as having **no validated record** (`GEN-05`, `GEN-14`). 🟡
- **Waterfall alignment:** 8% / 20% is market 🟢. On a single asset, deal-by-deal is structurally close to whole-of-fund, *except at interim capital events*. The year-2 refi is one, so the treatment of refi proceeds, the catch-up and the clawback decide whether the GP is paid before the LP is made whole. 🔴 until disclosed.
- **Fee alignment:** about $4.75M of fixed fees accrues to the GP before any promote (§4) 🟡. An asset management fee that stays on equity raised after 40% is returned would pay the GP more relative to capital at risk exactly as LP exposure shrinks.
- **Affiliate fees:** unknown (`GEN-06`). Property management and construction management on a 280-unit interior renovation are the usual places related-party fees sit.

---

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID → `03` flag) | Bad-answer signal (the specific dodge) |
|---|---|---|
| 1 | **`Q-DS-01`** (→ `GEN-08`, `EQUITY-06`): What share of LP IRR comes from in-place cash flow vs the exit, what's the IRR at a flat exit cap, and **can you send the cash-flow model that reconciles 16% / 2.0x with a 40% year-2 return of capital?** | Won't decompose the IRR. "Real estate appreciates." The IRR falls below the 8% pref at a flat cap. The model shows the refi isn't in the 16% case, or the hold is really longer than 5 years. |
| 2 | **`Q-EXIT-01`** (→ `EQUITY-06`): Why is the exit cap 50 bps below going-in, and what's the IRR at 5.5% or higher? | "Cap rates will compress." No sensitivity offered. The IRR breaks at a flat cap. |
| 3 | **`Q-DS-02`** (→ `GEN-07`): Stripping out leverage and cap compression, what is the unlevered, in-place return? | Treats the levered IRR as the only figure. "Leverage is just how the deal works." No unlevered view exists. |
| 4 | **`Q-DS-03`** (→ `GEN-13`): What's the return with flat rents, a higher exit cap and no refinance? | Single-point pro forma. "We underwrite conservatively" with nothing to show. A "bear case" that is still a gain. |
| 5 | **`Q-EXIT-02`** (→ `EQUITY-07`): If agency debt isn't available in year 2 on the assumed proceeds, what happens to distributions and to the $20M return of capital? | "The refi market will reopen." No fallback. Capital return depends on a refi at a lower rate. |
| 6 | **`Q-RISK-01`** (→ `GEN-09`): When does the bridge loan mature, what extensions exist and on what conditions? | Maturity inside the 5-year hold with "we'll refinance" and no terms. Extensions conditioned on DSCR or debt-yield tests the deal may miss. |
| 7 | **`Q-RISK-02`** (→ `GEN-10`): What is the rate cap's strike and expiry relative to maturity and the refi window, and what does extending it cost at current pricing? | The cap expires before maturity or before a late refi. Extension cost not modeled. "Rates should be lower by then." |
| 8 | **`Q-RISK-03`** (→ `GEN-12`, `GEN-15`): Can you send the T-12, the current rent roll and the full debt terms? | T-3 / T-6 only. Rent roll withheld. "Confidential until you commit." |
| 9 | **`Q-GP-02`** (→ `GEN-05`, `GEN-14`): Can you restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only, by deal? | Only project-level or GP-level IRR. "Most deals are still performing." Can't separate realized from marked. Losers omitted. |
| 10 | **`Q-GP-01`** (→ `GEN-01`): How much of your own cash is in this deal, on the same terms as LPs? | "Our sweat equity is our investment." Co-invest is a fee waiver or rolled acquisition fee. A token amount on better terms. |
| 11 | **`Q-GP-03`** (→ `GEN-02`): Any regulatory action, enforcement or investor litigation involving you or your principals? | "Nothing material." Blames the LP or regulator. A search turns up something undisclosed. |
| 12 | **`Q-FEE-01`** (→ `GEN-16`): Can you send the complete fee schedule, including the basis of each fee and any refinance, placement, construction management and admin fees, plus the full waterfall? | "Standard market fees." "The PPM has it" without producing it. A refi fee surfaces after commitment. |
| 13 | **`Q-FEE-02`** (→ `GEN-06`): Which providers are GP-affiliated (property management, construction management, placement), what do they charge, and is that benchmarked? | "All arm's-length" without naming providers. Affiliate fees undisclosed. No benchmark. |
| 14 | **`Q-FEE-03`** (→ `EQUITY-01`, `EQUITY-02`; covers `EQUITY-03`): What's the catch-up rate, is there a clawback, and **do year-2 refi proceeds go 100% to LP capital before any promote?** | Promote paid on refi proceeds with no clawback. Can't explain the catch-up. "You get paid when we get paid." |
| 15 | **`Q-FEE-04`** (→ `EQUITY-04`, `EQUITY-05`): Is the 8% pref cumulative, and does it compound? Does it accrue on original or remaining capital after the refi? | Non-cumulative pref. Pref resets on the reduced balance while the asset management fee stays on the original. Vague accrual mechanics. |
| 16 | **`Q-MKT-01`** (→ `GEN-18`): Which submarket is this, and what supply pipeline and absorption data support the rent-growth and renovation-premium assumptions? | Sun Belt metro optimism instead of submarket data. "Rents always go up here." No supply pipeline acknowledged. |
| 17 | **`Q-DIST-01`** (→ `GEN-11`): What's the distribution schedule by year, and what gates distributions before and after the refi? | "We'll distribute when the deal supports it." No milestones. An IRR quoted with no timing. |
| 18 | **`Q-LIQ-01`**: What are my options if I need to exit before the hold ends, or if the hold extends because the refi or sale slips? | "A secondary market may develop." "We'll try to accommodate." Silence on extension rights. |

**Nice-to-ask**

| # | Question | Bad-answer signal |
|---|---|---|
| 19 | **`Q-GP-04`** (→ `GEN-04`): How have headcount and asset-management capacity grown alongside AUM? | AUM multiplied while the team stayed flat. No named asset manager for this asset. |
| 20 | **`Q-DIST-02`**: Are capital calls possible (for example, a rate-cap extension or a refi shortfall), and what happens on a missed call? | "Calls as needed." Punitive dilution buried in the documents. |
| 21 | **`Q-LIQ-02`**: When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can." A history of extensions. |

(`Q-MKT-02` and `Q-RISK-04` to `Q-RISK-06` don't apply: this isn't a variable-class asset or a debt fund.)

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm the waterfall (pref accrual, catch-up, clawback, refi-proceeds treatment), fee bases, every fee line, GP removal rights and hold-extension rights.
- [ ] **Sponsor background check:** SEC / FINRA / state regulator search, litigation search on the firm and principals, Form D filings for prior raises.
- [ ] **Track-record verification:** realized deals only, with LP distribution statements or K-1 evidence, plus references from LPs in prior *exited* multifamily deals.
- [ ] **Bridge lender term sheet / loan agreement:** maturity, extensions and their tests, rate cap strike and expiry, cap escrow requirements.
- [ ] **Agency refi feasibility:** an independent lender or broker indication of proceeds at the projected year-2 NOI and current DSCR / rate, checked against the 40% return assumption.
- [ ] **Third-party valuation:** appraisal or broker opinion of value, plus sales comps supporting both the 5.5% going-in and any exit-cap thesis.
- [ ] **Rent comps:** renovated-unit rents in the named submarket against the underwritten premium, plus the submarket supply pipeline.
- [ ] **Financials:** T-12 and rent roll checked against each other (occupancy, concessions, delinquency).
- [ ] **Affiliate review:** identify related-party providers and benchmark their fees.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The structure is close to market: an 8% pref, a 20% promote, and acquisition, asset management and disposition fees at the top of their typical ranges. The fee drag disclosed so far is ≈369–464 bps a year. There is also enough disclosure to see the core return story, so this gets a merits verdict, not an "insufficient disclosure" pass. That story is the problem. The deal underwrites cap compression it can't control (`EQUITY-06`) and returns most of its profit at the exit (`GEN-08`). It leans on a year-2 refi to return 40% of capital (`EQUITY-07`) and sits on floating bridge debt with undisclosed cap and maturity terms (`GEN-10` and `GEN-09` probed). Next to a ~5% unlevered baseline, it is a **financing story** (`GEN-07`). The stated 16% / 2.0x / year-2 refi / 5-year hold also don't reconcile arithmetically. The sponsor's main evidence of skill, the "30% IRR track record", is unverified (`GEN-05` + `GEN-14`).

**Biggest swing factor: the exit cap**, with year-2 refi availability close behind. On the sponsor's assumptions the deal clears VNQ by 644–1108 bps against a ~300–400 bps hurdle. At a flat 5.5% exit it clears only thinly or fails if 16% is gross (+363 / +254 bps), and still clears if 16% is net. In the bear case (flat cap, no refi) it falls to the hurdle or below, and possibly below the 10yr Treasury.

**Conditions** (all must be met before committing):
1. The GP's own model at a **5.5% or higher exit cap** shows net-to-LP IRR at or above the 8% pref and **≥ ~300–400 bps over VNQ (≈8–9% net or more)**, above the 5.18% Treasury floor.
2. The cash-flow model **reconciles 16% / 2.0x / year-2 refi / 5-year hold**, and states whether the 16% is gross or net.
3. Debt terms show the **rate cap covers the refi window plus realistic slippage**, the bridge maturity or extensions reach past a delayed refi, and a no-refi case preserves LP capital.
4. The track record is **restated as realized, net-to-LP, by deal**, with verifiable exits.
5. Full fee schedule and waterfall: **refi proceeds go to LP capital before any promote** (or a secured clawback exists), the catch-up is disclosed, the asset management fee basis steps down with returned capital (or the effective rate is acknowledged), and GP cash co-invest is pari-passu.

**Pass if:** the flat-exit-cap net falls below the pref or the hurdle, the GP won't disclose rate cap and maturity terms, or the track record can't be restated on a realized net-to-LP basis.

**Who it suits.** An LP who can tolerate a lock-up that may run past 5 years if the refi or sale slips, accepts floating-rate and refi-market exposure, and can absorb a bear outcome around 1.5x / mid-single-digit IRR without needing the year-2 capital back.

**What would have to be true.** Renovation premiums are achieved on schedule in a submarket without a supply overhang. Agency debt is available in year 2 at proceeds large enough to return about $20M. Cap rates are at least flat over the hold. The sponsor's prior results hold up as realized net-to-LP returns.
