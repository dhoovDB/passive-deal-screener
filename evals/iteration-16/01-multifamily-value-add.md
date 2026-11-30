# Eval fixture 01
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

**Verdict: Pursue with conditions.** As underwritten this is a financing story: the exit cap sits below the going-in cap, about three-quarters of the projected profit arrives at sale, and a floating-rate bridge loan carries it. It earns more diligence only if the LP return still clears the 8% pref at a flat exit cap and the debt terms hold up.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt". Metro and submarket not stated |
| Size | 280 units 🟢. LP equity per unit = $50M / 280 ≈ **$178.6k** (arithmetic) |
| Purchase price / total capitalization | Not stated |
| Leverage (LTV/LTC) | Not stated. "Bridge debt, floating rate" only |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 |
| Raise | $50M equity 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP: not stated** |
| Pref / promote | 8% pref, 20% promote, American (deal-by-deal) waterfall 🟢. Cumulative or not, catch-up, and clawback: not stated |
| Caps | Going-in 5.5%, exit 5.0% 🟢 |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. **The basis for each (equity, price or revenue) is not stated** |
| Track record | "30% IRR across prior deals." Realized or unrealized, net or gross, and which deals: not stated |

The two pairings give some inference room (🟡):
- 16% IRR with 2.0x over 5 years doesn't work as a single payout at sale, which would give 14.87%. If distributions are level, the pairing implies about **5.35% a year in cash** (≈0.27x over the hold) and **≈1.73x at exit**.
- At 8% a year paid in cash, the same 2.0x would produce 16.6%. The pro forma therefore does not pay the pref in full from current cash flow.

## 2. Return Stress-Test

**The swing assumptions:**
1. **Exit cap.** 5.0% against a 5.5% going-in.
2. **Renovation rent premium / NOI growth.** The amount isn't stated.
3. **The floating-rate bridge debt.** Rate path, rate-cap expiry and maturity or extension. None of these are stated.

**Two 🟢 facts from the stated caps:**
- On the same NOI, the 5.0% exit cap prices the asset **10% above** what a 5.5% cap would (5.5 / 5.0).
- Moving the exit back to 5.5% cuts exit value by **9.1%**. An NOI shortfall of 9.1% at a 5.0% exit destroys the same amount of value.

**Scenarios.** The value changes below are applied to the inferred LP cash-flow shape (≈5.35% a year, then ≈1.73x at exit). Leverage is not disclosed, so the equity effect is shown at 50/60/70% debt-to-exit-value 🔴.

| Case | Exit cap | LP multiple | LP IRR | Basis |
|---|---|---|---|---|
| Bull (sponsor case) | 5.0%, rent plan delivered | 2.0x | 16% | 🟢 stated (gross or net unknown) |
| Base (no cap compression) | 5.5% = going-in, rent plan delivered | 1.68x / **1.61x** / 1.47x | 11.9% / **10.8%** / 8.8% | 🔴 leverage assumed |
| Bear | 6.0% (+100bps on going-in) | 1.42x / **1.28x** / 1.04x | 8.0% / **5.5%** / 0.8% | 🔴 leverage assumed |

Bold figures are the 60% case.

**Where it breaks (🟡 shape, 🔴 leverage):**
- An exit-equity haircut of about **33%** drops the LP to the 8% pref.
- A haircut of about **58%** takes the LP to a 0% IRR.
- The exit cap that breaks the pref is **≈5.56% at 70% leverage, ≈5.77% at 60% and ≈6.0% at 50%**. At higher leverage, selling at the going-in cap alone nearly breaks the 8% pref.

**Limits of these figures:**
- If 16% is net to LP, lower profit also shrinks the promote, so the rows above are slightly too harsh.
- If 16% is gross, every row falls further by at least the ~210 bps of fixed fees (§4).
- Interim cash in a floating-rate deal is also exposed to the rate, which the table holds constant.

**Negative-leverage check (🟡, spread 🔴).**
- The going-in cap is 5.5%, against a 3-month T-bill of 4.24% (FRED snapshot, 2026-09-24), used here as a proxy for the floating-rate index.
- Any loan spread above roughly 126 bps puts the all-in floating rate above the going-in yield.
- At that point the debt costs more than the asset earns in place. Early distributions then depend on the renovation premium arriving quickly, and the rate cap and loan maturity become the real risks.

**Benchmark** (`benchmark_comparator.py`, multifamily value-add vs VNQ 4.92% 10yr, 5-year lock-up, hurdle ~300–400 bps):

| LP net IRR used | Premium over VNQ | Read |
|---|---|---|
| 16.0% (if the headline is already net) | +1108 bps | Clears comfortably |
| 12.31% / 11.36% (if 16% is gross; fee-drag range, §4) | +739 / +644 bps | Clears comfortably |
| ~10.8% (base: no cap compression, 60% leverage 🔴) | +588 bps | Clears comfortably |
| ~5.5% (bear: 6.0% exit, 60% leverage 🔴) | +58 bps | **Thin / fails.** Only ~32 bps over the 10yr Treasury (5.18%) |

**Read:**
- The headline clears the illiquidity hurdle, but the hurdle is not the binding constraint. The exit cap is.
- 16% is only ~61 bps above SPY's 15.39% trailing 10yr. A net figure in the 11–12% range trails that liquid, free alternative outright, so the deal owes the LP a diversification rationale (`05`).
- Dispersion: value-added private RE had a median net IRR of 12.4% with a 12.2-point interquartile range (Preqin note). A 16% claim is a top-half outcome, not a median one.
- 16% sits inside the `01` value-add target (12–18%). Realized value-add results cluster at 12–15% net.

## 3. Where LP Returns Come From

**Exit (🟡).** On the implied level-distribution shape:
- About **73% of profit** (≈87% of all distributions) arrives at sale.
- Even if the full 8% were paid in cash every year from day one, exit would still be 60% of profit, and the 16%/2.0x pairing shows it isn't.
- This is over the >60% line → **GEN-08**.

**Cap-rate compression (🟢).** The 5.5% → 5.0% assumption alone adds 10% to exit value on any NOI → **EQUITY-06**.

**Leverage (🟡).**
- NCREIF NPI, the unlevered institutional private-RE index, returned 5.00% over the trailing four quarters, almost all of it income.
- Residential returned 5.3% in 2025, with appreciation ≈0.2%.
- Against a 16% levered headline, **about 10.7 points come from leverage plus assumed appreciation, not in-place operations.**

**Operations.** The interior-renovation and rent-raise thesis is real value creation in principle. The premium per unit, the renovation budget and the in-place NOI are not stated, so the operational share can't be separated from the financing share. That separation is the key must-ask (Q-DS-01 / Q-DS-02).

**Conclusion:** EQUITY-06 (🟢) + GEN-08 (🟡) + GEN-07 (🟡) = **the financing-story cluster.** The return depends on the sale and on cap compression, financed with floating-rate short-term debt.

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2% | 1–2% of equity, or 0.5–1.5% of price. Aggressive >2.5% of equity or >2% of price | Top of range if on equity. At the aggressive edge if on price. **Basis unstated** |
| Asset management | 1.5% / yr | 1–2% of equity raised. Aggressive >2.5% | In range. Basis unstated (equity raised, invested capital or revenue) |
| Disposition | 1% | 0.5–1% of sale price. Aggressive >1.5% | Top of range. Check that it doesn't double up with the broker commission |
| Promote | 20% over 8% pref | 15–30% over 6–10% | Mid-market. Catch-up, cumulative pref and clawback unstated |
| Loan placement / refinance | Not stated | 0.5–1.5% of loan per event | Bridge debt usually means a later takeout or refi. Ask |
| Admin / IR | Not stated | 0.1–0.5% of equity or $1–3k per LP | Ask |
| Property management (affiliate?) | Not stated | — | GEN-06 probe |

**Dollar terms on an equity basis (🟢 arithmetic, assuming equity basis):** acquisition $1.0M + asset management $750k a year × 5 = $3.75M + disposition $0.5M = **$5.25M, 10.5% of LP equity**, before promote.

**Gross-to-net drag (`fee_drag_calculator.py`: 16% gross, 5 years, 20/8, stated fees, undisclosed fees passed as 0):**
- **≈464 bps a year in total drag**, taking net LP IRR to ≈11.36%. That breaks down as 150 bps recurring, 60 bps one-time and 254 bps promote.
- The catch-up is undisclosed. The 464 bps figure uses the calculator's ASSUMED 100% catch-up, which is a §6 gap.
- With no catch-up, drag is ≈369 bps and the net is ≈12.31%.
- If acquisition and disposition are charged on purchase and sale price rather than equity, the one-time drag rises. An illustrative run at a price of 3x equity and a sale of 3.5x 🔴 gives ≈594 bps and a net of ≈10.06%.

**The finding:**
- The headline fees are in market range.
- **Whether the 16% already has these ~464 bps taken out is undisclosed**, and that is the gap that matters.
- If 16% is gross, the LP's likely outcome is roughly 11–12% before any exit-cap stress, which sits in the `01` realized band rather than above it.

## 5. Red Flags

**RED**
- **EQUITY-06: exit cap below going-in** (🟢). The 5.0% exit against 5.5% going-in builds 10% of unproven cap compression into the IRR. At 70% leverage, selling at the going-in cap alone nearly breaks the 8% pref (§2). → Q-EXIT-01
- **GEN-08: exit-dependent IRR** (🟡). About 73% of profit arrives at sale on the implied shape, and more than 60% even under a generous full-pref-in-cash assumption. The LP is making a bet on the sale, not collecting income. → Q-DS-01
- **GEN-07: financing story** (🟡). Cap compression plus ~10.7 points of return above the NCREIF unlevered baseline, carried by floating-rate bridge debt. The operational share is undemonstrated. → Q-DS-02
- **GEN-14 + GEN-05: unverified track record** (🟢 no realized exits cited; 🟡 basis).
  - "30% IRR across prior deals" cites no realized exits, no net-to-LP figure and no deal list.
  - 30% is about twice the `01` realized value-add band (12–15% net).
  - That points to project-level or gross figures, unrealized marks, or a favourable vintage window.
  - As presented, this is a RED cluster and no validated record (`03` notes). → Q-GP-02

**YELLOW–RED**
- **GEN-15: missing financials** (🟢 as presented). No rent roll, no T-12 and no complete debt terms. The renovation-premium thesis can't be checked against in-place rents. → Q-RISK-03
- **GEN-16: partial fee/waterfall disclosure.** Fee bases, catch-up, clawback, cumulative pref, loan and admin fees are unstated, so drag can only be given as a range (369–594 bps). → Q-FEE-01

**YELLOW**
- **GEN-11: no distribution schedule** (🟢). An IRR is quoted without a schedule. The implied ~5.35% a year sits below the 8% pref, so pref accrues and the J-curve shape matters. → Q-DIST-01
- **GEN-13: no sensitivity or downside case** (🟢 as presented). A single-point pro forma on the deal's largest swing assumption. → Q-DS-03
- **GEN-17: essential category disclosures absent.** See §6. → Q-RISK-03, Q-EXIT-01

**Probed, not fired (the stated facts don't establish them)**
- **GEN-10: rate-cap expiry.** The debt is floating, but the cap's strike, term and expiry are unstated. This is the 2022–24 failure pattern and must be answered before commitment. → Q-RISK-02
- **GEN-09: debt maturity inside the hold.** The hold (5 years) is stated; this loan's maturity is not. A bridge loan's usual term is not this loan's maturity. → Q-RISK-01
- **EQUITY-07: refi-dependent plan.** There's no stated refi plan, so it isn't fired. Bridge debt makes the takeout question unavoidable. → Q-EXIT-02
- **EQUITY-01 / EQUITY-02: deal-by-deal waterfall / clawback.** The promote is 20%, mid-market rather than high, so EQUITY-01 isn't fired. A clawback is unstated: probe it. Also confirm whether the $50M vehicle holds one asset or several. For one asset, "deal-by-deal" matters mainly for any promote paid on interim or refi distributions. → Q-FEE-03
- **EQUITY-03: catch-up rate** unstated. → Q-FEE-03
- **EQUITY-05: cumulative pref** unstated, and material because the implied current yield is below 8%. → Q-FEE-04
- **EQUITY-04:** not fired. An 8% pref is at or above market.
- **GEN-01: GP co-invest** undisclosed. → Q-GP-01
- **GEN-06: affiliate fees** (property management, construction management, loan placement) undisclosed. → Q-FEE-02
- **GEN-18: Sun Belt rent-growth assumption.** The submarket and its supply pipeline aren't stated. → Q-MKT-01
- **GEN-02: regulatory history.** Standard check. → Q-GP-03

**Cluster:** EQUITY-06 + GEN-08 + GEN-07 is the financing-story pattern. The floating-rate bridge debt (GEN-10 / GEN-09 probes) is the mechanism by which it fails.

## 6. Missing Disclosures

Measured against the `01` multifamily value-add essentials and the `02` equity-syndication fee inventory:
1. **Gross or net basis for the 16% IRR / 2.0x.**
2. Purchase price, total capitalization and the sources and uses of the $50M (≈$178.6k of LP equity per unit before any debt).
3. **Debt structure:** loan amount, LTV/LTC, spread and index, maturity, extension options and tests, rate-cap strike, term and expiry, and the takeout or refi plan.
4. Rent roll and **T-12 actuals**.
5. In-place NOI, the renovation budget per unit, and the targeted rent premium and its comps.
6. Exit cap **sensitivity** and a downside case.
7. Distribution schedule and the timing of the first distribution.
8. Waterfall detail: whether the pref is cumulative and compounding, the catch-up rate, the clawback, and whether promote is paid on interim or refi distributions.
9. Fee bases (equity, price or revenue). Loan placement, refinance, admin/IR and property-management fees, and any affiliates.
10. **GP co-invest** amount and terms.
11. Track record: **realized, net-to-LP**, deal by deal, multifamily exits specifically.
12. Sponsor identity, minimum investment, and the metro and submarket.
13. LP liquidity and transfer provisions, capital-call terms, and K-1 timing.

Two ASSUMED calculator inputs are also gaps: the catch-up (100% default used) and the fee bases.

## 7. GP Alignment

- **Co-invest:** not disclosed. Neither the cash amount nor pari-passu terms are known. Alignment is unverified.
- **Track record: unverified.**
  - The "30% IRR" has no realized/unrealized split, no net-to-LP basis and no list of deals or vintages.
  - It is about double the `01` realized value-add band.
  - The Preqin data shows an 8–13-point gap between top- and bottom-quartile managers, so a selectively presented headline says almost nothing.
  - It is also inconsistent with the sponsor's own 16% projection here. Either the prior deals ran on a different basis, or they caught a cap-compression window the sponsor is now underwriting again.
- **Waterfall:** an 8% pref and 20% promote are LP-reasonable on their face. Alignment depends on the unstated parts:
  - With a 100% catch-up, the pref sets *when* the GP gets paid but not the final 80/20 split.
  - With no catch-up, the LP keeps ≈87% of profit.
  - Without a clawback, any promote taken on interim or refi distributions stays with the GP if the sale disappoints.
- **Fees vs performance:** about $4.75M of the $5.25M fee load (acquisition plus asset management, on an equity basis) is paid whatever the exit outcome. The GP's economics are front-loaded relative to an LP return that depends on the sale.
- **Affiliate fees:** undisclosed.

## 8. Questions for the GP

**Must-ask**

| ID | Question (short form) | Bad-answer signal (the dodge) | Fired by |
|---|---|---|---|
| Q-DS-01 | What share of LP IRR is in-place cash flow vs exit, and what's the IRR at a flat exit cap? | Won't decompose it. "Real estate always appreciates." IRR falls below the 8% pref at 5.5% | GEN-08, EQUITY-06 |
| Q-EXIT-01 | Why is the exit cap (5.0%) below the going-in cap (5.5%), and what's the IRR at ≥5.5%? | "Cap rates will compress," with no sensitivity offered | EQUITY-06 |
| Q-DS-02 | Unlevered, in-place return with no cap compression? | "Leverage is just how the deal works." No unlevered view exists | GEN-07 |
| Q-DS-03 | Bear case: flat rents, higher exit cap, no refi? | Single-point pro forma. "We underwrite conservatively," with nothing to show | GEN-13 |
| Q-RISK-02 | Rate-cap strike and expiry vs loan maturity, and the cost to extend at current pricing? | Cap expires before maturity. Extension cost not modeled. "Rates should be lower by then" | GEN-10 |
| Q-RISK-01 | Loan maturity vs the 5-year hold, and the extension or refi plan? | Maturity falls inside the hold. "We'll refinance," with no terms | GEN-09 |
| Q-EXIT-02 | Does capital return depend on a refi or takeout, and what happens if it isn't available? | "The refi market will reopen." No fallback | EQUITY-07 (probe) |
| Q-RISK-03 | T-12, rent roll and complete debt terms? | T-3/T-6 only. "Financials are confidential until you commit" | GEN-15, GEN-12 |
| Q-GP-02 | Restate the 30% as net-to-LP IRR on fully realized, exited deals only? | Project-level or GP-level IRR only. "Most deals are still performing." Can't separate realized from marked | GEN-14, GEN-05 |
| Q-GP-01 | Your cash in this deal, on the same terms as LPs? | "Sweat equity is our investment." Fee waiver offered as co-invest. Token amount on better terms | GEN-01 |
| Q-GP-03 | Any regulatory action, enforcement or investor litigation? | "Nothing material." A search turns up something undisclosed | GEN-02 |
| Q-FEE-01 | Complete fee schedule (with each fee's basis) and the full waterfall? | "Standard market fees." "The PPM has it," without producing it | GEN-16 |
| Q-FEE-02 | Which providers are GP-affiliated (property management, construction management, loan placement), and are their fees benchmarked? | "All arm's-length," without naming providers | GEN-06 |
| Q-FEE-03 | Single asset or multiple? Catch-up rate? Clawback? Is promote paid on interim or refi distributions? | Can't explain the catch-up. "You get paid when we get paid." No clawback | EQUITY-01, EQUITY-02, EQUITY-03 |
| Q-FEE-04 | Is the 8% pref cumulative and compounding? | Non-cumulative. Unpaid pref doesn't carry forward | EQUITY-04, EQUITY-05 |
| Q-DIST-01 | Distribution schedule, and when do distributions start? | "When the deal supports it," with no milestones | GEN-11 |
| Q-MKT-01 | Submarket supply pipeline and absorption behind the rent-raise assumption? | Metro-level "Sun Belt growth" in place of submarket data | GEN-18 (probe) |
| Q-LIQ-01 | My options if I need to exit before year 5? | "A secondary market may develop" | — |

**Nice-to-ask**
- **Q-DIST-02:** capital-call expectations and the penalty for a missed call. Relevant given floating-rate exposure: watch for "calls as needed" with no notice period.
- **Q-GP-04:** team growth vs AUM. Watch for "lean and efficient" offered as the whole answer.
- **Q-LIQ-02:** K-1 delivery history. Watch for a history of extensions.

## 9. Diligence Checklist

- **PPM and operating agreement.** Confirm each fee's basis, the cumulative pref, the catch-up, the clawback, promote on interim or refi distributions, transfer restrictions and capital-call mechanics.
- **Lender term sheet and rate-cap agreement.** Confirm the loan amount, spread, maturity, extension tests, and the cap's strike, term and expiry.
- **Background check** on the sponsor and principals: SEC, FINRA and state actions, and litigation searches.
- **Track-record verification.** Get a deal-by-deal list of realized exits with net-to-LP IRR and multiple, ideally backed by LP distribution statements or K-1s. Make reference calls with LPs from exited deals.
- **Independent sales comps** supporting a 5.0% exit cap in the submarket, and **rent comps** supporting the renovated-unit premium.
- **Third-party appraisal** to check the purchase price and basis per unit against the $178.6k-per-unit equity figure.
- **T-12 and rent roll** checked against bank statements or the lender's underwriting.
- **Sources and uses** reconciling the $50M raise with the purchase price, renovation budget, reserves and fees.

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Why it isn't a Pass on the merits.** The stated structure is mid-market: an 8% pref, a 20% promote and fees in `02` range. No GP-behavior or structural RED is established on terms that no answer could cure. Each RED (EQUITY-06, GEN-08, GEN-07, GEN-14/GEN-05) can be cured or confirmed by a specific GP answer.

**Why it isn't "insufficient disclosure."** The stated caps, hold and return pairing are enough to see the shape of the return. The gaps are specific and can be probed, so they become conditions.

**Biggest swing factor: the exit cap.**
- The pro forma needs a buyer to pay a 5.0% cap on an asset bought at 5.5%.
- Selling at the going-in cap takes the LP from 16% to roughly 9–12% (🔴 leverage).
- At 6.0%, the LP falls to roughly 1–8% and the deal fails the illiquidity hurdle.
- The floating-rate bridge debt is the second swing. If the rate cap expires before the loan matures, or the loan matures inside the hold, the LP could be forced to sell or refinance exactly when the exit cap is least favourable.

**Conditions.** Failing 1, 2 or 4 converts this to a Pass:
1. The sponsor's own sensitivity shows LP net IRR ≥ 8% at a 5.5% exit cap, and shows the 6.0% case (Q-DS-01, Q-EXIT-01, Q-DS-03).
2. The rate cap covers through loan maturity, or its extension is budgeted, and the maturity plus extensions reach past the 5-year hold (Q-RISK-02, Q-RISK-01, Q-EXIT-02).
3. The 16% / 2.0x is confirmed as net to LP, or restated net. The full waterfall (catch-up, clawback, cumulative pref) and each fee's basis are provided (Q-FEE-01, Q-FEE-03, Q-FEE-04).
4. The 30% track record is restated as realized, net-to-LP, deal by deal (Q-GP-02).
5. GP cash co-invest on pari-passu terms is disclosed (Q-GP-01), along with T-12, rent roll and sources and uses (Q-RISK-03), and a distribution schedule (Q-DIST-01).

**Who it suits.** An LP who:
- can lock capital for 5+ years with no liquidity;
- treats this as a concentrated single-asset bet on an exit-cap and floating-rate outcome rather than an income investment;
- sizes it so the bear case (≈1.0–1.4x) is survivable.

**What would have to be true.** The renovation premium shows up in NOI early enough to cover floating-rate debt service. The rate cap holds through the business plan. A buyer in year 5 pays a 5.0% cap, or the deal still clears its pref at 5.5%.
