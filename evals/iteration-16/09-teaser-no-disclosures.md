# Eval fixture 09
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

**Verdict: Pass as presented — insufficient disclosure.** Four sentences give a return target and a minimum check. They don't give a sponsor, a strategy, a hold, fees, a waterfall, debt terms or a track record, so the 15% can't be underwritten. Re-screen when the full package arrives (list in §10).

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily 🟢. Strategy (value-add vs core / core-plus): **Not stated** |
| Deal type | Equity fund (multi-asset, likely a blind or semi-blind pool) 🟡. Screened on the equity-syndication branch |
| Sponsor | **Not stated** |
| Geography | **Not stated** |
| Minimum | $100k 🟢 |
| Investor eligibility | Accredited only 🟢 |
| Hold / fund term | **Not stated** |
| Raise / fund size | **Not stated** |
| Claimed return | "15%+ returns" 🟢. Basis (net-to-LP or gross; IRR, cash-on-cash or multiple): **Not stated** |
| Fees / waterfall / debt | **Not stated** |

The category baseline (`01`) brackets the target. Multifamily value-add targets 12–18% net, but realized returns cluster at 12–15% net blended. Core / core-plus runs 8–12% net. If this is a core fund, 15%+ is above the whole category range. If it's value-add, 15%+ is at or above what the category has actually delivered. 🟢

## 2. Return Stress-Test

Hold assumed at 7 years 🔴 (the top of the value-add range and the bottom of core). Comparator: VNQ, 4.92% 10yr trailing. The illiquidity hurdle for a 7-year lock-up is ~400–600 bps. The 10yr Treasury is 5.18%, and at this snapshot it's the tighter floor (`05`).

| Case | What has to be true | Net-to-LP | vs VNQ (4.92%) | vs 10yr UST (5.18%) | Read |
|---|---|---|---|---|---|
| Bull | "15%+" is already **net-to-LP** and is delivered | 15.00% 🔴 | +1008 bps | +982 bps | Clears comfortably |
| Base | "15%+" is **gross**, under a market-typical `02` stack (2% acq, 1.5% AM, 1% dispo, 0.3% admin, 20% over 8% pref, 100% catch-up) | 10.60% 🔴 | +568 bps | +542 bps | Clears, but thin: lower half of the hurdle band |
| Bear | Gross comes in 500 bps under target (10%), same stack | 6.17% 🔴 | +125 bps | +99 bps | **Fails.** The lock-up goes uncompensated |

(`fee_drag_calculator.py` / `benchmark_comparator.py`. Every fee and the hold are ASSUMED, not disclosed.)

**The swing assumptions:**
1. **Net vs gross basis.** This one alone moves the answer by ~440 bps (bull vs base). Don't compare a gross figure to anything (skepticism rule 2). Demand the net-to-LP figure.
2. **Exit cap vs going-in cap.** `01` calls this the single biggest swing in most multifamily pro formas. It's unknown here.
3. **Rent growth and refi availability.** Flat rents or a shut refi market is the usual route to the bear case. Debt terms aren't disclosed, so this can't be stress-tested.

**Dispersion.** Value-added private RE shows a 12.4% median net IRR with a 12.2-point interquartile range (Preqin via CAIS, 2001–2017 vintages). A 15% target sits above the median. Top quartile is a narrow door, and with no sponsor named there's nothing to place this manager in the distribution. 🟢

No downside or sensitivity case was provided (`GEN-13`). No distribution timing was provided (`GEN-11`).

## 3. Where LP Returns Come From

**Can't be decomposed from this disclosure.** The >60%-from-exit test (`GEN-08`) and the financing-story test (`GEN-07`) can't be run, because there's no split between cash flow and exit, no leverage figure and no exit cap. 🟢

The unlevered overlay shows the size of the question. The NCREIF NPI (unlevered institutional RE) returned 5.00% over the trailing four quarters, almost all of it income (Q2 2026: 1.17% income, 0.12% appreciation). Residential returned 5.3% in 2025. If 15% is a levered net figure, **~10 points of it must come from leverage and assumed appreciation or exit pricing, not in-place operations.** 🟡 That isn't disqualifying on its own, but it's the core of what the GP must show (Q-DS-01, Q-DS-02, Q-EXIT-01). The leverage and exit cap are unknown 🔴, so `GEN-07`, `GEN-08` and `EQUITY-06` are probes here, not fired flags.

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from disclosure.** That gap is the finding (`GEN-16`).

- **Disclosed fees:** none. Computed on disclosed terms only, drag is 0 bps. That doesn't make the fund free. It means the fee stack wasn't shown. 🟢
- **Illustrative market-typical stack** (`02`, every input ASSUMED): **~440 bps/yr** total drag on a 15% gross, made up of 180 bps recurring (asset management + admin), 43 bps one-time (acquisition + disposition) and 217 bps promote. That takes 15% gross to ~10.6% net. 🔴
- **Fee layers to surface for a fund:**
  - fund-level asset management (on committed or invested capital?)
  - acquisition and disposition fees per asset
  - loan placement and refinance fees per financing event
  - GP-affiliated property or construction management (`GEN-06`)
  - admin / IR / K-1
  - promote structure
- **Feeder layering.** If this "fund" is a feeder or fund-of-funds wrapper over underlying deals, expect another 50–150 bps/yr from the wrapper. That layer is rarely disclosed alongside the underlying stack (`02`). 🟢

## 5. Red Flags

**Fired (on stated facts and absences):**

| ID | Severity | Mechanism → LP exposure | Tag |
|---|---|---|---|
| GEN-16 | YELLOW–RED (treat as RED until answered) | No fee schedule or waterfall. Undisclosed fees still get paid, so the LP can't tell whether 15% "gross" means ~10–11% net or less. | 🟢 |
| GEN-15 | YELLOW–RED | No rent roll, T-12 or debt terms at the fund or asset level. The return target can't be underwritten. | 🟢 |
| GEN-17 | YELLOW | The multifamily essentials in `01` are absent: strategy, exit cap with sensitivity, debt structure and maturity, refi assumptions, and GP track record on prior multifamily **exits**. | 🟢 |
| GEN-13 | YELLOW | A single-point "15%+" with no bear case hides how fragile the return is to exit cap, rents and refi. | 🟢 |
| GEN-11 | YELLOW | The return target comes with no distribution schedule. The LP can't tell whether capital comes back through cash flow or is back-loaded to exit (J-curve). | 🟢 absence / 🟡 that "15%" is an IRR |
| GEN-03 | YELLOW | A headline return plus "contact us" stands in for underwriting detail. This resolves if the full package arrives on request. | 🟡 |

**Cluster.** `GEN-15` + `GEN-16` + `GEN-17` + `GEN-13` + `GEN-11` form a disclosure cluster. Under `03`, a cluster of YELLOWs reads as a RED. Here it drives an insufficient-disclosure verdict, not a merits Pass: none of these is a defect in stated terms.

**Probed, not fired** (each needs a fact that isn't disclosed; routed to §8):
- Financing-story family: `GEN-07`, `GEN-08`, `EQUITY-06` (leverage, exit split, exit cap unknown)
- Debt: `GEN-09`, `GEN-10`, `EQUITY-07` (no debt or refi terms stated; `EQUITY-07` fires only on a stated refi plan)
- Waterfall: `EQUITY-01`, `EQUITY-02`, `EQUITY-03`, `EQUITY-04`, `EQUITY-05` (no waterfall or pref stated)
- GP: `GEN-01` (co-invest), `GEN-02` (regulatory history; sponsor unnamed), `GEN-05` / `GEN-14` (no track record cited at all), `GEN-04` (AUM vs team), `GEN-06` (affiliate fees)
- Market: `GEN-18` (no geography or rent-growth assumption)
- Financials window: `GEN-12` (no financials of any window)

## 6. Missing Disclosures

Normally disclosed for multifamily equity, omitted here (`01`, `02`):

- **Sponsor identity** and principals
- **Strategy:** value-add vs core / core-plus. This decides which return baseline applies.
- **Return basis:** net-to-LP vs gross; IRR vs cash-on-cash vs equity multiple. Plus a projected equity multiple and stabilized cash-on-cash.
- **Hold / fund term**, extension options, and fund size / raise
- **Geography / submarkets** and the rent-growth assumption behind them
- **Distribution schedule**, and when LP capital starts returning
- **Complete fee schedule:** acquisition, asset management (and its base), disposition, financing, admin, and any affiliate fees
- **Waterfall:**
  - preferred return (rate; cumulative? compounding?)
  - promote and split tiers
  - catch-up rate
  - deal-by-deal vs whole-of-fund
  - clawback
- **Debt:** leverage, fixed vs floating, maturity vs hold, rate-cap terms and expiry, refi assumptions
- **Exit cap assumption with sensitivity** vs going-in cap
- **Asset-level financials:** rent roll and T-12 for assets owned or under contract, or a statement that this is a blind pool
- **GP co-investment** (cash, pari passu?)
- **Track record:** realized, net-to-LP returns on prior multifamily exits
- **Capital-call mechanics**, if commitments are drawn over time
- **LP liquidity / transfer provisions**, and K-1 delivery timing
- **Whether this is a direct fund or a feeder** over another sponsor's deals

Every gap the fee calculator filled with an ASSUMED input belongs on this list: hold, acquisition, asset management, disposition, admin, promote, pref and catch-up.

## 7. GP Alignment

All four items are **unverified**, because the sponsor isn't named. 🔴

- **Co-invest:** not stated. Whether it exists, its size, and whether it's cash on pari-passu terms are all unknown.
- **Track record:** none cited. This isn't an "unrealized-only" record. There's no record at all to evaluate. Only realized net-to-LP figures on exited multifamily deals count (`GEN-05`, `GEN-14`).
- **Waterfall alignment:** unknown. Whether the GP is paid before LP capital and pref are returned depends on the undisclosed structure.
- **Affiliate fees:** unknown.

## 8. Questions for the GP

Lead-in, before the bank: **"Is the 15%+ a net-to-LP IRR, or gross? Over what hold?"** (skepticism rule 2). Then ask the questions below.

**Must-ask**

| ID | Question (short form) | Bad-answer signal |
|---|---|---|
| Q-FEE-01 (GEN-16) | Complete fee schedule and full distribution waterfall? | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees surface only after commitment. |
| Q-RISK-03 (GEN-15, GEN-12) | T-12 actuals, rent roll, complete debt terms? | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| Q-GP-02 (GEN-05, GEN-14) | Track record as net-to-LP IRR on fully-realized, exited deals only? | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. |
| Q-GP-01 (GEN-01) | How much of your own capital is in, on LP terms? | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms than LPs. |
| Q-GP-03 (GEN-02) | Any regulatory action, enforcement or investor litigation? | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed. |
| Q-DS-01 (GEN-08, EQUITY-06) | Share of LP IRR from in-place cash flow vs exit; IRR at a flat exit cap? | Can't or won't decompose; "real estate always appreciates"; IRR falls below pref at a flat exit cap. |
| Q-DS-02 (GEN-07) | Unlevered, in-place return with leverage and cap compression stripped out? | Levered IRR treated as the only figure; no unlevered view exists; "leverage is just how the deal works." |
| Q-DS-03 (GEN-13) | Return under a bear case (flat rents, higher exit cap, no refi)? | No downside case exists; "we underwrite conservatively" with nothing to show; the "bear" case is still a gain. |
| Q-EXIT-01 (EQUITY-06) | Exit cap vs going-in; IRR at exit cap ≥ going-in? | Exit below going-in, justified by "cap rates will compress"; IRR breaks at a flat cap; no sensitivity offered. |
| Q-DIST-01 (GEN-11) | Projected distribution schedule; when does capital start returning? | "We'll distribute when the deal supports it" with no milestones; IRR quoted with no timing. |
| Q-FEE-03 (EQUITY-01, EQUITY-02, EQUITY-03) | Deal-by-deal or whole-of-fund? Clawback? Catch-up rate? | Deal-by-deal with high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." |
| Q-FEE-04 (EQUITY-04, EQUITY-05) | Pref rate before promote; cumulative and compounding? | Pref below 6% or absent; non-cumulative. |
| Q-FEE-02 (GEN-06) | Which providers are GP-affiliated, what they charge, benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. |
| Q-RISK-01 (GEN-09) | Debt maturity vs hold; refi or extension plan? | Maturity inside the hold; "we'll refinance" with no terms; no plan if refi is shut. |
| Q-RISK-02 (GEN-10) | Rate-cap expiry vs maturity; extension cost at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| Q-EXIT-02 (EQUITY-07) | Does the plan depend on a refi? Distributions if the refi isn't available? | Capital return needs a refi at lower rates; no fallback; "the refi market will reopen." |
| Q-MKT-01 (GEN-18) | Submarket supply and absorption behind the rent-growth assumption? | Metro-level optimism in place of submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| Q-LIQ-01 | Options if I need to exit before the term ends? | "A secondary market may develop"; "we'll try to accommodate"; silence. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-GP-04 (GEN-04) | Headcount and monitoring capacity vs AUM growth? | AUM multiplied while the team stayed flat; "we're lean and efficient" as the whole answer; no named asset manager. |
| Q-DIST-02 | Capital-call schedule; consequence of a missed call? | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| Q-LIQ-02 | K-1 delivery timing and history? | "As soon as we can"; a history of extensions that forced LPs to file late. |

## 9. Diligence Checklist

Third-party verification still needed after the GP answers:

- [ ] **PPM, LPA / operating agreement and subscription docs.** Reconcile the fees, waterfall, pref, clawback and term against what's verbally pitched.
- [ ] **Sponsor background and regulatory search.** Check principals for SEC / FINRA / state actions and investor litigation (`GEN-02`). If the manager is an RIA, check the fee disclosures in Form ADV Part 2.
- [ ] **Track-record verification.** Get realized-deal distribution statements or LP references on exited deals, not marketing tear sheets.
- [ ] **Asset-level evidence** for anything owned or under contract: rent comps, appraisal, T-12 tied to bank statements or audited financials.
- [ ] **Lender documents.** Loan term sheets or agreements: maturity, rate type, rate-cap terms and expiry, extension conditions.
- [ ] **Fund financials and administration.** Audited statements (if the fund has operating history), the third-party administrator and the auditor.
- [ ] **Feeder check.** Confirm whether the vehicle is direct or a wrapper over another sponsor's deals, and get both fee layers.
- [ ] **Own legal and tax review** before subscribing.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** No GP-behavior or structural RED fires on stated terms, so this isn't a Pass on the merits. There are hardly any terms to judge. But the essential disclosures for a multifamily equity vehicle are *substantially* absent (`01`): sponsor, strategy, hold, return basis, fees, waterfall, debt and track record. What's left is a marketing target, not a return story that can be screened.

**Biggest swing factor:** whether "15%+" is net-to-LP, and how much of it is leverage and exit pricing rather than in-place cash flow. The range runs from ~15% net (clears comfortably) to ~6% net (fails the lock-up hurdle and barely clears the 10yr Treasury) on assumptions alone. With institutional unlevered RE earning ~5%, almost all from income, the GP has to show where the other ~10 points come from.

**Who it might suit after a re-screen:** an accredited LP with $100k they can leave locked up for an unknown term (likely 5–10 years for this category). They'd also need to be comfortable with single-manager risk in a strategy with a 12-point outcome spread.

**What would have to be true to reach "Pursue":**
- **Net return.** Net-to-LP of roughly **≥9–11%** over a ~7-year term after all fees and promote (VNQ 4.92% + 400–600 bps), with clear margin over the 10yr Treasury (5.18%).
- **Return source.** Most of the return comes from in-place cash flow. The exit cap is at or above going-in, and a bear case leaves LP capital intact.
- **Debt.** Maturity sits at or beyond the hold, any floating-rate cap covers it, and the plan doesn't need a refi to return capital.
- **Waterfall and fees.** A pref of at least 6%, cumulative. Whole-of-fund waterfall, or deal-by-deal with a secured clawback. Affiliate fees disclosed and benchmarked.
- **GP.** Meaningful cash co-invest on pari-passu terms, plus a realized, net-to-LP multifamily track record.

**Re-screen list.** Send this back with:
1. The sponsor's name
2. Strategy and target markets
3. Return basis: net-to-LP IRR, equity multiple and cash-on-cash
4. Hold / term
5. Distribution schedule
6. Full fee schedule and waterfall
7. Debt terms and exit cap with sensitivity
8. GP co-invest
9. Realized track record
10. Whether the vehicle is a feeder
