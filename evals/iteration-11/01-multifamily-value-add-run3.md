# Eval fixture 01
*Iteration-11 run 3, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 1ed164282692 (LF).*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pass as presented — insufficient disclosure.** The headline return rests on an exit cap 50bps below going-in, financed with floating-rate bridge debt whose leverage, maturity and rate cap are all undisclosed, and the sponsor's "30% IRR" record is unverified. Re-screen once the items in §10 arrive.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations, rent increases) | 🟢 stated |
| Deal type | Equity syndication (routes to `02` Equity + Waterfall, `03` `GEN-`/`EQUITY-`, `05` VNQ + NCREIF NPI overlay) | 🟢 stated |
| Sponsor | Not stated (no name, no entity) | — |
| Geography | "Sun Belt". Metro and submarket not stated | 🟢 stated / gap |
| Size | 280 units; $50M equity raise (≈$178.6k of equity per unit) | 🟢 stated / arithmetic |
| Purchase price / total capitalization | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years | 🟢 stated |
| Claimed return | 16% IRR / 2.0x equity multiple. **Not labeled gross or net-to-LP** | 🟢 stated / gap |
| Waterfall | 8% preferred return, 20% promote, American (deal-by-deal). Catch-up, cumulative/compounding pref and clawback not stated | 🟢 stated / gap |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% | 🟢 stated |
| Debt | Bridge, floating rate. LTV, spread, maturity, extensions, rate cap (strike and expiry) not stated | 🟢 stated / gap |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Fee bases (equity vs purchase/sale price) not stated | 🟢 stated / gap |
| Distribution schedule | Not stated | — |
| GP co-invest | Not stated | — |
| Track record | "30% IRR track record across prior deals". Basis (net/gross, realized/unrealized, deal count) not stated | 🟢 stated / unverified |

---

## 2. Return Stress-Test

**The three swing assumptions:** (1) exit cap rate, (2) post-renovation rent growth, (3) floating-rate debt cost and the refinance/maturity path.

**Return math:**

- **The exit cap carries a 10% price uplift on its own.** At the same NOI, a 5.0% exit cap prices the asset 10% above a 5.5% exit (5.5 / 5.0 = 1.10). A flat 5.5% exit cuts terminal value by ~9.1% from the sponsor's case; a 6.0% exit cuts it by ~16.7%. 🟢 (arithmetic on stated caps). How much that moves LP equity depends on leverage, which is not disclosed. 🔴
- **The exit cap is below the risk-free rate.** The underwritten 5.0% exit is below today's 10yr Treasury (5.18%, `05`). The pro forma assumes a year-5 buyer accepts a property yield below what a risk-free bond pays now. 🟢
- **The debt may cost more than the property yields at close.** The going-in property yield is 5.5%. The 3mo Treasury (4.24%, `05`) is the closest short-rate anchor in the references for a floating base rate. If the bridge lender charges more than ~125bps over that base, all-in debt cost exceeds the 5.5% going-in yield at close (negative leverage). Cash flow then depends on renovation NOI growth arriving before rate exposure bites. 🟡 (the spread is not stated)
- **The headline 16% IRR is at the top of the `01` target band** (14–18% target, 1.5–2.0x multiple) and above the 12–15% net that value-add multifamily has tended to realize across vintages. 🟢

**Gross vs net.** The 16% is not labeled. A comparison is only valid net-to-LP against net-to-LP, so the net figure has to be demanded (`Q-FEE-01`). The table below treats 16% as gross, the conservative reading, and runs it through the disclosed fee stack with `fee_drag_calculator.py` (§4).

| Scenario | Swing assumptions | Gross deal IRR | Est. net-to-LP IRR | Premium over VNQ (4.92% 10yr) | vs 5yr illiquidity hurdle (~300–400bps) | Over 10yr Treasury (5.18%) |
|---|---|---|---|---|---|---|
| **Bull: sponsor case** | 5.0% exit cap, rent premiums per plan, debt cost as modeled | 16% (stated) 🟢 | **11.36%** (12.31% if no catch-up) 🟡 | 644bps (739bps) | Clears comfortably | ≈618bps |
| **Base: flat exit cap** | Exit at the 5.5% going-in cap, rents per plan | ~12% (illustrative) 🔴 | **7.89%**, below the 8% pref | 297bps | **Thin / fails** | ≈271bps |
| **Bear** | Exit cap expands to ~6.0%, rent premiums lag, rate cap expires or refi tightens | ~9% (illustrative) 🔴 | **5.33%** | 41bps | **Fails** | ≈15bps |

If the 16% is already net-to-LP, the sponsor case is 1,108bps over VNQ (clears comfortably). The base and bear readings move up by roughly the same fee drag but keep their shape. 🟡

**Reading the table.** The base and bear gross IRRs are illustrative stress points, not underwriting, because leverage and debt terms are not disclosed. The verdict does not rest on them. What is solid is the shape:

- The deal clears the lock-up hurdle only in the sponsor's case.
- That case depends on cap compression to a level below today's 10yr Treasury.
- Because no downside case was supplied (`GEN-13`), the LP cannot see the sponsor's own version of this table. 🟡
- The skeleton is the `GEN-07` / `GEN-08` / `EQUITY-06` cluster (§5).
- Debt-driven failure paths stay unscored until the terms arrive: rate cap expiry (`GEN-10`), maturity inside the hold (`GEN-09`) and refinance dependence (`EQUITY-07`) are probes, not fired flags.

---

## 3. Where LP Returns Come From

- **Exit vs cash flow: ~70–75% of profit at exit, over the 60% line.** 🟡 A 2.0x multiple paid entirely at year 5 is a ~14.9% IRR. Reaching 16% takes interim distributions of about 5% a year (≈0.25x over the hold), which leaves ~1.75x arriving at sale. On that shape ~75% of LP profit comes from the exit. At 6% a year interim the exit share is still ~70%. This is inferred from the stated IRR and multiple, assuming level interim distributions, and it is consistent with the 5–8% post-stabilization cash-on-cash norm in `01`. It exceeds the 60% threshold and fires **`GEN-08`**.
- **Leverage vs operations: ~11 points of the 16% are not explained by unlevered real estate.** 🟢/🟡 The `05` unlevered overlay puts NCREIF NPI at 5.00% total return for the trailing four quarters, almost entirely income (latest quarter 1.17% income, 0.12% appreciation). Residential returned 5.3% in 2025. Against a 16% levered headline, ~11 points come from leverage, renovation-driven NOI growth and the assumed 50bps of cap compression.
- **The operating story is real, but it has not been shown to carry the return.** The renovation thesis is operational value creation. Nothing disclosed separates its contribution from cap compression and leverage: no unlevered IRR, no in-place NOI and no rent-premium assumption. With exit cap compression stated (**`EQUITY-06`**), exit dependence inferred (**`GEN-08`**) and floating debt possibly near or below the going-in yield, the return currently reads as a **financing story (`GEN-07`)** until `Q-DS-02` shows the unlevered, in-place return standing on its own. 🟡
- **The pref accrues faster than cash is paid.** An ~5% interim cash yield against an 8% pref means the pref is very likely accruing unpaid through the hold, to be settled from sale proceeds. Whether it is cumulative and compounding (not stated) decides whether that shortfall is protected (`EQUITY-05`). 🟡

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range | Read |
|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of purchase price. Aggressive if >2.5% of equity or >2% of price | Top of range if on equity ($1.0M on $50M). If on purchase price, it is above the typical 0.5–1.5% band and sits at the aggressive line. 🟢/🟡 |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised, annual. Aggressive >2.5% | In range. On $50M equity raised, ≈$750k/yr, ≈$3.75M over 5 years. Confirm the basis is equity raised or invested capital, not revenue or asset value. 🟡 |
| Disposition | 1% (presumably of sale price) | 0.5–1% of sale price. Aggressive >1.5% | Top of range. Stacks with the brokerage commission the deal pays; verify there is no double charge. 🟢 |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range. Catch-up not stated. 🟢 |
| GP catch-up | **Not stated** | 50 / 80 / 100% common | Calculator used ASSUMED 100%. 🔴 (§6 gap) |
| Loan placement | **Not stated** | 0.5–1.5% of loan amount at financing | Bridge debt is placed at close, so this fee is normally present. Passed as 0. 🔴 |
| Refinance | **Not stated** | 0.5–1% of new loan, per event | Bridge debt implies a takeout (refi or sale). Passed as 0. 🔴 |
| Construction management | **Not stated** | 3–5% of hard costs (heavy value-add) | Renovation-driven plan. Passed as 0. 🔴 |
| Admin / IR | **Not stated** | 0.1–0.5% of equity or $1–3k/LP annually | Passed as 0. 🔴 |
| Affiliate services (property management, etc.) | **Not stated** | Benchmark-dependent (`GEN-06`) | Unknown. 🔴 |

**Gross-to-net drag: ≈464bps/yr** (`fee_drag_calculator.py`: 16% gross, 5-yr hold, 8% pref, 20% promote, ASSUMED 100% catch-up, 2% acquisition, 1.5% AM, 1% disposition, undisclosed fees passed as 0):

- 150bps recurring, 60bps one-time, 254bps promote.
- Estimated net-to-LP IRR ≈ **11.36%**.
- With no catch-up, drag falls to ≈369bps and net rises to ≈12.31%.
- The catch-up term alone moves the LP's result by ~95bps. 🟡

**Treat 464bps as a floor, for two reasons:**

1. Undisclosed fees are entered as zero.
2. The calculator treats each one-time fee as a % of equity. If the 2% acquisition and 1% disposition fees are charged on purchase and sale price, their equity-dollar cost scales up by the asset-to-equity ratio, which is not disclosed. 🔴

**Fixed fees vs promote.** Before any promote, the stated fees alone total ≈$4.75M over the hold (acquisition $1.0M plus AM $3.75M, assuming an equity basis) plus disposition at sale. That is ≈9.5% of LP equity, earned regardless of LP outcome. 🟡

The 5-year hold also makes the one-time fees heavier per year than in the `02` 7-year worked example (60bps/yr here).

---

## 5. Red Flags

**RED**

- **`EQUITY-06` Aggressive exit cap (5.0% exit vs 5.5% going-in).** 🟢 Bakes 50bps of unproven cap compression into the headline: a 10% terminal-value uplift on the same NOI, at an exit yield below today's 10yr Treasury. LP exposure: the IRR breaks if the market prices the asset at or above going-in. → `Q-EXIT-01`, `Q-DS-01`.
- **`GEN-08` Exit-dependent IRR (~70–75% of profit from sale).** 🟡 The stated 16% / 2.0x implies ~5% interim cash yield and most profit at exit. LP exposure: the return is a year-5 sale bet, not income. → `Q-DS-01`.
- **`GEN-07` Financing story disguised as an asset story.** 🟡 Cap compression plus leverage on floating bridge debt, against a ~5% unlevered baseline (NCREIF NPI), possibly at negative leverage at close. The renovation thesis has not been shown to carry the return on its own. LP exposure: if rates stay high or the exit market does not compress, the return collapses toward the bear row in §2. → `Q-DS-02`.
  - **Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` together are the financing-story pattern named in `03`.
- **`GEN-05` GP-IRR vs LP-IRR divergence.** 🟡 "30% IRR across prior deals" is an unlabeled headline figure with no net-to-LP basis, double the 12–15% realized blend for the category (`01`). LP exposure: project- or GP-level IRR ignores the fee stack and waterfall, so the LP's realized return is materially lower. → `Q-GP-02`.
- **`GEN-14` Track record cites no realized exits.** 🟢 No exited deals, no realized vs marked split, no multifamily exits (an `01` essential disclosure). LP exposure: the GP has not shown it can exit and return capital.
  - **Cluster:** `GEN-05` + `GEN-14` together mean no validated LP-outcome data at all (`03` notes this is a RED cluster). → `Q-GP-02`.

**YELLOW–RED**

- **`GEN-15` Missing financials.** 🟢 No rent roll, no T-12 and incomplete debt terms in what was shared. LP exposure: the in-place NOI that the renovation thesis builds on cannot be checked. → `Q-RISK-03`.

**YELLOW**

- **`GEN-13` No sensitivity or downside case.** 🟢 A single-point 16% / 2.0x projection. LP exposure: fragility to exit cap and rate path is hidden. → `Q-DS-03`.
- **`GEN-11` IRR with no distribution schedule.** 🟢 Back-loading is inferred (§3), not disclosed. LP exposure: capital return timing concentrates at the exit. → `Q-DIST-01`.
- **`GEN-17` Essential category disclosures absent.** 🟢 Exit-cap sensitivity, debt maturity, refi assumptions and multifamily exit history are missing (`01` baseline). → `Q-RISK-01`, `Q-EXIT-01`, `Q-GP-02`.

**Probed, not fired.** These need terms that were not disclosed. Firing them would rest on assumptions.

- **`GEN-10` Rate cap expiry.** Floating bridge debt with no rate cap disclosed, neither strike nor expiry. This was the 2022–24 failure mode: the cap expires, rates stay elevated, the refi freezes and debt service erases distributions. Must-ask. → `Q-RISK-02`.
- **`GEN-09` Debt maturity inside the hold.** Hold stated (5 yrs), loan maturity and extensions not stated. A bridge loan's usual term is not this loan's maturity. → `Q-RISK-01`.
- **`EQUITY-07` Refi-dependent plan.** No refinance plan stated. Bridge debt needs a takeout by sale or refi, so probe whether capital return depends on a refi. → `Q-EXIT-02`.
- **`EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall / no clawback.** The 20% promote is inside the 15–30% norm, not the >30% "high promote" trigger. On what appears to be a single asset, cross-deal netting risk is limited. 🟡 The residual risk is promote paid on interim or refi distributions before LP capital and accrued pref are returned. Clawback not stated. → `Q-FEE-03`.
- **`EQUITY-03` 100% catch-up.** Not stated; it is worth ~95bps of LP net IRR here (§4). → `Q-FEE-04`, `Q-FEE-03`.
- **`EQUITY-05` Non-cumulative / simple pref.** Not stated. It matters more than usual because the pref likely accrues unpaid during the hold (§3). → `Q-FEE-04`.
- **`EQUITY-04` Low pref.** Not fired: 8% is above the 6% threshold. 🟢
- **`GEN-01` Zero co-invest.** Co-invest not disclosed. → `Q-GP-01`.
- **`GEN-06` Affiliate fee stacking.** Property management, construction management and loan placement providers not disclosed. → `Q-FEE-02`.
- **`GEN-16` No fee or waterfall disclosure.** Not fired: the core fees and waterfall are disclosed. The residual gaps (catch-up, clawback, fee bases, undisclosed categories) go to `Q-FEE-01`.
- **`GEN-18` Rent growth in an oversupplied submarket.** No submarket and no rent-growth assumption disclosed. The plan depends on rent increases. → `Q-MKT-01`.
- **`GEN-02` Regulatory action or litigation.** No information. → `Q-GP-03` plus background check (§9).

---

## 6. Missing Disclosures

Against the `01` value-add multifamily essential disclosures and the `02` equity fee inventory:

1. **Gross vs net-to-LP basis of the 16% IRR / 2.0x.** Every comparison in §2 depends on it.
2. **Debt terms:** LTV/LTC, spread over base rate, all-in rate, maturity, extension options and their tests, amortization, prepayment.
3. **Rate cap:** strike, expiry date relative to maturity and hold, replacement cost, and whether a cap-replacement escrow is required.
4. **Refinance assumptions:** whether capital return requires a refi, and on what terms.
5. **Pro forma exit-cap sensitivity:** IRR at 5.5% and 6.0%+ exit caps.
6. **Rent roll and T-12 actuals.**
7. **Renovation economics** at the LP level: target rent premium and the unlevered return on renovation capital, plus whether reserves are funded at close.
8. **Distribution schedule and J-curve:** when cash yield starts, its expected level, and the pref accrual path.
9. **Waterfall detail:** catch-up rate, cumulative/compounding pref, clawback and its security, whether promote can be paid on refi proceeds before capital return.
10. **Fee bases:** acquisition (equity or price), AM (equity raised or invested), disposition (sale price).
11. **Undisclosed fee categories:** loan placement, refinance, construction management, admin/IR, any affiliate fees. These were passed as 0 in §4, so the drag figure is a floor.
12. **Purchase price and total capitalization.**
13. **GP co-investment:** amount, cash vs fee waiver, pari-passu or not.
14. **Track record:** realized net-to-LP IRR by deal, with multifamily exits identified.
15. **Sponsor identity, market/submarket and minimum investment.**
16. **LP liquidity provisions:** transfer and secondary options during the 5-year lock-up.

---

## 7. GP Alignment

- **Co-invest: Not stated.** Alignment is asserted, not shown. 🔴
- **Track record: unverified.** "30% IRR across prior deals" gives no deal count, no realized/unrealized split, no net-to-LP basis and no multifamily exits. A 30% figure is roughly double the 12–15% net the category has tended to realize (`01`), which is consistent with project-level or unrealized marks. That is consistent with those bases, not proof of them. Until restated as realized net-to-LP, it is no track record (`GEN-05`, `GEN-14`). 🟡
- **Waterfall alignment: headline terms in range.** An 8% pref and 20% promote sit within the `02` norms. 🟢 What is not known:
  - the catch-up rate (worth ~95bps of LP net here);
  - whether the pref is cumulative, given ~5% interim cash against an 8% pref;
  - whether promote can be taken on refi or interim proceeds before LP capital is returned, without clawback. 🔴
- **Fee alignment.** About $4.75M of fixed fees (≈9.5% of equity, assuming an equity basis) is earned regardless of LP outcome. 🟡 The acquisition fee is paid at close, on the same transaction where the GP chose the 5.0% exit-cap underwriting. Affiliate service providers are not disclosed (`GEN-06` probe). 🔴

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | Fired flag |
|---|---|---|---|
| `Q-EXIT-01` | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress"; the IRR breaks at a flat 5.5% exit; no sensitivity offered. | `EQUITY-06` |
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Can't or won't decompose the IRR; "real estate always appreciates"; IRR falls below the 8% pref at a flat cap. | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? | Levered IRR treated as the only figure; no unlevered view exists; "leverage is just how the deal works." | `GEN-07` |
| `Q-DS-03` | What is the return under a bear case: flat rents, higher exit cap, no refinance? | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` |
| `Q-RISK-02` | When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." | `GEN-10` (probe) |
| `Q-RISK-01` | When does the debt mature relative to the 5-year hold, and what's the refinance or extension plan? | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market shuts. | `GEN-09` (probe) |
| `Q-EXIT-02` | Does the plan depend on a refinance, and what happens to distributions if the refi isn't available on assumed terms? | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` (probe) |
| `Q-RISK-03` | Can you provide the T-12 actuals, current rent roll and complete debt terms? | T-3/T-6 only; rent roll withheld; "financials are confidential until you commit." | `GEN-15` |
| `Q-GP-02` | Can you restate your track record as net-to-LP IRR on fully realized, exited deals only? | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. | `GEN-05`, `GEN-14` |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. | `GEN-01` (probe) |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement or investor litigation? | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed. | `GEN-02` (probe) |
| `Q-FEE-01` | Is the 16% IRR gross or net-to-LP? Can you provide the complete fee schedule (with fee bases) and the full waterfall? | "Standard market fees"; partial list; "the PPM has it" without producing it; fees surface after commitment. | `GEN-16` (residual gaps) |
| `Q-FEE-03` | Is the waterfall deal-by-deal or whole-of-fund, is there a clawback, and can promote be paid on refi or interim proceeds before capital return? | Deal-by-deal with no clawback; can't explain the catch-up; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` (probe) |
| `Q-FEE-04` | Is the 8% pref cumulative and compounding, and what is the catch-up rate? | Non-cumulative; simple-only; 100% catch-up not volunteered. | `EQUITY-05`, `EQUITY-03` (probe); `EQUITY-04` not fired |
| `Q-FEE-02` | Which service providers are GP-affiliated (property management, construction management, loan placement), what do they charge, and are rates third-party benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. | `GEN-06` (probe) |
| `Q-DIST-01` | What is the projected distribution schedule, and at what milestones does LP capital start returning? | "We'll distribute when the deal supports it"; IRR with no timing; silence. | `GEN-11` |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the post-renovation rent assumption? | Metro-level Sun Belt optimism instead of submarket data; "rents always go up here"; no supply pipeline acknowledged. | `GEN-18` (probe) |
| `Q-LIQ-01` | What are my options if I need to exit before the 5-year hold ends? | "A secondary market may develop"; "we'll try to accommodate"; silence. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | How have headcount and asset-monitoring capacity grown alongside AUM? | AUM multiplied with a flat team; "lean and efficient" as the whole answer; no named asset manager. |
| `Q-DIST-02` | Are capital calls possible (for example, a rate cap replacement or a debt paydown at extension), and what's the consequence of a missed call? | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-LIQ-02` | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; history of extensions. |

`Q-MKT-02` does not apply: multifamily is not a *variable* class in `01`.

---

## 9. Diligence Checklist (third-party verification)

- **PPM and operating agreement.** Confirm the waterfall (catch-up, cumulative/compounding pref, clawback, promote on refi proceeds), every fee and its basis, affiliate arrangements and capital-call provisions.
- **Loan documents or lender term sheet.** LTV, spread, maturity, extension tests, rate cap strike and expiry, cap-replacement escrow requirements, recourse and carve-outs.
- **Sponsor background.** Regulatory and litigation search on the sponsor entity and principals (SEC, FINRA, state securities regulators, court records).
- **Track record verification.** A deal-by-deal list of realized exits with net-to-LP returns. Corroborate with prior-LP references or distribution statements.
- **Financials.** T-12 and current rent roll, reconciled to each other.
- **Exit-cap support.** Independent sales comps and an appraisal for the submarket, to test the 5.0% exit cap against recent trades.
- **Rent comps.** Post-renovation rent comparables in the submarket, plus supply pipeline and absorption data.
- **Lender confirmation.** Confirm the debt terms directly with the lender if possible.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Why.** Value-add multifamily has six essential disclosures in `01`: rent roll, T-12, exit cap with sensitivity, debt structure and maturity, refi assumptions, and the GP's multifamily exit record. This deal provides an exit cap without sensitivity and "bridge, floating" as its whole debt disclosure. The rest are absent.

That matters more than usual here because the return story is not mainly operational. On what was disclosed:

- the headline relies on an exit cap 50bps below going-in and below today's 10yr Treasury (`EQUITY-06`, 🟢);
- ~70–75% of profit is inferred to arrive at sale (`GEN-08`, 🟡);
- the structure reads as a financing story until an unlevered return is shown (`GEN-07`, 🟡);
- the debt is floating-rate bridge debt whose leverage, maturity and rate cap determine whether LP capital survives a higher-for-longer rate path, and none of those terms is disclosed;
- the sponsor's 30% record has no net-to-LP or realized basis (`GEN-05` + `GEN-14`).

**Biggest swing factor: the exit cap, compounded by the undisclosed debt terms.** At a flat 5.5% exit, the illustrative net-to-LP falls to ~7.9%. That is below the 8% pref and only ~297bps over VNQ, short of the ~300–400bps hurdle for a 5-year lock-up. At a 6.0% exit with rent or rate slippage, it falls to ~5.3%, barely above the 10yr Treasury. 🔴 These figures are illustrative because leverage is undisclosed; the direction is solid.

**Re-screen list (send these to the GP):**

1. Gross vs net-to-LP basis of the 16% / 2.0x (`Q-FEE-01`).
2. Full debt terms and rate cap strike and expiry (`Q-RISK-01`, `Q-RISK-02`, `Q-EXIT-02`).
3. IRR at 5.5% and 6.0% exit caps, plus a bear case (`Q-EXIT-01`, `Q-DS-01`, `Q-DS-03`).
4. Unlevered, in-place return (`Q-DS-02`).
5. T-12 and rent roll (`Q-RISK-03`).
6. Distribution schedule (`Q-DIST-01`).
7. Realized net-to-LP track record with multifamily exits (`Q-GP-02`).
8. Catch-up, pref cumulation, clawback and fee bases (`Q-FEE-03`, `Q-FEE-04`).
9. GP co-invest (`Q-GP-01`).
10. Affiliate fees (`Q-FEE-02`).

**What would have to be true for this to become "Pursue with conditions":**

- LP net IRR still clears the 8% pref, and roughly 300–400bps over VNQ, at an exit cap equal to going-in.
- The debt matures at or after the planned exit (or has extensions whose tests are realistically met).
- A rate cap covers the hold, or its replacement is budgeted.
- The renovation premium is supported by submarket rent comps.
- The GP shows realized net-to-LP multifamily exits and meaningful pari-passu cash co-invest.

**Who it suits, if it re-screens well.** An LP who can hold capital illiquid for at least 5 years (longer if the bridge loan is extended), who accepts a back-loaded return that is mostly realized at sale, and who is comfortable carrying floating-rate exposure through the hold.
