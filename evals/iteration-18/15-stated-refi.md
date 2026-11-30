# Eval fixture 15
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict: Pursue with conditions.** This is a financing story: the 16% rests on a 50bp exit-cap compression and a year-2 refinance on floating bridge debt, not on in-place operations. Keep going only if the GP shows the return still clears at a flat 5.5% exit cap, with no refinance, net to LP.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations, rent increases) | 🟢 |
| Deal type | Equity syndication (single asset) | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt" (no metro or submarket named) | 🟢 region / submarket not stated |
| Size | 280 units; $50M equity raise (≈$178.6k of equity per unit) | 🟢 |
| Purchase price / total capitalization | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. **Not labeled gross or net to LP.** | 🟢 stated / basis 🔴 unknown |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, cumulative vs non-cumulative, clawback: not stated | 🟢 / gaps |
| Caps | Going-in 5.5%, underwritten exit 5.0% | 🟢 |
| Debt | Floating-rate bridge. Then an agency refinance at stabilization in year 2 that returns 40% of equity (~$20M). Loan amount, LTV, maturity, extensions, rate cap: not stated | 🟢 / gaps |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Basis for each fee not stated | 🟢 / basis gap |
| Track record | "30% IRR track record across prior deals." Not stated as realized or net to LP | 🟢 claim / 🔴 unverified |
| GP co-invest | Not stated | — |

The equity per unit is arithmetic on stated figures. The fields marked Not stated feed §6.

---

## 2. Return Stress-Test

**First, the three headline numbers don't reconcile.** 🟡 If 2.0x comes back over 5 years with all of it at exit, the IRR is ≈14.9%. If 40% of equity ($20M) comes back in year 2 and the rest at year 5, with **zero** operating cash flow, the IRR is already ≈17.6%. Add operating distributions at the `01` value-add cash-on-cash norm (5–8% after stabilization) and 2.0x works out to ≈19–20%. A 16% IRR that includes the year-2 refi implies a multiple near ≈1.8x. So the 16% and the 2.0x are likely on different bases (one gross, one net), or the refi isn't in the base case, or the timing differs from the pitch. Get this cleared up before any other number is relied on (Q-FEE-01, Q-DIST-01).

**Swing assumptions:** (1) exit cap, (2) whether the year-2 agency refi happens on the assumed terms, (3) the renovation rent premium and rent growth.

The scenarios below are an **illustrative reconstruction** 🔴. Leverage isn't disclosed, so I assumed a ~60% exit LTV. The scenarios show the *direction and rough size* of each swing; they do not drive the verdict. Deltas are applied to the sponsor's 16%, which is treated as gross deal IRR (the conservative reading). Net-to-LP figures come from `fee_drag_calculator.py` using the disclosed fees only.

| Case | Assumptions | Deal IRR (approx.) | Net-to-LP IRR | vs VNQ 4.92% + 5-yr hurdle (~300–400bps) |
|---|---|---|---|---|
| Bull = sponsor pro forma | 5.0% exit cap (50bp compression), refi in year 2 returns 40%, renovation premium achieved | 16% | ≈11.4–12.3% (≈16% if the headline is already net) | Clears comfortably (+644 to +739bps; +1108bps if 16% is net) |
| Base = flat cap | Exit at 5.5% = going-in, refi as planned | ≈11.6% 🔴 | ≈8.6% | **Clears (thin)**, +371bps, lower half of the hurdle band |
| Bear = no refi, cap expands | Exit 6.0%, refi unavailable (stays on floating bridge), thinner operating cash | ≈3.3% 🔴 | ≈1.2% | **Fails**, −372bps; trails the liquid comparator outright |
| Intermediate bear | Exit 6.0%, refi as planned | ≈7.3% 🔴 | ≈5.1% | **Thin / fails**, +17bps, below the hurdle |

What the numbers say:
- **The exit cap alone does a lot of the work.** 🟢 The arithmetic on the stated caps (5.5 / 5.0 = 1.10) means the 5.0% exit prices the same NOI **10% higher** than a flat 5.5% exit. With leverage that 10% is magnified at the equity level. In the illustrative reconstruction, moving from 5.0% to 5.5% costs ≈4–4.5 points of IRR 🔴.
- **Net-to-LP is unknown.** 🔴 If the 16% is gross, the disclosed fee stack alone leaves ≈11.4–12.3% net. That sits inside the `01` realized band for value-add multifamily (12–15% blended), not above it. The 16% claim is at the top of the `01` target range (14–18%).
- **The Treasury floor is tighter than VNQ.** 🟢 The 10-yr Treasury is ≈5.18% and the 2-yr ≈4.87% (`05`). The flat-cap base case (≈8.6% net) is only ≈345–375bps over risk-free for a 5-year illiquid, single-asset position. The intermediate bear (≈5.1%) trails the 10-yr Treasury.
- **Dispersion is a further discount.** `05` warns that beating the spread is necessary, not sufficient. One asset is idiosyncratic risk that VNQ's basket doesn't carry.

Flags touched here: `EQUITY-06`, `GEN-07`, `GEN-08`, `EQUITY-07`, `GEN-13`, `GEN-11`, `GEN-09`, `GEN-10`, `GEN-18`. All appear in §5.

---

## 3. Where LP Returns Come From

Breakdown of the 2.0x ($100M back on $50M):

| Source | Approx. $ | Share of distributions | Share of $50M profit | Tag |
|---|---|---|---|---|
| Operating cash flow (5–8% CoC after stabilization per `01`, lower pre-stabilization) | ≈$12–20M | ≈12–20% | ≈25–40% | 🟡 inferred from `01` norm |
| Year-2 refinance (new agency debt returning 40% of equity) | ≈$20M | ≈20% | 0% (it is return of capital funded by new debt, i.e. leverage) | 🟢 |
| Year-5 sale (incl. 50bp cap compression) | ≈$60–68M | ≈60–68% | ≈60–75% | 🟡 |

- **Exit-dependent: yes.** 🟡 Even at the top of the `01` cash-on-cash range, ≥60% of the profit is realized at the year-5 sale. About 80–88% of all dollars returned arrive through capital events (refi plus sale). This fires `GEN-08` (rule 3).
- **Leverage-driven: yes.** 🟢/🟡 `05`'s unlevered overlay puts NCREIF NPI at 5.00% trailing four quarters (residential 5.3% in 2025), almost all of it income. The deal's 5.5% going-in cap is in line with that unlevered, in-place yield. So roughly **10–11 of the 16 points** come from leverage plus assumed appreciation (renovation NOI lift and cap compression). The renovation lift is genuine operational value creation and deserves credit. The 50bp compression is not; it is an assumption about the future market. With the stated refi plan on floating bridge debt, the return depends on the rate path and credit availability as much as on the renovation. This fires `GEN-07` (rule 4).
- **The cluster** `GEN-07` + `GEN-08` + `EQUITY-06` is the `03` "financing story" pattern. `EQUITY-07` (refi-dependence) sits on top of it.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical / aggressive | Read |
|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of price; aggressive >2.5% equity / >2% price | Top of range on equity. **Above the typical range if charged on purchase price**, at the aggressive line |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised; aggressive >2.5% | In range, **but** if it stays on the full $50M after the refi returns $20M, the LP pays $0.75M/yr on $30M still invested, **≈2.5% effective**, which is the aggressive threshold 🟡 |
| Disposition | 1% (basis not stated; `02` norm is % of sale price) | 0.5–1% of sale price; aggressive >1.5% | Top of range. On a levered asset, 1% of sale price is roughly ≈3% of equity 🔴 |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range |
| Catch-up | Not stated | — | Gap (lever behind `EQUITY-03`) |
| Refinance fee | Not stated | 0.5–1% of new loan; aggressive >1.5% | **Gap**: the plan includes a refi, and `02` flags refi-plan fees |
| Loan placement (bridge) | Not stated | 0.5–1.5% of loan | Gap |
| Construction / renovation management | Not stated | 3–5% of hard costs on heavy value-add | Gap: an interior-renovation plan usually carries one |
| Property management (affiliate?) | Not stated | — | Gap (`GEN-06`) |
| Admin / IR | Not stated | 0.1–0.5% of equity | Gap |

**Gross-to-net drag: ≈369 bps/yr on the disclosed terms** (`fee_drag_calculator.py`, 16% gross, 5-yr hold, undisclosed fees and catch-up passed as 0). That is 150bps recurring, 60bps one-time and 159bps promote, leaving ≈12.3% net to LP.
- With a 100% GP catch-up (not disclosed; common): **≈464 bps**, ≈11.4% net. 🔴
- With acquisition charged on price and disposition on sale price (≈5% and ≈3% of equity at an assumed ~2.5–3x price-to-equity): **≈469 bps**, ≈11.3% net. 🔴
- Both together: **≈564 bps**, ≈10.4% net. 🔴 That still clears VNQ plus hurdle, at +544bps.

This is a floor. The refinance, placement, construction-management, property-management and admin fees are all undisclosed and charged at zero in the calculator. Each one is a §6 gap, and the true drag is higher by whatever they turn out to be.

---

## 5. Red Flags

**RED**
- **`EQUITY-06` Aggressive exit cap** 🟢. The deal assumes a 5.0% exit against a 5.5% going-in. That bakes 50bp of unproven compression (≈10% of exit value) into the headline. → Q-EXIT-01
- **`GEN-07` Financing story** 🟡. About 10–11 of the 16 points come from leverage and assumed appreciation against a ≈5% unlevered NPI baseline. The return weakens if rates stay high or agency credit tightens. → Q-DS-02
- **`GEN-08` Exit-dependent IRR** 🟡. At least 60% of profit comes at the year-5 sale, even at the top of the `01` cash-on-cash range. → Q-DS-01
- **`GEN-05` GP-IRR vs LP-IRR divergence** 🟡. The "30% IRR track record" carries no net-to-LP qualifier. It runs about 2x the `01` realized band for value-add multifamily (12–15% net blended), which is consistent with project-level or gross figures. The GP can fix this by restating the record. → Q-GP-02
- **`GEN-14` Unrealized-only track record** 🟢 (absence). No realized exits are cited. Paired with `GEN-05`, this is the `03` RED cluster: so far there is **no validated LP-outcome data**. → Q-GP-02

**YELLOW–RED (treat as RED until answered)**
- **`EQUITY-07` Refi-dependent business plan** 🟢. Returning 40% of equity in year 2 requires an agency refi at stabilization. If that market tightens, as it did in 2022–24, the capital stays trapped on floating bridge debt. → Q-EXIT-02
- **`GEN-15` Missing financials** 🟢 (absence). No rent roll, T-12 or full debt terms. → Q-RISK-03
- **`GEN-16` Partial fee / waterfall disclosure** 🟢. The headline fees are given, but the fee bases, catch-up, refi / placement / construction-management fees and the clawback are not. Drag can't be finalized. → Q-FEE-01
- **`GEN-06` Affiliate fee stacking: probe** 🔴. A renovation-heavy plan typically carries property-management and construction-management fees, and neither is disclosed or shown as unaffiliated. → Q-FEE-02

**YELLOW**
- **`GEN-13` No sensitivity or downside case** 🟢. The pitch gives a single point (16% / 2.0x). → Q-DS-03
- **`GEN-11` Distribution timing undisclosed** 🟢. Only the year-2 refi return is stated. Operating distributions and when they start are not. → Q-DIST-01
- **`GEN-18` Rent-growth assumption, submarket unnamed** 🔴. "Raise rents" in an unnamed Sun Belt submarket can't be tested against supply and absorption. → Q-MKT-01

**Probed, not fired. These are stated-term gaps where the trigger needs a fact the pitch withheld.**
- **`GEN-10` Rate cap expiry.** Floating bridge debt is stated, but no rate cap or expiry date is. This is the 2022–24 failure mode: the cap expires before the refi, debt service jumps and distributions stop. → Q-RISK-02 (must-ask)
- **`GEN-09` Debt maturity inside the hold.** The hold is 5 years; the bridge maturity and extensions are not stated. A typical bridge term isn't this loan's maturity, so this stays a probe. → Q-RISK-01
- **`EQUITY-01` / `EQUITY-02` American waterfall / clawback.** Deal-by-deal is stated, but the promote (20%) is not high by `02`, so `EQUITY-01` doesn't fire. On a single asset the specific risk is **whether the year-2 refi distribution is treated as return of capital or pays promote early**, and whether any promote paid then is clawed back if the sale disappoints. → Q-FEE-03
- **`EQUITY-03` Catch-up rate** not stated; **`EQUITY-05` cumulative pref** not stated. → Q-FEE-03, Q-FEE-04
- **`GEN-01` GP co-invest** not stated. → Q-GP-01
- **`GEN-02` Regulatory / litigation history** not stated. → Q-GP-03

**Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` is a **financing story**. With `EQUITY-07` and the unanswered `GEN-10` / `GEN-09` on top, all three return drivers (exit cap, refi, floating rate) are bets on the capital markets rather than on the property.

---

## 6. Missing Disclosures

Against the `01` value-add multifamily essentials and the `02` equity-syndication fee inventory:

- **Rent roll and T-12 actuals** (`01` essential), plus the current vs post-renovation rent premium and the renovation budget per unit.
- **Pro forma exit-cap sensitivity** (`01` essential). Only the single 5.0% point is given.
- **Debt structure and maturity** (`01` essential): bridge loan amount, LTV/LTC, spread and index, maturity, extension options and their tests, **rate cap strike, term and expiry**, and the replacement cost of the cap.
- **Refi assumptions** (`01` essential): assumed agency rate, DSCR / debt-yield constraint, proceeds sizing behind the 40% return, and the fallback if the refi isn't available.
- **GP track record on prior multifamily *exits*** (`01` essential): realized deals only, net to LP.
- **Whether 16% / 2.0x is gross or net to LP**, and why the two figures don't reconcile with a 40% year-2 return.
- **Fee bases** (acquisition on equity or price; asset management on equity raised or invested capital after the refi; disposition on sale price).
- **Undisclosed fee categories** (`02`): refinance fee, loan placement fee, construction/renovation management, property management (affiliate?), admin/IR.
- **Waterfall detail:** catch-up rate, cumulative or not, simple or compounding, clawback, and how refi proceeds flow through the waterfall.
- **Distribution schedule:** when operating distributions start and at what level.
- **GP co-invest**, **sponsor identity**, **market/submarket**, **purchase price**, **minimum investment**.
- **Liquidity terms:** transfer and secondary options during the 5-year lock-up.

Note the order of operations: the debt maturity, refi and rate-cap items are probed by `GEN-09`, `EQUITY-07` and `GEN-10` and are conditions, not grounds for a disclosure-based Pass. The stated terms carry the core return story (caps, plan, waterfall, fees) well enough to screen on the merits.

---

## 7. GP Alignment

- **Co-invest:** not stated 🔴. Unknown whether the GP has cash in the deal or invests pari passu. `GEN-01` stays open until answered.
- **Track record:** "30% IRR across prior deals" is **unverified** 🔴. It isn't stated as realized, net to LP or limited to multifamily exits. A number that size, against a 12–15% realized norm, reads as project-level, gross, or concentrated in a cap-compression vintage (`GEN-05`, `GEN-14`). Treat it as **no track record** until restated.
- **Waterfall alignment:** 8% pref and 20% promote are market (`02`). A deal-by-deal structure on a single asset is less of a concern than across a portfolio. The live alignment question is the **year-2 refi**: if refi proceeds can trigger promote before LPs get their full capital and pref back, the GP gets paid on the financing event before the business plan is proven.
- **Fee-driven incentives:** the 2% acquisition fee pays on closing, the 1% disposition fee pays on sale, and 1.5% asset management runs throughout, possibly on the full $50M even after 40% is returned. If affiliates manage the property and renovation, the GP earns several fee layers regardless of the LP's result (`GEN-06`, unconfirmed).

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal | Flag |
|---|---|---|---|
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" Add: is 16% / 2.0x gross or net to LP, and why doesn't 2.0x with 40% back in year 2 produce more than 16%? | "Standard market fees"; partial list; "the PPM has it" without producing it; can't reconcile the IRR and the multiple | GEN-16 |
| Q-DS-01 | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; "real estate always appreciates"; the IRR falls below the 8% pref at a flat 5.5% cap | GEN-08, EQUITY-06 |
| Q-EXIT-01 | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; the IRR breaks at 5.5%; no sensitivity offered | EQUITY-06 |
| Q-DS-02 | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | Treats the levered IRR as the only figure; no unlevered view; "leverage is just how the deal works" | GEN-07 |
| Q-DS-03 | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case still shows a gain | GEN-13 |
| Q-EXIT-02 | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return requires the refi; no fallback; "the agency market will be there" | EQUITY-07 |
| Q-RISK-01 | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Bridge matures inside the hold with extension tests the plan may miss; "we'll refinance" with no terms | GEN-09 |
| Q-RISK-02 | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before the refi or maturity; extension cost not modeled; "rates should be lower by then" | GEN-10 |
| Q-RISK-03 | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "confidential until you commit" | GEN-12, GEN-15 |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked | GEN-05, GEN-14 |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest as a fee waiver; a token amount on better terms | GEN-01 |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search turns up something undisclosed | GEN-02 |
| Q-FEE-03 | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Add: does the year-2 refi distribution count as return of capital, or can it pay promote? | Can't explain the catch-up; promote paid on refi proceeds with no clawback; "you get paid when we get paid" | EQUITY-01, EQUITY-02 |
| Q-FEE-04 | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Non-cumulative; unpaid pref doesn't carry forward | EQUITY-04, EQUITY-05 |
| Q-FEE-02 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Add: is asset management charged on equity raised after the refi returns 40%? | "All arm's-length" without naming providers; affiliate property or construction management fees undisclosed | GEN-06 |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Sun Belt or metro optimism in place of submarket data; "rents always go up here"; supply pipeline not acknowledged | GEN-18 |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no operating-distribution timing beyond the refi | GEN-11 |
| Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate" | — |

**Nice-to-ask**

| # | Question | Bad-answer signal | Flag |
|---|---|---|---|
| Q-GP-04 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager | GEN-04 |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" Relevant here because a failed refi or rate-cap repricing is the classic trigger for a capital call | "Calls as needed" with no notice period; punitive dilution buried in the docs | — |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist

- **PPM and operating agreement:** confirm the fee bases, catch-up, pref mechanics, clawback, how refi proceeds flow through the waterfall, and any additional fee lines (refinance, placement, construction management, admin).
- **Sponsor background:** SEC/FINRA/state actions, litigation and court-record search on the principals (`GEN-02`); identify the sponsor entity.
- **Track-record verification:** deal-level realized exits with LP distribution statements, or a third-party verified net-to-LP record for prior multifamily exits.
- **Lender verification:** the bridge loan term sheet (maturity, extensions, extension tests, rate cap strike and expiry, required cap replacement reserves) and any agency pre-screen or indicative refi terms.
- **Appraisal and comps:** as-is value and cap-rate comps supporting 5.5% going in; sale comps for the submarket over the cycle to test the 5.0% exit.
- **Rent comps:** renovated vs classic unit rents in the named submarket to verify the renovation premium; third-party submarket supply and absorption data.
- **Financials:** T-12 and current rent roll (occupancy, concessions, delinquency) checked against the pro forma's starting point.
- **Insurance and tax:** confirm the pro forma's property tax reassessment and insurance assumptions against current quotes. These are typical Sun Belt operating-expense swing lines and a §2 sensitivity input.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** No RED in `03`'s GP-behavior or Structural sections stands on stated terms the GP can't cure. `GEN-05` and `GEN-14` can be fixed by restating the record; the 8% pref and 20% promote are market. The core return story is disclosed well enough to screen, so this is a merits verdict, not a disclosure Pass. On the merits the deal is a **financing story** (`GEN-07` + `GEN-08` + `EQUITY-06`, with `EQUITY-07` on top). The 16% depends on a 50bp exit-cap compression the market has to supply, and on a year-2 agency refinance off floating bridge debt whose rate cap and maturity aren't disclosed (`GEN-10`, `GEN-09` probes). On the disclosed fees alone, a 16% gross becomes ≈12.3% net (≈369bps drag, a floor). That clears VNQ plus the 5-year illiquidity hurdle at the sponsor's assumptions. In the illustrative flat-cap case it clears only thinly (≈8.6% net, +371bps), and with cap expansion or a failed refi it falls below the comparator and the Treasury floor 🔴. The sponsor's "30% IRR" record is unverified and doesn't bear on the decision until it is restated.

**Biggest swing factor:** the **exit cap**. At a flat 5.5% the ≈10% exit-price uplift disappears. The **refi** is a close second, because it controls whether 40% of capital comes back in year 2 or stays exposed to floating-rate debt service.

**Conditions to proceed (all must be met):**
1. Written confirmation of whether 16% / 2.0x is gross or net to LP, with the two figures reconciled to the year-2 refi.
2. A sponsor sensitivity showing net-to-LP IRR at a **5.5% or higher exit cap and no refinance** that still clears the 8% pref and stays above VNQ plus the ~300–400bps hurdle.
3. Full bridge-debt terms: maturity at or beyond the hold (or extensions whose tests the plan meets without the refi), and a rate cap covering the period to the refi or maturity with its replacement cost budgeted.
4. Waterfall terms showing refi proceeds are treated as return of capital (no promote before LPs get their capital and pref back), plus the catch-up rate and a cumulative pref.
5. A realized, net-to-LP track record on prior multifamily exits.
6. The complete fee schedule, including fee bases and any refinance, construction-management or affiliate fees, with total drag recomputed.
7. Meaningful GP co-invest in cash, pari passu.

**Who it suits:** an LP who wants value-add multifamily exposure, can lock up capital for 5+ years with no secondary exit, and can absorb a capital call or an extended hold if the refi slips. The LP should also be comfortable that a real part of the upside is a rate and cap-rate bet, not property operations. **What would have to be true:** the renovation premium is real at the submarket level, the deal clears the hurdle without cap compression, and the debt can run past year 5 without a forced refi into a closed market. If the GP can't show condition 2, the stated return relies on the 5.0% exit and the refi, and the answer becomes **Pass**.
