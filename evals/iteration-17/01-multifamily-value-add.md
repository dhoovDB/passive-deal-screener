# Eval fixture 01
*Iteration-17 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF).*

**Verdict: Pursue with conditions.** The terms are in market range, but this is a financing story. The 16% IRR rests on an exit cap 50bps below the going-in cap (EQUITY-06) and on floating-rate bridge debt with no disclosed rate cap or maturity. Pursue only if the GP shows the deal still clears the 8% pref, net to LP, at a flat 5.5% exit cap.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated or from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt" only. Metro and submarket not stated |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 (bottom of the 5–7 yr value-add norm, `01`) |
| Raise | $50M equity, 280 units (≈ $179k of equity per unit 🟢 arithmetic) |
| Purchase price / capital stack | Not stated |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP not stated** |
| Business plan | Interior renovations, rent increases 🟢 |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up, clawback, and cumulative/compounding treatment not stated |
| Caps | Going-in 5.5%, exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. Amount, LTV/LTC, spread, maturity, extensions, rate cap: not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. The base for each fee is not stated |
| Sponsor track record | "30% IRR across prior deals" 🟢 as stated. Basis and realization status not stated |

## 2. Return Stress-Test

**Swing assumptions:** (1) the exit cap (5.0% underwritten vs 5.5% going-in), (2) achieved rent premiums on renovated units, (3) the floating-rate debt path: rate-cap expiry, maturity, and extension cost.

**The unadjusted arithmetic (🟢):**
- A 5.0% exit cap prices the same NOI 10% higher than a 5.5% cap (5.5 / 5.0 = 1.10). Valued at a flat 5.5% instead, the sale price is **9.1% below** the pro forma. At 6.0%, it is **16.7% below**.
- Equity absorbs that hit with leverage: equity proceeds fall by (sale-price change) ÷ (1 − exit LTV). Leverage is not disclosed, so the illustrative LTVs below are 🔴.
- A 2.0x multiple over 5 years with a single exit payout is a 14.9% IRR. The quoted 16% therefore implies some interim distributions, but no schedule was provided (GEN-11).

| Case | Exit cap | Other swings | Sale price vs pro forma | Equity proceeds hit at 50% / 60% / 70% exit LTV 🔴 | Illustrative net to LP |
|---|---|---|---|---|---|
| **Bull (sponsor case)** | 5.0% | Rent premiums achieved; debt resolves as planned | — | — | **16% if the quote is net.** 11.4–12.3% if 16% is gross (script) |
| **Base (flat exit)** | 5.5% | Rents on plan | −9.1% 🟢 | −18% / −23% / −30% | At an illustrative 12% gross 🔴: **7.9–9.0% net** |
| **Bear** | 6.0% | Rent premiums lag; rate-cap extension or higher coupon cuts cash flow | −16.7% 🟢 | −33% / −42% / −56% | At an illustrative 8% gross 🔴: **4.9–5.7% net** |

Net figures come from `fee_drag_calculator.py` with the stated fees, a 5-yr hold, an 8% pref and a 20% carry. The range runs from a 100% catch-up to no catch-up, because the catch-up is undisclosed. The gross inputs for the base and bear cases are placeholders, because the deal provides no sensitivity (GEN-13). They show how the fee stack handles a shortfall. They do not forecast this asset.

**Against the public comparator** (`benchmark_comparator.py`, multifamily-equity → VNQ at 4.92% 10yr; the 5-yr lock-up sets an illiquidity hurdle of ~300–400bps):

| Net to LP | Premium over VNQ | Read |
|---|---|---|
| 16.0% (stated, if net) | ≈1108bps | Clears comfortably |
| 12.3% / 11.4% (16% gross, no / full catch-up) | ≈739 / 644bps | Clears comfortably |
| 9.0% / 7.9% (base, flat exit) | ≈404 / 297bps | Borderline: at or below the hurdle |
| 5.7% / 4.9% (bear) | ≈78 / −6bps | **Fails.** Trails VNQ outright at the low end |

- **Treasury floor (🟢, `05`):** the 10yr Treasury is at 5.18%, above VNQ's trailing 4.92%. The bear case's 4.9–5.7% net is roughly at or below a risk-free bond for a 5-year illiquid, single-asset position.
- **Dispersion (🟢, `05`/Preqin note):** the median value-add fund returned 12.4% net, with a 12.2-point interquartile range. A 16% net projection sits above the median, and the bottom quartile is a common outcome.
- **The deal versus its own pro forma:** the sponsor case clears the bar easily. The question is whether it still clears once the cap-compression assumption is removed. A flat exit puts it at the edge of the illiquidity hurdle.

## 3. Where LP Returns Come From

- **Exit-dependent (GEN-08, 🟡):** 2.0x means $1 of profit per $1 invested. The `01` norm for value-add cash-on-cash is 5–8% *after stabilization*. Even 8% in every year of a 5-year hold, with no renovation ramp, totals 0.40x, which caps the cash-flow share at 40% of profit. With a renovation ramp, the realistic cash-flow share is lower. **At least 60% of the projected profit, and likely 65–80%, comes from the sale.** That meets the GEN-08 threshold.
- **Cap-rate compression (EQUITY-06, 🟢):** some of that exit value comes from assuming buyers pay a 5.0% cap rather than the 5.5% paid at entry, about 10% of exit value at the same NOI. That compression is an assumption about the market, not value the operator creates.
- **Leverage (GEN-07, 🟡):** the unlevered overlay (`05`, NCREIF NPI) is 5.00% trailing four quarters, nearly all income, and residential returned 5.3% in 2025. The 5.5% going-in cap is in line with that unlevered, in-place baseline. So **roughly 10–11 of the 16 points come from leverage plus assumed appreciation**: cap compression and rent growth.
- **Possible negative leverage at entry (🟡):** the 3-month bill is at 4.24% (`05`). A floating coupon needs only ~126bps of spread over that short-rate level to cost more than the 5.5% going-in yield. If it does, the debt reduces in-place cash flow to equity, and the return depends even more on the exit. The loan's spread is not disclosed, so this is a must-ask, not a finding.
- **Cluster:** GEN-07 + GEN-08 + EQUITY-06 all fire. Per `03`, this is a **financing story**: the return depends on the rate path, debt availability, and exit pricing more than on operations. The rent plan adds operating upside, but the headline IRR does not survive without the exit assumptions.

## 4. Fee Stack Summary

| Fee | Stated | `02` norm (equity syndication) | Read |
|---|---|---|---|
| Acquisition | 2% (base not stated) | 1–2% of equity, or 0.5–1.5% of purchase price; aggressive >2.5% of equity or >2% of price | Top of the range on an equity base. At the aggressive line if charged on purchase price 🟡 |
| Asset management | 1.5%/yr (base not stated) | 1–2% of equity raised, annual | In range. On $50M raised: ≈ $750k/yr, ≈ $3.75M over 5 yrs 🟡 (equity-raised base assumed) |
| Disposition | 1% (base not stated) | 0.5–1% of sale price | Top of the range. On a levered deal, 1% of sale price is a multiple of 1% of equity 🟡 |
| Promote | 20% over an 8% pref | 15–30% over a 6–10% pref | In range |
| Catch-up | Not stated | 50/80/100% common; 100% is a YELLOW (EQUITY-03) | Unknown. Brackets the drag below |
| Loan placement (bridge debt) | Not stated | 0.5–1.5% of loan amount | Commonly charged on debt-financed deals. Absence is a gap, not a zero |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity, or $1–3k/LP | Gap |
| Construction management (renovation plan) | Not stated | 3–5% of hard costs on heavy value-add | Gap. Possible affiliate fee (GEN-06) |
| Property management | Not stated | — | Gap. Possible affiliate fee (GEN-06) |

**Gross-to-net drag: ≈464bps/yr** (16% gross → 11.36% net, assuming a 100% catch-up). The no-catch-up bracket is 369bps/yr (→ 12.31% net). Breakdown at the 464bps figure: recurring fees 150bps, one-time fees 60bps (3% ÷ 5 yrs), promote 254bps (`fee_drag_calculator.py`).

**This is a floor, not a full count.** Admin, loan placement, construction management and property management fees were passed as 0 because they are undisclosed. Every fee was also treated as a percent of equity. If acquisition is on purchase price and disposition on sale price, the one-time drag rises roughly in proportion to leverage (🔴, leverage not disclosed). The short 5-year hold amplifies one-time fees: the same 3% would cost ~43bps/yr over 7 years and costs 60bps/yr over 5.

**If the 16% is already net**, the property must produce roughly 20–21% gross to deliver it (script: 20% gross → 14.9–15.7% net). That is a demanding gross target, and the GP should state which figure is quoted.

## 5. Red Flags

**RED**
- **EQUITY-06: exit cap below going-in (🟢).** 5.0% exit vs 5.5% entry builds ~10% of exit value from assumed cap compression into the headline IRR. LP exposure: at a flat cap, the sale price is 9.1% lower, and the equity hit is roughly 2–3× that at typical leverage. → Q-EXIT-01, Q-DS-01.
- **GEN-08: exit-dependent IRR (🟡).** At least 60%, likely 65–80%, of profit comes from the sale (§3). LP exposure: the return depends on selling into the market at year 5, not on income. → Q-DS-01.
- **GEN-07: financing story (🟡, grounded in the `05` unlevered overlay).** About 10–11 of the 16 points come from leverage and assumed appreciation over a ~5% unlevered baseline, financed with floating bridge debt. LP exposure: rising rates or frozen credit hit both the coupon and the exit value. → Q-DS-02.
- *Cluster: EQUITY-06 + GEN-08 + GEN-07 = financing story (`03`).*

**YELLOW**
- **GEN-11: no distribution schedule (🟢 absent).** 16% / 2.0x over 5 yrs implies some interim cash, but its timing is not shown. LP exposure: the return may be concentrated at exit, the J-curve risk. → Q-DIST-01.
- **GEN-13: no sensitivity or downside case (🟢 absent).** The pro forma has one point estimate, with no exit-cap or rent sensitivity. → Q-DS-03.
- **GEN-15 (YELLOW–RED) / GEN-17: essential multifamily disclosures absent (🟢 absent).** No rent roll, T-12, debt terms, exit-cap sensitivity, or record of prior multifamily exits (`01`). LP exposure: the renovation premium and in-place NOI cannot be checked. → Q-RISK-03 (GEN-17's items also route to Q-EXIT-01 and Q-GP-02).
- **GEN-16 (YELLOW–RED, partial): waterfall and fee detail incomplete (🟢 absent).** Headline fees are given, but the catch-up, clawback, pref treatment, fee bases, and loan-placement and affiliate fees are not. Net-to-LP can only be bracketed (§4). → Q-FEE-01.

**Open: probed, not fired (a 🔴 term is needed to decide)**
- **GEN-10: rate cap expiry (RED if confirmed).** Floating-rate debt is stated, and the rate cap's existence, strike and expiry are not. A cap expiring before maturity is the 2022–24 failure pattern. → Q-RISK-02.
- **GEN-09: debt maturity inside the hold (RED if confirmed).** The hold is 5 years, and the loan's maturity and extensions are not stated. Bridge debt's usual term is not this loan's term. → Q-RISK-01.
- **EQUITY-07: refi-dependent plan.** Not fired, because no refi plan is stated. Probe whether the plan relies on a refinance to take out the bridge loan or return capital. → Q-EXIT-02.
- **GEN-05 / GEN-14: track record unverified (RED if confirmed).** "30% IRR across prior deals" gives no net-to-LP or realized basis. It is roughly double the 12–15% realized value-add range in `01` and well above the 12.4% Preqin median (🟢 reference). That gap suggests project-level IRR, unrealized marks, or a cap-compression vintage (🟡). Under rule 5 it is unverified until restated. → Q-GP-02.
- **EQUITY-01 / EQUITY-02: deal-by-deal waterfall, clawback.** EQUITY-01 is not fired: the 20% promote is mid-range, and on a single asset the American structure matters mainly if promote is paid on interim or refi distributions before capital is returned. Clawback is undisclosed. → Q-FEE-03.
- **EQUITY-03: catch-up rate.** Undisclosed. It moves the drag by ~95bps/yr (§4). → Q-FEE-03.
- **EQUITY-05: pref cumulative / compounding.** Undisclosed. → Q-FEE-04.
- **GEN-06: affiliate fees.** The renovation plan implies construction-management and property-management roles, and whether they are affiliated is unknown. → Q-FEE-02.
- **GEN-01: GP co-invest.** Not stated. → Q-GP-01.
- **GEN-18: rent growth in a Sun Belt submarket.** The rent-growth assumption and submarket are not given, so oversupply cannot be checked. → Q-MKT-01.

## 6. Missing Disclosures

Measured against `01` (multifamily value-add essentials) and `02` (equity-syndication fee inventory):

1. **Gross vs net basis of the 16% IRR / 2.0x.** This drives every comparison above.
2. **Sponsor identity, metro and submarket, minimum investment.**
3. **Purchase price and capital stack:** loan amount, LTV/LTC, index and spread, maturity, extension options and tests, rate-cap strike, term and expiry, interest-rate reserve. ($179k of equity per unit makes price and leverage essential to interpret.)
4. **Rent roll and T-12 actuals** (not T-3/T-6).
5. **Underwritten renovation rent premium and rent-growth assumption,** with submarket supply and absorption support.
6. **Exit-cap sensitivity** and any downside case.
7. **Projected distribution schedule** by year.
8. **Refinance assumptions,** if the bridge loan is to be taken out before sale.
9. **Full waterfall:** catch-up rate, clawback, pref cumulative/compounding, and whether promote is paid on interim distributions.
10. **Fee bases** (equity vs price) and the missing fee lines: loan placement, admin/IR, construction management, property management, and any affiliate roles.
11. **GP co-investment,** with amount and terms.
12. **Track record** as realized, net-to-LP IRR per exited deal, including any losers and prior multifamily exits.
13. **Capital-call provisions and LP transfer/liquidity terms.**

Assumed inputs in this screen (each is a gap above): illustrative exit LTVs (§2), illustrative gross IRRs for the base and bear cases (§2), the catch-up bracket and fee bases (§4), and 0 for undisclosed fees (§4).

## 7. GP Alignment

- **Co-invest:** not stated. Cash alignment is unverified. (GEN-01 open.)
- **Track record:** "30% IRR across prior deals" is **unverified**. It has no net-to-LP basis, no realized/unrealized split, no deal count, and no multifamily exit record (GEN-05, GEN-14 open). In a strategy with a 12.2-point interquartile range, a single headline IRR says little about LP outcomes.
- **Waterfall alignment:** an 8% pref with a 20% promote is in market range, and 20% over 8% is LP-reasonable *if* the pref is cumulative and the catch-up is not 100%. On one asset, the American structure is mostly a timing question. The protection that matters is whether promote can be paid on interim or refi cash before LP capital is returned, and whether a clawback covers that.
- **Fees independent of outcome:** about $3.75M of asset-management fees over 5 years (🟡), plus acquisition and disposition fees. The GP earns these whether or not the 5.0% exit cap materializes. Affiliate roles on renovation and property management are undisclosed (GEN-06 open).

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | Why (flag) |
|---|---|---|---|
| Q-EXIT-01 | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress"; the IRR breaks at a flat 5.5%; no sensitivity offered | EQUITY-06 |
| Q-DS-01 | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Can't decompose the IRR; "real estate always appreciates"; IRR falls below the 8% pref at a flat cap | GEN-08, EQUITY-06 |
| Q-DS-02 | Strip out leverage and cap compression: what is the unlevered, in-place return? | No unlevered view exists; "leverage is just how the deal works" | GEN-07 |
| Q-DS-03 | What is the return under a bear case: flat rents, higher exit cap, no refinance? | A single-point pro forma; "we underwrite conservatively" with nothing to show | GEN-13 |
| Q-RISK-02 | Is there a rate cap? When does it expire relative to debt maturity, and what does extending it cost at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | GEN-10 |
| Q-RISK-01 | When does the bridge loan mature relative to the 5-year hold, and what are the extension terms or refi plan? | Maturity falls inside the hold; "we'll refinance" with no terms | GEN-09 |
| Q-EXIT-02 | Does the plan depend on refinancing the bridge loan, and what happens to distributions if the refi isn't available on the assumed terms? | Capital return requires a refi at lower rates; "the refi market will reopen" | EQUITY-07 |
| Q-RISK-03 | Can you provide T-12 actuals, the current rent roll, and complete debt terms, including spread and LTV? | T-3/T-6 only; "confidential until you commit" | GEN-15, GEN-12 |
| Q-FEE-01 | Can you provide the complete fee schedule, including the base for each fee, and the full waterfall? Also: is the 16% / 2.0x gross or net to LP? | "Standard market fees"; "the PPM has it" without producing it; can't say whether the IRR is net | GEN-16 |
| Q-FEE-03 | The waterfall is deal-by-deal: is there a clawback, what is the catch-up rate, and is promote paid on interim or refi distributions before capital is returned? | Can't explain the catch-up; no clawback with promote on interim cash; "you get paid when we get paid" | EQUITY-01, EQUITY-02, EQUITY-03 |
| Q-FEE-04 | Is the 8% pref cumulative, and does unpaid pref carry forward and compound? | Non-cumulative; vague on carry-forward | EQUITY-05 |
| Q-FEE-02 | Are the property manager, the renovation contractor or CM, or the loan broker GP-affiliated? What do they charge, and is that benchmarked? | "All arm's-length" without naming providers; no benchmark | GEN-06 |
| Q-GP-02 | Can you restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only, including multifamily exits? | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked | GEN-05, GEN-14 |
| Q-GP-01 | How much of your own capital is in this deal, on the same terms as LPs? | "Sweat equity"; a fee waiver presented as co-invest; a token amount on better terms | GEN-01 |
| Q-GP-03 | Have you or your principals faced any regulatory action, enforcement, or investor litigation? | "Nothing material"; a search turns up something not disclosed | GEN-02 |
| Q-MKT-01 | What submarket supply pipeline and absorption data support the rent-growth and renovation-premium assumptions? | Metro-level "Sun Belt growth" in place of submarket data; no supply pipeline acknowledged | GEN-18 |
| Q-DIST-01 | What is the projected distribution schedule, and when does LP capital start coming back? | "We'll distribute when the deal supports it"; an IRR with no timing | GEN-11 |
| Q-LIQ-01 | What are my options if I need to exit before year 5? | "A secondary market may develop"; vague promises of liquidity | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-DIST-02 | Can capital calls occur (e.g., for rate-cap replacement or a loan paydown), and what is the penalty for a missed call? | "Calls as needed" with no notice period; punitive dilution buried in the docs. *(Effectively must-ask given the floating debt.)* |
| Q-GP-04 | How has headcount grown alongside AUM? | AUM multiplied while the team stayed flat |
| Q-LIQ-02 | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; a history of extensions |

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, clawback, pref treatment, promote on interim cash), the fee bases, and every affiliate fee.
- [ ] **Loan documents / term sheet:** maturity, extension conditions (DSCR/debt-yield tests), rate-cap agreement (strike, notional, expiry), interest-rate and capex reserves, recourse/guaranty.
- [ ] **Lender reference:** confirm the sponsor's standing and whether any prior loans needed modifications or rescue capital.
- [ ] **Background and regulatory check** on the sponsor and principals: SEC/FINRA/state records and litigation search.
- [ ] **Track-record verification:** realized deal list with net-to-LP returns, cross-checked against LP references from exited deals, including at least one deal that underperformed.
- [ ] **Rent and sales comps:** independent submarket rent comps for renovated units, plus recent sale cap rates, to test both the rent premium and the 5.0% exit cap.
- [ ] **Appraisal or third-party valuation** at acquisition vs the purchase price.
- [ ] **Sponsor's model:** rerun at a 5.5% and a 6.0% exit cap, and with the floating rate at the forward curve plus the cap-replacement cost.
- [ ] **Fund-of-funds / feeder check:** if accessed through a platform or feeder, verify the wrapper's own fees (`02`: +50–150bps/yr).

## 10. Verdict

**Pursue with conditions**

*Screening output only, not investment advice.*

**Reasoning.** The headline terms are not the problem. An 8% pref and 20% promote, and acquisition, asset-management and disposition fees each at the top of normal, are all within `02` norms. The structural REDs that force a Pass on the merits did not fire. The core return story is identifiable from what was disclosed, so this is not an insufficient-disclosure Pass. The problem is *where the 16% comes from*:
- It assumes cap compression from 5.5% to 5.0% (EQUITY-06).
- At least 60% of profit arrives at exit (GEN-08).
- About 10–11 points sit above a ~5% unlevered baseline, carried by floating bridge debt (GEN-07).

That is a financing story. At 16% gross, after a ≥464bps/yr fee and promote drag, the LP nets ~11.4%, still well clear of VNQ plus the illiquidity hurdle. Remove the cap compression and the illustrative net falls to 7.9–9.0%, at the edge of the 300–400bps hurdle. In the bear case it falls to 4.9–5.7%, at or below VNQ and the 10yr Treasury.

**Biggest swing factor:** the exit cap, compounded by the undisclosed floating-rate debt terms (GEN-10, GEN-09 open).

**Conditions to proceed (each must be met in writing):**
1. The GP confirms whether 16% / 2.0x is net to LP, and provides a sensitivity showing the LP still earns at least the 8% pref, net, at a 5.5% exit cap (Q-FEE-01, Q-EXIT-01, Q-DS-01).
2. The debt package shows a rate cap that runs to maturity, or a funded extension cost, and a maturity plus extensions that cover the 5-year hold without a forced refi (Q-RISK-02, Q-RISK-01, Q-EXIT-02).
3. The track record is restated as realized, net-to-LP IRR on exited deals, including multifamily exits (Q-GP-02).
4. The full waterfall shows a cumulative pref and a catch-up below 100% or a clawback, and no promote on interim or refi cash before capital is returned (Q-FEE-03, Q-FEE-04).
5. The GP discloses co-invest and all affiliate fees, and the full fee stack keeps total drag near the ~464bps/yr estimated here (Q-GP-01, Q-FEE-02).

**Who it suits:** an LP who can lock capital for 5+ years with no liquidity, has reserves for a possible capital call, and sizes this as a small position knowing the outcome is a bet on the year-5 exit. It does not suit an LP who needs current income, since cash flow is back-loaded and possibly diluted by the debt, or one who would be forced to sell early.

**What would have to be true:** renovated-unit rent premiums show up in the T-12 and submarket comps, short-term rates do not stay high long enough to outlast the rate cap, and the sale market at year 5 prices the asset at or below a 5.5% cap. If any of those fails, the LP's realistic outcome moves from "clears the hurdle" to "trails a Treasury."
