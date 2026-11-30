# Eval fixture 01
*Iteration-12 run 3, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 d303930f7049 (LF).*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pass as presented — insufficient disclosure.** The fee stack and waterfall are market-standard. The return story is not: it rests on a stated 50 bps of exit-cap compression and undisclosed floating-rate bridge debt, and most of the essential multifamily disclosures needed to underwrite either one are missing. Re-screen once the items in Section 10 arrive.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated in the deal or taken from a reference, 🟡 inferred, 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt" (a region; metro and submarket not stated) |
| Units | 280 🟢 |
| Equity raise | $50M 🟢 (≈ $179k of equity per unit 🟢 arithmetic) |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 (inside the 5–7 yr category norm, `01`) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Whether this is gross (deal-level) or net to LP is not stated** |
| Business plan | Renovate interiors, raise rents 🟢 |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up, clawback, and whether the pref is cumulative or compounding: Not stated |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. LTV/LTC, spread, index, rate cap, maturity, extensions: Not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. The basis of each fee (equity, price, or revenue): Not stated |
| Purchase price / basis | Not stated |
| GP co-invest | Not stated |
| Track record | "30% IRR across prior deals" 🟢 as a claim; whether realized and whether net to LP: Not stated |
| Distribution schedule | Not stated |

Against the `01` baseline 🟢: 16% sits inside the 12–18% value-add target range but above the 12–15% net that realized deals cluster around. 2.0x is the top of the 1.5–2.0x target multiple range.

---

## 2. Return Stress-Test

**Swing assumptions:** (1) the **exit cap** (`01` calls it "the single biggest swing in most pro formas"), (2) **rent lift / interim cash flow** from the renovation, and (3) the **financing**: floating-rate cost, rate-cap coverage, and whether the plan needs a refinance. Leverage is not disclosed, so I modeled the exit-cap effect on equity at three illustrative ratios of exit value to LP equity, k = 1.5x / 2.5x / 3.5x 🔴. The deal's actual leverage sets which column applies. The scenarios illustrate the risk; they don't decide the verdict.

The interim cash-flow profile is backed out of the sponsor's own figures 🟡: hitting 2.0x and 16% together implies about 5.35% of equity distributed per year, with about 1.73x returned at exit.

| Scenario | Assumptions | Multiple / IRR, headline basis (k = 1.5 / 2.5 / 3.5) | Net-to-LP IRR if headline is **gross** (k = 1.5 / 2.5 / 3.5) |
|---|---|---|---|
| Bull | Exit cap 4.75%, distributions as projected | 2.08x / 2.13x / 2.18x; 16.9% / 17.5% / 18.1% | 12.2% / 12.7% / 13.2% |
| Base (sponsor) | Exit cap 5.0% | 2.00x; 16.0% | 11.4% |
| Flat cap | Exit cap 5.5% (= going-in) | 1.86x / 1.77x / 1.68x; 14.3% / 13.1% / 11.9% | 9.9% / 8.8% / 7.8% |
| Bear | Exit cap 6.0% (going-in +50 bps), interim distributions 25% below plan (rent lift underdelivers, no refi) | 1.68x / 1.52x / 1.35x; 11.7% / 9.3% / 6.6% | 7.6% / 5.6% / 4.5% |

Net figures come from `scripts/fee_drag_calculator.py` using the disclosed fee stack (see Section 4).

**Against the benchmark** (`scripts/benchmark_comparator.py`, multifamily-value-add vs VNQ at 4.92% 10-yr; the 5-year lock-up needs a premium of about 300–400 bps, so net-to-LP must reach roughly 7.9–8.9%):

| Net-to-LP IRR | Premium over VNQ | Read |
|---|---|---|
| 16.0% (if the headline is already net) | +1108 bps | Clears comfortably |
| 11.4% (base, headline is gross) | +644 bps | Clears comfortably (+618 bps over the 5.18% 10-yr Treasury, the tighter floor per `05`) |
| 9.9% / 8.8% / 7.8% (flat cap) | +496 / +392 / +289 bps | Clears / clears (thin) / thin-fails |
| 7.6% / 5.6% / 4.5% (bear) | +271 / +66 / −42 bps | Thin-fails / thin-fails / **fails outright, and trails the 5.18% 10-yr Treasury** |
| 11.7% / 9.3% / 6.6% (bear, if the headline is net) | +678 / +438 / +168 bps | Clears / clears / thin-fails |

**Read:** on the sponsor's base case the deal clears the lock-up premium on either basis. If the exit cap merely matches the going-in cap, the margin shrinks to about the hurdle at moderate-to-high leverage. In the bear case it fails if the headline is gross. Whether the LP is paid for the lock-up therefore depends on **(a) whether 16% is gross or net** and **(b) the exit cap**, scaled by **(c) undisclosed leverage**. Clearing is necessary, not sufficient. This is a single asset, so it carries concentration risk that VNQ's basket diversifies away. Private RE dispersion is also wide (`05`/Preqin: core IQR about 8.4 points, opportunistic about 13 points), which argues for demanding the upper end of the premium band.

---

## 3. Where LP Returns Come From

- **Cash flow vs exit 🟡.** On an even-distribution reading of the sponsor's 2.0x / 16%, interim distributions return about 0.27x of equity over five years. That is about 5.35% a year, inside `01`'s 5–8% stabilized cash-on-cash. The remaining 0.73x of the 1.0x profit comes from the sale. **About 73% of projected profit is exit-driven**, above the 60% line (`GEN-08`). Renovation years usually distribute less than stabilized years, so the true exit share is likely higher.
- **Cap-rate compression 🟢 arithmetic.** The 5.0% exit cap prices the same NOI 10% higher than the 5.5% going-in cap would. Put the other way, a flat cap cuts the pro forma exit price by 9.1%. That alone accounts for **about 1.7 / 2.9 / 4.1 points of the 16% IRR** at k = 1.5 / 2.5 / 3.5 🔴 (leverage-dependent).
- **Leverage vs operations 🟡.** Per the `05` unlevered overlay, institutional private real estate earned 5.00% unlevered over the four quarters to Q2 2026, almost all of it income. Residential earned 5.3% in 2025. The deal's 5.5% going-in cap is its in-place unlevered yield 🟢. So roughly **10.5–11 points of the 16% come from somewhere other than in-place income**: renovation-driven NOI growth, multiplied by floating-rate bridge leverage, plus the stated cap compression. The operational share (how much rents rise on renovated units) cannot be separated from the financing share, because neither the rent premium nor the leverage is disclosed.
- **Conclusion.** The return is more than 60% exit-driven (`GEN-08`), it includes stated cap compression (`EQUITY-06`), and it sits on undisclosed floating leverage. That is the `GEN-07` + `GEN-08` + `EQUITY-06` **financing-story cluster**. It is named here as **likely, pending `Q-DS-02`**: the renovation thesis is real, and an unlevered return built on documented rent premiums could move this toward an asset story.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm (equity syndication) | Read | Annual drag (calculator) |
|---|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of price; aggressive above 2.5% of equity or above 2% of price | Top of range if on equity (≈ $1.0M); **at the aggressive threshold if on price** | 40 bps |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised | In range (≈ $750k/yr, ≈ $3.75M over the hold, if on equity raised) | 150 bps |
| Disposition | 1%, basis not stated | 0.5–1% of **sale price**; aggressive above 1.5% | Top of range. Charged on sale price on a levered asset, it costs more equity than the calculator's equity-basis input shows | 20 bps |
| Promote | 20% over 8% pref, American | 15–30% over 6–10% pref | Mid-market | 254 bps (100% catch-up, assumed) / 159 bps (no catch-up) |
| Loan placement | Not stated | 0.5–1.5% of loan, usual on debt-financed deals | Gap (0 entered) | 0 |
| Refinance | Not stated | 0.5–1% of new loan | Gap (0 entered) | 0 |
| Construction management | Not stated | 3–5% of hard costs on heavy value-add | Gap, relevant to an interior-renovation plan | 0 |
| IR / admin | Not stated | 0.1–0.5% of equity | Gap (0 entered) | 0 |
| Property management / affiliates | Not stated | Disclosure and benchmarking test (`GEN-06`) | Gap | — |

**Total gross-to-net drag: about 464 bps a year** 🟡. That takes a 16.00% gross IRR to 11.36% net to LP if the headline is gross: 150 bps recurring, 60 bps one-time, 254 bps promote. The range runs from **369 bps** (no GP catch-up, net 12.31%) to **604 bps** (illustrative 🔴: acquisition fee on price and disposition fee on sale price at roughly 3x and 4x equity, net 9.96%).

Inputs: the catch-up was entered at 100% because it is **not disclosed**. That is an ASSUMED input and is listed in Section 6. Every fee not disclosed was entered as 0, so 464 bps is a **floor** on the drag from whatever fees are not yet disclosed.

The listed fees are each within `02` norms. The finding is what's missing: fee bases, catch-up, and four customary fee categories. Until those arrive, the drag can only be bounded, not pinned down.

---

## 5. Red Flags

**RED**

- **`EQUITY-06` Aggressive exit cap 🟢.** The exit cap (5.0%) is below the going-in cap (5.5%). The 50 bps of compression is built into the headline, worth about 1.7–4.1 IRR points depending on leverage. Exposure: a flat-cap exit cuts the exit price 9.1%, and the hit lands on equity because the debt doesn't shrink. → `Q-EXIT-01`
- **`GEN-08` Exit-dependent IRR 🟡.** About 73% of projected profit comes from the sale on the sponsor's own 2.0x / 16% figures. Exposure: the return is a bet on the sale price in year 5, not on income received during the hold. → `Q-DS-01`
- **`GEN-07` Financing story 🟡 (likely; confirm via the unlevered return).** 16% levered compares with about 5.0–5.5% unlevered in-place (NPI / going-in cap). The gap comes from cap compression plus floating bridge leverage, and the operating return can't be separated out. Exposure: the return depends on rates, the debt market at exit, and the exit cap. → `Q-DS-02`
  - **Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` together are the financing-story pattern.
- **`GEN-14` Unrealized-only track record 🟢.** "30% IRR across prior deals" cites no realized, exited deals. Exposure: the sponsor has not shown it can exit and return capital. → `Q-GP-02`
- **`GEN-05` GP-IRR vs LP-IRR divergence 🟡.** The 30% is not stated as net to LP. It is about double `01`'s 12–15% realized net range for the category, which fits a project-level or GP-level figure. Exposure: the LP's realized result on those deals could be far lower. → `Q-GP-02`
  - **Cluster:** `GEN-05` + `GEN-14` together are a RED cluster. The track record gives no validated LP-outcome data.

**YELLOW–RED**

- **`GEN-15` Missing financials 🟢.** No rent roll, no T-12, and no complete debt terms. Exposure: the rent-lift thesis and the debt-service burden cannot be underwritten. This subsumes `GEN-12` (whether T-12 or only T-3/T-6 exists is unknown). → `Q-RISK-03`
- **`GEN-16` Fee / waterfall disclosure (partial) 🟢.** The headline stack is disclosed. The catch-up, clawback, pref mechanics, fee bases, and the loan-placement, construction-management, admin, and affiliate fees are not. Exposure: the drag is bounded at 369–604+ bps instead of pinned down. → `Q-FEE-01`

**YELLOW**

- **`GEN-11` No distribution schedule 🟢.** An IRR is quoted with no distribution timing. Exposure: on a value-add plan, renovation-period distributions may be thin and the return back-loaded to exit. → `Q-DIST-01`
- **`GEN-13` No sensitivity or downside case 🟢.** It's a single-point pro forma. Section 2 shows the bear case can fail the liquid hurdle. → `Q-DS-03`
- **`GEN-17` Essential category disclosure absent 🟢.** Three `01` value-add essentials are absent: exit-cap sensitivity, refi assumptions, and realized prior multifamily exits. This largely overlaps `GEN-13`, `GEN-15`, and `GEN-14`. → `Q-DS-03`, `Q-EXIT-02`, `Q-GP-02`

**Probed, not fired.** Each needs a 🔴 assumption to fire, so each is a must-ask:

- **`GEN-10` Rate-cap expiry.** The debt is floating-rate bridge, but no cap terms are stated. This is the specific 2022–24 failure mode: the cap expires, rates stay high, the refi market freezes, and debt service consumes distributions. It is the **highest-priority probe** in this deal. → `Q-RISK-02`
- **`GEN-09` Maturity inside the hold.** Bridge debt and a 5-year hold are stated, but the maturity is not. Bridge debt's usual term is not this loan's maturity. → `Q-RISK-01`
- **`EQUITY-07` Refi dependence.** No refinance plan is stated. → `Q-EXIT-02`
- **`EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall / no clawback.** The waterfall is American, but a 20% promote is mid-market, not high. On a single asset, deal-by-deal and whole-of-fund largely converge. What remains is whether promote is paid on interim or refinance distributions before capital is returned, and whether any clawback exists. → `Q-FEE-03`
- **`EQUITY-03` 100% catch-up.** The catch-up rate is not stated. It was modeled at 100%, which is worth about 95 bps of the drag. → `Q-FEE-03`
- **`EQUITY-05` Non-cumulative pref.** Not stated. → `Q-FEE-04`
- **`EQUITY-04` Low pref.** Not fired: 8% is at or above the 6% line.
- **`GEN-01` Co-invest.** Not stated. → `Q-GP-01`
- **`GEN-02` Regulatory history.** Not stated. → `Q-GP-03`
- **`GEN-06` Affiliate fee stacking.** Property and construction management are not disclosed, and a renovation plan makes an affiliated construction manager plausible. → `Q-FEE-02`
- **`GEN-18` Rent growth in a slowing submarket.** The business plan is rent growth, and the submarket is not identified. → `Q-MKT-01`

**Not applicable:** `PREF-01`, `GEN-19`, `HML-01`–`05`, `CREDIT-01`–`02`. No directives addressed to the analyst appear in the deal material.

---

## 6. Missing Disclosures

Per `01`, the essential disclosures for value-add multifamily:
- Rent roll
- T-12 actuals, not trailing-3 or trailing-6
- Exit-cap sensitivity. The cap is given; the sensitivity is not.
- Debt structure and maturity: LTV/LTC, loan amount, index and spread, rate-cap strike, term, expiry and provider, maturity, and extension options with their tests
- Refi assumptions, if any
- Track record on **prior multifamily exits**, realized and net to LP

Fee stack and waterfall, per `02`:
- Basis of each fee:
  - Acquisition: equity or purchase price
  - Asset management: equity raised, invested capital, or revenue
  - Disposition: sale price
- GP catch-up rate. **ASSUMED at 100% in the drag calculation.**
- Clawback, and whether promote is paid on interim or refinance proceeds
- Whether the pref is cumulative, and whether it is simple or compounding
- Loan placement and refinance fees
- Construction-management fee
- IR/admin/K-1 fee
- Property manager identity, and any GP-affiliated providers with their rates

Deal-level:
- **Whether 16% / 2.0x is gross or net to LP**
- Sponsor identity
- Metro and submarket
- Minimum investment
- Purchase price and price per unit, to reconcile with the ≈ $179k of equity per unit
- Renovation budget and targeted rent premium
- Projected distribution schedule
- Capital-call provisions
- GP co-investment (amount, cash or fee waiver, pari passu or not)
- Liquidity or transfer options before exit

---

## 7. GP Alignment

- **Co-invest:** Not stated 🔴. Whether the GP has cash at risk on LP terms is unknown. → `Q-GP-01`
- **Track record:** **Unverified.** The "30% IRR across prior deals" claim names no realized exits (`GEN-14`) and no net-to-LP basis (`GEN-05`). It is about double the category's realized range, so treat it as a marketing figure until it is restated as realized, net-to-LP, deal by deal, losers included.
- **Waterfall alignment:** 8% pref / 20% promote is mid-market 🟢. The undisclosed catch-up is the swing: it moves the GP's share of profit from about 12.7% (no catch-up) to a full 20% (100% catch-up) 🟡 calculator. If promote is paid on interim or refinance distributions with no clawback, the GP could bank promote before LP capital is returned.
- **Affiliate fees:** Unknown. The fee schedule lists only GP-level fees. Property-management and construction-management relationships are undisclosed. → `Q-FEE-02`
- **Fee-based GP income on the disclosed stack:** about $1.0M at close plus about $750k a year 🟡 (if both fees are on equity), all of it paid regardless of LP outcome. That is not unusual, but without co-invest it is the GP's main assured economics.

---

## 8. Questions for the GP

**Must-ask**

1. **`Q-RISK-02`** (`GEN-10`): When does the rate cap expire relative to debt maturity, and what does it cost to extend at current pricing?
   - *Bad answer:* the cap expires before maturity; the extension cost isn't modeled; "rates should be lower by then."
2. **`Q-RISK-01`** (`GEN-09`): When does the debt mature relative to the 5-year hold, and what is the refinance or extension plan?
   - *Bad answer:* maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut.
3. **`Q-EXIT-02`** (`EQUITY-07`): Does the plan depend on a refinance, and what happens to distributions if it isn't available on the assumed terms?
   - *Bad answer:* distributions or capital return require a refi at lower rates; no fallback; "the refi market will reopen."
4. **`Q-EXIT-01`** (`EQUITY-06`): Why is the exit cap below the 5.5% going-in cap, and what is the IRR at an exit cap of 5.5% or higher?
   - *Bad answer:* "cap rates will compress"; the IRR breaks at a flat cap; no sensitivity offered.
5. **`Q-DS-01`** (`GEN-08`, `EQUITY-06`): What share of projected LP IRR comes from in-place cash flow versus the exit, and what is the IRR at a flat exit cap?
   - *Bad answer:* won't break the IRR down; "real estate always appreciates"; the IRR falls below the 8% pref at a flat cap.
6. **`Q-DS-02`** (`GEN-07`): With leverage and cap-rate compression stripped out, what is the unlevered return, and how much of it comes from documented renovation rent premiums?
   - *Bad answer:* the levered IRR is the only figure; no unlevered view exists; "leverage is just how the deal works."
7. **`Q-DS-03`** (`GEN-13`, `GEN-17`): What is the return in a bear case with flat rents, a higher exit cap, and no refinance?
   - *Bad answer:* a single-point pro forma; "we underwrite conservatively" with nothing to show; a "bear case" that is still a gain.
8. **`Q-GP-02`** (`GEN-05`, `GEN-14`): Restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only, listed deal by deal.
   - *Bad answer:* only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized.
9. **`Q-GP-01`** (`GEN-01`): How much of your own cash is in this deal, on the same terms as LPs?
   - *Bad answer:* "our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms.
10. **`Q-GP-03`** (`GEN-02`): Have you or your principals faced any regulatory action, enforcement, or investor litigation?
    - *Bad answer:* "nothing material"; blames the LP or the regulator; a search turns up something they didn't disclose.
11. **`Q-FEE-01`** (`GEN-16`): Provide the complete fee schedule, with the basis of each fee, and the full distribution waterfall. Also confirm whether 16% / 2.0x is gross or net to LP.
    - *Bad answer:* "standard market fees"; a partial list; "the PPM has it" without producing it.
12. **`Q-FEE-03`** (`EQUITY-01`, `EQUITY-02`, `EQUITY-03`): Is promote paid on interim or refinance distributions before capital is returned? Is there a clawback, and how is it secured? What is the catch-up rate?
    - *Bad answer:* no clawback alongside early promote; can't explain the catch-up; "you get paid when we get paid."
13. **`Q-FEE-04`** (`EQUITY-04`, `EQUITY-05`): Is the 8% pref cumulative, and is it simple or compounding?
    - *Bad answer:* non-cumulative; unpaid pref does not carry forward.
14. **`Q-FEE-02`** (`GEN-06`): Which service providers (property manager, construction manager, loan broker) are GP-affiliated, what do they charge, and are their rates benchmarked against third parties?
    - *Bad answer:* "all arm's-length" without naming providers; affiliate fees undisclosed; no benchmark.
15. **`Q-RISK-03`** (`GEN-15`, `GEN-12`): Provide the T-12 actuals, the current rent roll, and complete debt terms, including LTV/LTC and loan amount.
    - *Bad answer:* T-3/T-6 only; rent roll withheld; "confidential until you commit."
16. **`Q-MKT-01`** (`GEN-18`): Which submarket is this, and what supply-pipeline and absorption data support the post-renovation rent assumption?
    - *Bad answer:* Sun Belt or metro-level optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged.
17. **`Q-DIST-01`** (`GEN-11`): What is the projected distribution schedule, and at what milestones does LP capital start coming back?
    - *Bad answer:* "we'll distribute when the deal supports it"; no milestones.
18. **`Q-LIQ-01`**: What are my options if I need to exit before year 5?
    - *Bad answer:* "a secondary market may develop"; "we'll try to accommodate." An honest "there is none" is a good answer.

**Nice-to-ask**

- **`Q-DIST-02`**: When are capital calls expected, and what happens if one is missed?
  - *Bad answer:* "calls as needed"; punitive dilution buried in the documents. This matters more than usual here, because a rate-cap extension or debt-service shortfall on floating bridge debt is a common capital-call trigger.
- **`Q-LIQ-02`**: When are K-1s delivered, and have they historically arrived before the filing deadline?
  - *Bad answer:* "as soon as we can"; a history of extensions.
- **`Q-GP-04`**: How have headcount and asset-management capacity grown alongside AUM?
  - *Bad answer:* AUM multiplied while the team stayed flat. `GEN-04` has not fired, so this stays nice-to-ask.

**Not applicable:** `Q-RISK-04`–`06` (debt funds only), `Q-MKT-02` (variable-class assets only).

---

## 9. Diligence Checklist

Third-party verification still needed:

- [ ] **PPM and operating agreement.** Confirm the waterfall definitions (catch-up, clawback, whether promote is paid on interim or refinance proceeds, whether the pref is cumulative), the basis of each fee, and any fees not in the summary.
- [ ] **Loan documents / lender term sheet.** Confirm LTV/LTC, index and spread, maturity, extension tests, rate-cap strike, expiry and provider, and the cap-replacement escrow, directly with the lender if possible.
- [ ] **Sponsor background.** SEC/FINRA/state regulatory search, litigation search, and checks on the principals (`GEN-02`).
- [ ] **Track-record verification.** Realized distribution statements or K-1s from prior deals, plus references from LPs in exited deals, to test the 30% claim (`GEN-05`/`GEN-14`).
- [ ] **Appraisal / valuation.** An independent as-is value against the purchase price; an independent view of the exit-cap assumption.
- [ ] **Rent comps.** Renovated-unit rent comps in the actual submarket, to test the rent premium the plan depends on (`GEN-18`).
- [ ] **Financials.** T-12 and rent roll, reconciled against each other (`GEN-15`).
- [ ] **Affiliate relationships.** Identify and benchmark any GP-affiliated property, construction, or brokerage providers (`GEN-06`).
- [ ] **Subscription documents.** Liquidity and transfer restrictions, capital-call and dilution provisions.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** This is not a merits Pass. The disclosed terms are reasonable: an 8% pref and 20% promote are mid-market, and each listed fee is within `02` norms. On the sponsor's own base case, the deal clears VNQ plus the 5-year lock-up premium (+644 bps if the headline is gross, +1108 bps if net).

The trouble is that the core return story can't be underwritten from what is here. Of `01`'s six essential value-add disclosures, only the exit cap is provided, and it comes without sensitivity. Rent roll, T-12, debt structure and maturity, refi assumptions, and a realized exit record are all absent. On floating-rate bridge debt, the missing rate-cap and maturity terms are exactly the 2022–24 failure point, and they can't be screened.

What *is* disclosed already points the wrong way:
- A stated 50 bps of exit-cap compression (`EQUITY-06`)
- About 73% of profit coming from the sale (`GEN-08`)
- An unlevered baseline of about 5–5.5% under a 16% levered headline (`GEN-07`)

Together that is the financing-story cluster. The sponsor's "30% IRR track record" is unverified on both counts that matter, realized and net to LP (`GEN-05` + `GEN-14`).

**Biggest swing factor:** the **exit cap, magnified by undisclosed leverage**. At a flat 5.5% cap, the IRR drops 1.7–4.1 points. At 6.0% with soft rents, net to LP can fall below both VNQ plus the premium and the 5.18% 10-yr Treasury, if the headline is gross. The second swing is **whether 16% is gross or net**, which by itself moves net to LP between about 11.4% and 16%.

**Who it could suit (after re-screen):** an accredited LP who:
- can leave capital locked up for at least 5 years with no liquidity,
- accepts single-asset, Sun Belt rent-growth risk and floating-rate exposure, and
- is comfortable with a return earned mostly at exit.

**What would have to be true to move to "Pursue with conditions":**
1. At a 5.5% exit cap (equal to going-in), net to LP stays at or above about 9%, so VNQ 4.92% plus the upper ~400 bps hurdle still clears. Ideally the deal still clears the 8% pref.
2. The rate cap covers the loan through maturity, or its extension is budgeted, and the maturity falls at or beyond the 5-year hold (or extensions don't depend on a refinance).
3. The unlevered return shows renovation rent premiums, backed by T-12, rent roll, and submarket comps, carrying a meaningful share of the IRR rather than cap compression.
4. The track record is restated as realized, net-to-LP, deal by deal.
5. The GP has cash co-invested on LP terms. The catch-up and clawback are disclosed, and any promote on interim distributions sits behind a return of capital.
6. The full fee bases and affiliate fees are disclosed, so the drag can be pinned near the ~464 bps estimate rather than the ~604 bps illustrative case.

**Re-screen list:**
- Gross or net confirmation of 16% / 2.0x
- Complete debt terms: LTV/LTC, spread, maturity, extensions, rate-cap strike, expiry and extension cost
- IRR sensitivity at 5.5% and 6.0% exit caps, plus a bear case
- Unlevered return
- T-12 and rent roll
- Renovation budget and rent premium with submarket comps
- Distribution schedule
- Realized, net-to-LP track record
- GP co-invest
- Full waterfall (catch-up, clawback, pref mechanics) and fee bases
- Affiliate providers and their fees
- Sponsor identity, for the background check
