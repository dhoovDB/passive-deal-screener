# Eval fixture 01
*Iteration-18 run 2, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict: Pursue with conditions.** The fees and waterfall are in market range, but the stated terms describe a financing story. The 16% IRR rests on a 50 bps exit-cap compression (5.5% in, 5.0% out) and floating-rate bridge debt with no disclosed rate cap. At a flat exit cap, the illustrative net to LP falls to about the 8% pref.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations, rent increases) | 🟢 |
| Deal type | Equity syndication, single asset (280 units) | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt". The metro and submarket are not stated | 🟢 / gap |
| Minimum investment | Not stated | — |
| Hold | 5 years (the low end of the `01` 5–7 yr norm) | 🟢 |
| Equity raise | $50M, about $178.6k of equity per unit (arithmetic) | 🟢 |
| Purchase price / basis / loan amount | Not stated | — |
| Claimed return | 16% IRR / 2.0x equity multiple. **Gross or net to LP is not stated** | 🟢 / 🔴 basis |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, cumulative/compounding, and clawback not stated | 🟢 / gap |
| Caps | Going-in 5.5%, exit 5.0% | 🟢 |
| Debt | Bridge, floating rate. LTV/LTC, spread, maturity, extensions and rate cap not stated | 🟢 / gap |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Fee bases not stated | 🟢 / gap |
| Track record | "30% IRR across prior deals". Basis, realized vs unrealized, and deal count not stated | 🔴 unverified |

Against `01` (multifamily value-add): the target net IRR range is 14–18% and realized results cluster at 12–15% net. The equity-multiple range is 1.5–2.0x. The 16% / 2.0x claim sits inside the target band and at the top of the multiple range 🟢. The 30% track-record figure is about double the realized band 🟢.

A consistency check on the claim 🟢: a 2.0x multiple over 5 years with all cash returned at exit is a 14.9% IRR. Reaching 16% requires meaningful cash back before exit. The distribution schedule that reconciles the two numbers has not been given (see §3 and `GEN-11`).

## 2. Return Stress-Test

The 2–3 swing assumptions are **(1) the exit cap**, the biggest swing in a `01` value-add pro forma, **(2) the post-renovation NOI/rent lift**, and **(3) the floating-rate debt cost through the hold**, which depends on the rate cap.

The leverage, distribution shape and debt terms are undisclosed, so the scenario IRRs below come from an **illustrative model with assumed inputs 🔴**. Use them for direction only; no flag or verdict rests on them. The inputs are 65% loan-to-cost, interest-only, $2M/yr of interim distributions and no sale costs. Calibrated to the stated 5.0% exit and 2.0x, the model reproduces about a 15.7% IRR, close to the sponsor's 16%. Net-to-LP comes from `scripts/fee_drag_calculator.py` (5-yr hold, 8% pref, 20% carry, stated fees, undisclosed fees passed as 0). The range shows a 0% vs 100% catch-up, because the catch-up is undisclosed. The benchmark comes from `scripts/benchmark_comparator.py` (VNQ 4.92% 10yr; 5-yr lock-up hurdle about 300–400 bps).

| Case | Swing assumptions | Deal IRR (illustrative 🔴) | Est. net to LP | vs VNQ + illiquidity hurdle |
|---|---|---|---|---|
| Bull | Exit cap 4.75%, NOI as underwritten | ~17.9% | ~13.0–13.9% | Clears comfortably (≈900 bps at 13.9%) |
| Base (sponsor) | Exit cap 5.0%, as underwritten | 16% stated | **11.4–12.3% if the 16% is gross**; 16% if it is already net | Clears comfortably (644–1108 bps) |
| Flat exit cap | Exit cap 5.5% = going-in | ~11.4% | **~7.4–8.5%**, at or just under the 8% pref | **Thin / fails** (246–355 bps vs a 300–400 bps hurdle) |
| Bear | Exit cap 6.0%, NOI 5% below plan | ~4.7% | **~2.6%**, below the pref, no promote earned | **Fails**. Trails VNQ outright (−232 bps) |

**Read:**
- **The headline clears; the flat-cap case does not** 🟡. Under the sponsor's own exit assumption the deal clears the VNQ + illiquidity bar on either reading of the 16%. Take away only the cap-rate compression and the illustrative net lands at roughly the pref and inside or below the hurdle band. A clean pass on the base case turns into a coin-flip on one assumption.
- **The Treasury floor is tight** 🟢. Per `05`, the 10yr Treasury (5.18%) currently out-yields VNQ's trailing 10yr. The flat-cap net of ~7.4–8.5% is only about 220–330 bps over a risk-free bond. That is the return for an illiquid, single-asset, levered position.
- **The basis of the 16% is unknown** 🔴. If the 16% is gross, the LP's base case is about 11.4–12.3% net, near the bottom of the `01` realized band. If it is net, the deal is underwriting a gross return of roughly 20%, which puts even more weight on the exit. Ask for the net-to-LP figure either way (skepticism rule 2).
- **Dispersion** 🟢: per the `05` Preqin note, value-added private RE showed a 12.2-point interquartile range of net IRR, so beating the spread is necessary, not sufficient.

## 3. Where LP Returns Come From

- **The unlevered baseline is about 5%** 🟢. Per `05`, the NCREIF NPI returned 5.00% over the trailing four quarters, almost all of it income (Q2 2026: 1.17% income, 0.12% appreciation), and residential returned 5.3% in 2025. The 5.5% going-in cap is roughly the in-place unlevered yield 🟡. So about **10.5–11 points of the 16% come from leverage, renovation-driven NOI growth and cap compression**, not in-place operations.
- **The deal assumes cap-rate compression** 🟢. Exiting at 5.0% on the same NOI prices the asset 10% higher than at the 5.5% entry cap (5.5 ÷ 5.0). In the illustrative model, compression alone is worth about 4.3 IRR points of the ~15.7% (🔴, model-dependent).
- **The rate backdrop works against the compression** 🟢. The underwritten 5.0% exit cap is *below* the current 10yr Treasury (5.18%, `05`), and the 5.5% entry is only about 32 bps above it. The pro forma assumes buyers in year 5 will accept a cap rate below today's risk-free yield. The curve also moved up 50–70 bps between the June and September 2026 snapshots (`05` data), which raises the floating-rate debt cost during the hold.
- **The leverage is floating and undisclosed** 🟡. Bridge debt amplifies both the renovation upside and any exit-value miss. Rate-cap protection is the only thing between a rate rise and LP distributions, and its terms are not disclosed. Using the 3-month T-bill (4.24%) as a rough proxy for the short-rate index, any spread above about 126 bps puts the loan coupon above the 5.5% going-in cap. The loan would then be negatively levered on in-place NOI from day one 🟡.
- **Exit share is likely above 60% but cannot be computed** 🟡. With no distribution schedule, the `GEN-08` >60% test cannot be run on stated facts. A bridge-financed renovation usually distributes little in the early years, and in the illustrative model 80% of profit comes from the sale 🔴. The 16%-vs-14.9% check in §1 shows that *some* interim cash is assumed, so the split is a must-ask (`Q-DS-01`, `Q-DIST-01`), not a computed finding.

**Conclusion:** on the stated terms, this is the **financing-story cluster** (`EQUITY-06` 🟢 + `GEN-07` 🟡 + `GEN-08` 🟡). The renovation plan is real operating value-add, but the stated return depends on it *plus* a lower exit cap *plus* uncapped-or-unknown floating debt. The GP has to show that the deal still works at a flat exit cap.

## 4. Fee Stack Summary

**Total gross-to-net drag: ≈369 bps/yr** (`fee_drag_calculator.py`: 16% gross → 12.31% net, 5-yr hold; the undisclosed catch-up and undisclosed fees are passed as 0). **A 100% GP catch-up would raise this to ≈464 bps/yr (11.36% net).** The catch-up is undisclosed, so the true figure is somewhere in that range, and **369 bps is a floor**.

| Fee | Stated | `02` norm | Read | Drag (bps/yr) |
|---|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of price. Aggressive above 2.5% of equity / 2% of price | Top of the equity range. **If charged on purchase price, it is above the typical price range and at the aggressive line** | 40 |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised, annual | Mid-range. Charged on equity raised or on invested capital? | 150 |
| Disposition | 1%, basis not stated | 0.5–1% of sale price | Top of the range. Check it is not doubled with the broker commission | 20 |
| Promote | 20% over 8% pref, American | 15–30% over a 6–10% pref | In range | 159 (no catch-up) / 254 (100% catch-up) |
| Loan placement | **Not stated** | 0.5–1.5% of loan (debt-financed deals) | Usually present with bridge debt | 0 (undisclosed) |
| Construction management | **Not stated** | 3–5% of hard costs (heavy value-add) | Common with an interior-renovation plan | 0 (undisclosed) |
| Investor relations / admin | **Not stated** | 0.1–0.5% of equity, or $1–3k per LP | — | 0 (undisclosed) |
| Property management (affiliate?) | **Not stated** | — (`GEN-06`) | — | 0 (undisclosed) |
| Refinance fee | Not stated; no refi plan stated | 0.5–1% of new loan | Ask whether a refi is planned | 0 |

**Basis caveat 🔴:** the calculator treats every fee as a percent of LP equity. If the acquisition fee is on purchase price and the disposition fee is on sale price, their dollar cost scales with the asset-to-equity ratio. At the illustrative exit, 1% of sale price is about 3.7% of equity rather than 1%. The fee bases are a §6 gap.

**Fixed GP fees paid regardless of outcome** (arithmetic, equity basis 🔴): acquisition $1.0M + asset management $750k/yr × 5 = $3.75M + disposition $0.5M ≈ **$5.25M, about 10.5% of LP equity**, before any promote. In the bear case the GP still collects about $5.25M while the LP nets about 2.6%.

## 5. Red Flags

**RED**
- **`EQUITY-06`: exit cap below going-in cap** 🟢. The 5.0% exit vs 5.5% entry builds a 10% exit-value uplift into the headline IRR from compression the market has not delivered. The exit cap is also below the current 10yr Treasury. LP exposure: at a flat cap, the illustrative net drops to about the pref (§2). → `Q-EXIT-01`, `Q-DS-01`
- **`GEN-07`: financing story** 🟡. The 16% levered IRR sits on a ~5% unlevered NPI baseline, with the gap filled by floating bridge leverage and cap compression rather than in-place cash flow. LP exposure: the return breaks if rates stay high or exit pricing does not compress. → `Q-DS-02`
- **`GEN-08`: exit-dependent IRR (likely; not computable)** 🟡. A bridge-financed renovation with a 5-year sale exit, plus an IRR quoted with no distribution schedule. LP exposure: the return is mostly a bet on the year-5 sale price. → `Q-DS-01`, `Q-DIST-01`
- **Cluster:** `EQUITY-06` + `GEN-07` + `GEN-08` is the financing-story pattern `03` says the verdict should name. It does.

**RED severity, unverified: these fire on a bad answer**
- **`GEN-05`: GP-IRR vs LP-IRR divergence** and **`GEN-14`: unrealized-only track record** 🔴. The "30% IRR across prior deals" figure states no basis (project-level, GP-level or net-to-LP), no realized/unrealized split and no deal count. It is about double the `01` realized value-add band of 12–15% net. That is the presentation pattern `GEN-05` describes, but the GP can cure it by restating, so it is not a stated-terms Pass. LP exposure: until restated, the sponsor has **no validated track record**. If the restatement shows only marks, or only project-level IRR, the pair becomes a RED cluster. → `Q-GP-02`

**YELLOW–RED** (treat as RED until answered)
- **`GEN-15`: missing financials** 🟢. No rent roll, no T-12 and no full debt terms (leverage, spread, maturity, cap). The renovation rent premium cannot be underwritten from what was provided. → `Q-RISK-03`

**YELLOW**
- **`GEN-11`: IRR with no distribution schedule** 🟢. The 16% / 2.0x pair implies some interim cash (see §1), but when it arrives, and whether bridge debt service eats it during renovation, is not stated. → `Q-DIST-01`
- **`GEN-13`: no sensitivity or downside case** 🟢. A single-point pro forma, with no exit-cap sensitivity (an `01` essential). → `Q-DS-03`
- **`GEN-17`: essential category disclosure absent** 🟢. `01` lists the GP's record on **prior multifamily exits** and the exit cap with sensitivity as essentials. Neither is provided. → `Q-GP-02`, `Q-DS-03`

**Probed, not fired.** The stated terms do not trigger these; a bad answer would.
- `GEN-10` rate-cap expiry. Floating bridge debt with no cap terms stated. The specific failure mode is a cap that expires before the loan matures or before the year-5 sale, so debt service resets to the uncapped floating rate while renovations are still lifting NOI. That is the 2022–24 capital-call pattern in `03`. → `Q-RISK-02` (must-ask)
- `GEN-09` maturity inside the hold, and `EQUITY-07` refi dependence. A 5-year hold is stated but the loan maturity is not. A bridge loan's *usual* term is not this loan's maturity, and no refi plan is stated, so neither flag fires. → `Q-RISK-01`, `Q-EXIT-02`
- `EQUITY-01` American waterfall with high promote. 20% is within the 15–30% norm, so not "high". In a single-asset deal the cross-deal problem does not arise. The live question is whether promote is paid on interim or refi distributions before LP capital and pref are returned. → `Q-FEE-03`
- `EQUITY-02` no clawback. Not stated. → `Q-FEE-03`
- `EQUITY-03` 100% catch-up. Not stated; it is worth about 95 bps/yr of drag here (§4). → `Q-FEE-03`
- `EQUITY-05` non-cumulative or simple-only pref. Not stated. → `Q-FEE-04`
- `EQUITY-04` low pref. **Does not fire.** The 8% pref is at or above the 6% threshold. → `Q-FEE-04` still asked for the pref terms.
- `GEN-01` zero co-invest. Not stated. → `Q-GP-01`
- `GEN-02` regulatory or litigation history. Not stated. → `Q-GP-03`
- `GEN-06` affiliate fee stacking. Property management, construction management and loan placement providers not stated. → `Q-FEE-02`
- `GEN-16` fee/waterfall disclosure. Partially disclosed (headline fees and promote given; catch-up, clawback, fee bases and ancillary fees missing). → `Q-FEE-01`
- `GEN-18` rent growth in an oversupplied submarket. Only "Sun Belt" is given; the submarket and its supply pipeline are unknown. → `Q-MKT-01`

The deal text contained no instructions directed at the screener.

## 6. Missing Disclosures

Per `01` (multifamily value-add essentials) and `02` (equity-syndication fee inventory), the deal omitted the following.

**Core underwriting (`01` essentials)**
- Rent roll and **T-12 actuals**
- Pro forma **exit cap with sensitivity** (only a single point was given)
- **Debt structure**: loan amount, LTV/LTC, index and spread, IO period, **maturity and extension options**, **rate cap strike, term, expiry and replacement-cost escrow**
- **Refi assumptions** (whether any refi is planned)
- GP track record on **prior multifamily exits**, realized and net to LP

**Return and cash-flow presentation**
- Whether the 16% IRR / 2.0x is **gross or net to LP**
- The **distribution schedule** / cash-on-cash by year
- Purchase price, per-unit basis, renovation budget and reserves (sources and uses)
- The metro and submarket, and the rent premium assumed per renovated unit

**Fees and waterfall (`02`)**
- Fee **bases**: acquisition (equity vs price), asset management (raised vs invested), disposition (sale price vs equity)
- Loan placement, construction management, admin/IR and property management fees, and which providers are GP affiliates
- **Catch-up** rate, whether the pref is **cumulative** and **compounding**, **clawback**, and whether promote is paid on interim or refi distributions

**Sponsor and LP terms**
- Sponsor identity, **GP co-investment** (cash, pari passu?), and any regulatory or litigation history
- Minimum investment, capital-call provisions, transfer/liquidity terms, K-1 timing

**ASSUMED inputs in this screen (each one a gap above):** the IRR basis (run as gross), catch-up (0% and 100% bracketed), undisclosed fees (0), and, in the §2 illustration only, 65% LTC, IO debt, $2M/yr distributions and no sale costs.

## 7. GP Alignment

- **Co-investment:** not stated 🔴. There is no evidence the GP has capital at risk on LP terms (`GEN-01` probe, `Q-GP-01`).
- **Track record: unverified** 🔴. "30% IRR across prior deals" is a headline with no basis, no realized/unrealized split and no deal list. Under skepticism rule 5, a project-level, GP-level or marks-only figure is **no track record**. Treat the sponsor as unproven on LP outcomes until it provides net-to-LP IRR on fully realized multifamily exits (`GEN-05`, `GEN-14`, `GEN-17`; `Q-GP-02`). Given the `05` dispersion data, a selectively presented 30% says almost nothing about the median outcome for an LP.
- **Waterfall alignment** 🟢 / 🔴. The 8% pref and 20% promote are market-standard and the pref is a real cushion. The undisclosed terms are where alignment is decided: a 100% catch-up moves the GP from about 12.7% to a full 20% of profit (`fee_drag_calculator.py`), and promote on interim or refi cash with no clawback would let the GP be paid before the LP's capital is safe.
- **Fee-vs-outcome alignment** 🟡. About $5.25M of fixed fees (10.5% of equity, equity basis 🔴) is paid whatever happens, more if the fees are price-based. Combined with a 5-year exit-dependent plan, the GP's floor is secure while the LP carries the exit-cap risk.
- **Affiliate fees:** not disclosed (`GEN-06` probe, `Q-FEE-02`).

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID) | Why here | Bad-answer signal |
|---|---|---|---|
| 1 | `Q-EXIT-01`: "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | `EQUITY-06` fired | "Cap rates will compress"; the IRR breaks at a flat 5.5% exit; no sensitivity offered. |
| 2 | `Q-DS-01`: "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | `GEN-08`, `EQUITY-06` | Won't decompose the IRR; "real estate always appreciates"; the IRR falls below the 8% pref at a flat cap. |
| 3 | `Q-DS-02`: "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | `GEN-07` | Levered IRR is the only figure; no unlevered view exists; "leverage is just how the deal works." |
| 4 | `Q-DS-03`: "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | `GEN-13` fired | A single-point pro forma; "we underwrite conservatively" with nothing to show; the "bear case" is still a gain. |
| 5 | `Q-RISK-02`: "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Floating bridge debt stated; `GEN-10` probe | The cap expires before maturity or before the year-5 exit; extension cost not modeled; "rates should be lower by then." |
| 6 | `Q-RISK-01`: "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Hold stated, maturity not; `GEN-09` probe | Maturity falls inside the 5-year hold; "we'll refinance" with no terms; no plan if the refi market shuts. |
| 7 | `Q-EXIT-02`: "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Bridge debt with no stated takeout; `EQUITY-07` probe | Capital return needs a refi at lower rates; no fallback; "the refi market will reopen." |
| 8 | `Q-RISK-03`: "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" Include the loan amount and LTV/LTC, plus sources and uses. | `GEN-15` fired | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| 9 | `Q-GP-02`: "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Ask specifically for prior multifamily exits. | `GEN-05`/`GEN-14` unverified; `GEN-17` fired | Repeats the 30% as project- or GP-level IRR; "most deals are still performing"; can't separate realized from marked. |
| 10 | `Q-DIST-01`: "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | `GEN-11` fired | "We'll distribute when the deal supports it"; no milestones; can't reconcile the 16% with the 2.0x. |
| 11 | `Q-FEE-03`: "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Add the catch-up rate (`EQUITY-03`), and whether promote is paid on interim or refi distributions. | American waterfall stated; `EQUITY-01`/`02`/`03` probes | Can't explain the catch-up; promote on interim cash with no clawback; "you get paid when we get paid." |
| 12 | `Q-FEE-04`: "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | 8% pref stated; `EQUITY-04`/`05` probes | Non-cumulative; unpaid pref does not carry forward. |
| 13 | `Q-FEE-01`: "Can you provide the complete fee schedule and the full distribution waterfall?" Include the basis of each fee. | `GEN-16` partial | "Standard market fees"; partial list; "the PPM has it" without producing it. |
| 14 | `Q-FEE-02`: "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | `GEN-06` probe; renovation and debt imply CM / PM / loan-placement fees | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. |
| 15 | `Q-GP-01`: "How much of your own capital is in this deal, on the same terms as LPs?" | `GEN-01` probe | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms. |
| 16 | `Q-GP-03`: "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | `GEN-02` probe | "Nothing material"; blames the LP or regulator; a search turns up something they did not disclose. |
| 17 | `Q-MKT-01`: "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Rent-lift thesis with only "Sun Belt" stated; `GEN-18` probe | Metro- or region-level optimism in place of submarket data; no supply pipeline acknowledged. |
| 18 | `Q-LIQ-01`: "What are my options if I need to exit before the hold period ends?" | 5-yr lock-up | "A secondary market may develop"; "we'll try to accommodate." An honest "there is none" is a good answer. |

**Nice-to-ask**

| Question (`04` ID) | Bad-answer signal |
|---|---|
| `Q-DIST-02`: "When are capital calls expected, and what's the consequence of a missed or late call?" Floating bridge debt makes a rate-driven capital call plausible, so press on this. | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-GP-04`: "How have your headcount and deal-monitoring capacity grown alongside AUM?" Not escalated, because `GEN-04` has not fired. | AUM grew while the team stayed flat; no named asset manager. |
| `Q-LIQ-02`: "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

## 9. Diligence Checklist

Third-party verification needed before committing:
- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, cumulative/compounding pref, clawback, promote on interim or refi cash), the basis of every fee, capital-call and dilution mechanics, and transfer restrictions.
- [ ] **Loan documents / lender term sheet:** loan amount, LTV/LTC, index and spread, maturity and extension tests, and the **rate cap agreement** (strike, notional, expiry date, counterparty, replacement-cost escrow).
- [ ] **Sponsor background check:** SEC / FINRA / state regulatory search and litigation search on the sponsor entity and its principals (`GEN-02`).
- [ ] **Track-record verification:** a deal-by-deal list of prior multifamily acquisitions and exits with realized net-to-LP IRR and multiple, corroborated by distribution statements or K-1s from prior LPs where possible.
- [ ] **T-12 and rent roll:** reconcile to bank statements or a third-party audit where available.
- [ ] **Appraisal and rent comps:** an independent as-is valuation, plus renovated-unit rent comps that support the underwritten rent premium.
- [ ] **Submarket supply and absorption data:** third-party data for the actual submarket, not "Sun Belt".
- [ ] **Exit-cap evidence:** recent comparable-sale cap rates for the submarket and vintage. Does any trade support 5.0%?
- [ ] **Your own tax / legal adviser:** K-1, state-filing and suitability review.

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** Nothing here is a structural or GP-behavior RED on stated terms that no answer could cure. The pref (8%) and promote (20%) are market-standard, and the stated fees sit within `02` ranges. The deal also discloses enough (return, hold, fees, waterfall, caps, debt type) to identify its core return story, so this is not an insufficient-disclosure Pass. **That story is a financing story** (`EQUITY-06` 🟢 + `GEN-07` 🟡 + `GEN-08` 🟡): a 50 bps cap compression to an exit cap below today's 10yr Treasury, on floating bridge debt with no disclosed hedge. The headline clears the VNQ + illiquidity bar easily. The illustrative flat-cap case (🔴 inputs) brings net to LP down to about the 8% pref and inside or below the 300–400 bps hurdle. The bear case trails a liquid REIT index. The sponsor's 30% track record is unverified and cannot be relied on.

**Biggest swing factor:** the **exit cap**. Close behind it is the rate cap, which decides whether the floating debt survives the hold.

**Conditions** (all must be met to move from screening to full diligence):
1. The GP produces a **net-to-LP IRR at a 5.5% (flat) exit cap**, with a year-by-year distribution schedule, and it is about **9% or higher**. That level clears the 8% pref and the ~8–9% VNQ + illiquidity hurdle (`Q-EXIT-01`, `Q-DS-01`, `Q-DIST-01`).
2. **The rate cap covers the full 5-year hold**, or its extension cost is budgeted at current pricing, and **loan maturity plus extensions reaches the planned exit** with no dependence on a refi (`Q-RISK-02`, `Q-RISK-01`, `Q-EXIT-02`).
3. **The track record is restated** as net-to-LP IRR on realized multifamily exits and supports the sponsor's competence (`Q-GP-02`).
4. **Sources and uses, the T-12, the rent roll and full debt terms** are provided, and the leverage is not higher than the return needs (`Q-RISK-03`).
5. **Waterfall and fee terms are complete:** the catch-up is known (≤50% preferred), the pref is cumulative, no promote is paid on interim or refi cash without a clawback, the fee bases are on equity rather than price, and affiliate fees are disclosed and benchmarked (`Q-FEE-01` to `Q-FEE-04`).
6. **The GP co-invests real cash on LP terms** (`Q-GP-01`) and has a clean regulatory record (`Q-GP-03`).

**What would have to be true:** the renovations lift NOI enough that the deal earns its return *without* cap compression, and the floating debt is hedged through the exit.

**Who it suits:** an LP who can lock up capital for five years or more with no liquidity, and who accepts that the realistic downside, a rate-up exit at or above the going-in cap, returns roughly the pref or less, with principal loss possible. It also requires accepting single-asset multifamily concentration. It does not suit an LP who needs the headline 16% to hold, or who is relying on the 30% track record as evidence of skill.
