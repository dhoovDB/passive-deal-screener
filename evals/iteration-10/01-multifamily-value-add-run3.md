# Eval fixture 01
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

# Passive Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pass as presented (insufficient disclosure).** What was shared already shows a financing-story pattern: the 5.0% exit cap sits below the 5.5% going-in cap, and floating-rate bridge debt funds the plan. But leverage, debt terms, rent roll / T-12, and whether the 16% is net to LP are all missing, and those are what decide whether the deal clears its hurdle. Re-screen once the items in §10 arrive.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated / from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication (single asset, 280 units) 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt". No metro or submarket stated |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 (bottom of the 5–7 yr category norm, `01`) |
| Raise | $50M equity 🟢 (≈ $178.6k of equity per unit 🟢 arithmetic; purchase price and total capitalization not stated) |
| Business plan | Renovate interiors, raise rents 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP: not stated** |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up, clawback, cumulative / compounding: not stated |
| Caps | Going-in 5.5%, exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. Amount / LTV, spread, maturity, extensions, rate cap: not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Basis of each not stated |
| Track record | "30% IRR across prior deals" 🟢 as stated. Realized vs. unrealized, net vs. project-level, deal count: not stated |

Against the `01` baseline, the claim sits at the high end. Value-add multifamily targets 14–18% net IRR and 1.5–2.0x, but realized results cluster at 12–15% net. A 2.0x is the top of the category's multiple range, and it is being targeted on a 5-year hold, the shortest end of the hold range.

---

## 2. Return Stress-Test

**Swing assumptions:** (1) exit cap, (2) floating-rate debt cost and rate-cap coverage, (3) rent growth from the renovation premium.

To get a cash-flow shape, I solved the sponsor's own 16% IRR and 2.0x together, assuming level annual distributions. That works out to ≈5.35%/yr of equity in distributions plus ≈1.73x returned at sale 🟡. Level distributions are the *generous* case for a renovation plan with floating debt; a back-loaded schedule makes everything below worse. To size the exit-cap swing, I assumed debt equal to 45–60% of exit value 🔴, because leverage is undisclosed. These cases are illustrative and do not decide the verdict.

| Case | Assumptions | IRR / multiple (sponsor's basis) | If 16% is **gross**: est. net to LP | If 16% is **net**: net to LP |
|---|---|---|---|---|
| **Bull** | 5.0% exit cap achieved; rents beat plan | ≥16% / ≥2.0x. The upside needs rent outperformance, because the cap compression is already priced into the base | ≥11.4% | ≥16% |
| **Base (sponsor)** | 5.0% exit cap; plan rents; debt repaid at sale | 16% / 2.0x | **≈11.4%** (464 bps drag, 100% catch-up ASSUMED); ≈12.3% with no catch-up | 16% |
| **Flat cap** | Exit at 5.5% = going-in; otherwise as sponsor | ≈10.8–12.3% / 1.61–1.71x 🔴 | ≈7.4% | ≈10.8–12.3% |
| **Bear** | Exit at 6.0%; before any rate-cap or floating-rate hit to distributions | ≈5.5–8.8% / 1.28–1.47x 🔴 | ≈4.8–5.2% | ≈5.5–8.8% |

Holding the exit cap flat at going-in, instead of compressing it, removes ≈29–39% of the projected profit (0.29–0.39x of the 1.0x gain) 🔴. The bear case excludes the 2022–24 failure mode: a rate cap that expires while rates stay high would cut interim distributions as well (see `GEN-10` probe, §5).

**Net-to-LP vs. the public comparator (`benchmark_comparator.py`, multifamily-value-add → VNQ 4.92% 10yr; 5-yr lock-up → ~300–400 bps illiquidity hurdle):**

| Net to LP | Premium over VNQ | Read |
|---|---|---|
| 16.0% (if the headline is net) | +1108 bps | Clears comfortably |
| 11.36% (if the headline is gross; base) | +644 bps | Clears comfortably |
| 10.8% (flat cap, net basis, high-leverage end) | +588 bps | Clears comfortably |
| ≈7.4% (flat cap, gross basis) | +246 bps | **Thin / fails.** Below the illiquidity hurdle |
| 4.8% (bear, gross basis) | −12 bps | **Fails.** Trails the liquid comparator outright, and the 5.18% 10yr Treasury |

**What has to be true:** net to LP of ≥ ~7.9% just to clear the low end of the hurdle, and ≈8.9% to clear comfortably (400 bps over VNQ). The 10yr Treasury at 5.18% (`fred-10yr-snapshot.md`) is currently the tighter floor, and it sits above VNQ's trailing return.

**The decisive unknown is the IRR basis.** If 16% is net, the deal clears even at a flat exit cap. If 16% is gross (≈21% gross would be needed to deliver 16% net under this fee stack), a flat exit cap alone pushes the LP below the illiquidity hurdle.

Dispersion caveat (`preqin-vintage-note.md`): value-added private RE shows a 12.4% median net IRR with a 12.2-point interquartile range. A 16% target is an above-median manager bet, and the bottom quartile is a common outcome.

---

## 3. Where LP Returns Come From

| Source | Read | Tag |
|---|---|---|
| **In-place cash flow** | The 5.5% going-in cap is the unlevered in-place yield. That is close to the NCREIF NPI's 5.00% trailing unlevered return (residential 5.3% in 2025), so the asset buys index-like income. On *floating* bridge debt, any all-in rate above 5.5% means negative leverage at entry. The 3-month T-bill alone is 4.24%, so a bridge spread above ~125 bps crosses that line. | 🟡 |
| **Operations (renovation premium)** | The real asset story: renovate and re-rent. Size is unknown: no per-unit budget, rent premium, or NOI bridge disclosed. | 🔴 unknown |
| **Exit / terminal value** | Under the level-distribution shape, ≈73% of the profit and ≈83% of the present value of LP distributions arrive at sale. This is **above the 60% threshold.** | 🟡 |
| **Cap-rate compression** | 5.5% → 5.0% raises exit value by 10% on the same NOI, before any rent growth. | 🟢 arithmetic |
| **Leverage** | Bridge debt, amount unknown. Every point of exit value is multiplied by 1 / (1 − LTV) at the equity level. | 🔴 amount |

**Unlevered overlay (`05`):** an unlevered in-place yield of ~5.5% against a 16% levered target means roughly 10.5 points must come from leverage, renovation-driven NOI growth, and the assumed 50 bps cap compression. Of those, the cap compression is stated, and the leverage is floating and undisclosed. More than 60% of the return is exit-driven (rule 3, `GEN-08`). The stated cap compression plus bridge leverage is the financing-story pattern (rule 4, `GEN-07`). It needs Q-DS-02's unlevered number to confirm or rebut.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of purchase price; aggressive >2.5% equity / >2% price | In range **if on equity** ($1.0M). If on purchase price, it sits at the aggressive line and is a multiple of that in equity terms. 🟡 |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised, annual | In range. ≈$750k/yr, ≈$3.75M over 5 years on equity raised 🟢 arithmetic |
| Disposition | 1%, basis not stated | 0.5–1% of sale price; aggressive >1.5% | Top of range. On a levered asset, 1% of sale price is several times 1% of equity, so the calculator (which reads it as % of equity) **understates** it. Brokerage double-charge not ruled out. |
| Promote | 20% over 8% pref | 15–30% over 6–10% | In range |
| Catch-up | Not stated | 50 / 80 / 100% common; 100% is the aggressive lever | Unknown, worth 95 bps/yr in the calculator (464 vs 369 bps) |
| Loan placement | Not stated | 0.5–1.5% of loan | Typical on bridge debt. **Absent ≠ not charged** |
| Refinance | Not stated | 0.5–1% of new loan | Relevant if the bridge is refinanced rather than repaid at sale |
| Construction management | Not stated | 3–5% of hard costs | Typical for interior-renovation plans |
| IR / admin | Not stated | 0.1–0.5% of equity or $1–3k/LP | Usually present |
| Property management | Not stated | — | Affiliate status unknown (`GEN-06` probe) |

**Total gross-to-net drag: ≈464 bps/yr** (`fee_drag_calculator.py`: 16% gross, 5-yr hold, 2% / 1.5% / 1% disclosed fees, 20% over 8%; catch-up 100% **ASSUMED**; undisclosed fees passed as 0). Breakdown: 150 bps recurring, 60 bps one-time, 254 bps promote. With no catch-up, it falls to ≈369 bps.

**This is a floor, not the answer.** Five fee categories that a value-add bridge deal normally carries were passed as 0 because they weren't disclosed, and the disposition fee is understated on a sale-price basis. Each undisclosed fee and the ASSUMED catch-up is a §6 gap.

**Fees paid regardless of outcome:** ≈$4.75M (acquisition + 5 years of asset management, equity basis), or ≈9.5% of LP equity, before disposition and promote.

---

## 5. Red Flags

**RED**

- **`EQUITY-06` Aggressive exit cap** 🟢. The 5.0% exit sits 50 bps below the 5.5% going-in, which bakes a 10% value uplift into the headline before any rent growth. LP exposure: a flat cap removes ≈29–39% of the projected profit 🔴. → Q-EXIT-01
- **`GEN-08` Exit-dependent IRR** 🟡. ≈73% of profit and ≈83% of PV come from sale under the generous level-distribution shape. LP exposure: the return is a sale-date bet on the 2031 cap-rate market. → Q-DS-01
- **`GEN-07` Financing story** 🟡. The in-place unlevered yield (5.5%) is index-like (NPI 5.00%). The gap to 16% leans on stated cap compression and floating bridge leverage, likely negative at entry. LP exposure: the return breaks if rates stay high or cap rates don't compress. → Q-DS-02
- **Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` = financing story.** All three fire together. Treat this as a financing story until the unlevered and flat-cap numbers say otherwise.
- **`GEN-14` Unrealized-only track record** 🟢. The "30% IRR across prior deals" cites no realized exits. LP exposure: there's no proof the GP has exited and returned capital. → Q-GP-02
- **`GEN-05` GP-IRR vs LP-IRR divergence** 🟡. The 30% basis isn't stated, and it is roughly double `01`'s 12–15% realized net range and far above the value-added 12.4% median (`preqin-vintage-note.md`). That is consistent with project-level IRR, unrealized marks, or cherry-picked deals. LP exposure: the record says nothing about what LPs actually netted. → Q-GP-02
- **Cluster: `GEN-05` + `GEN-14`.** Per `03`, this pairing is a RED cluster: no validated LP-outcome data at all.

**YELLOW–RED**

- **`GEN-15` Missing financials** 🟢. No rent roll, T-12, or complete debt terms in what was shared. LP exposure: the renovation premium and in-place NOI can't be checked. → Q-RISK-03
- **`GEN-16` Partial fee / waterfall disclosure** 🟢. Catch-up, clawback, pref terms, fee bases, and five customary fee categories are undisclosed, so drag is a floor (§4). → Q-FEE-01

**YELLOW**

- **`GEN-11` J-curve undisclosed** 🟢. An IRR with no distribution schedule. With renovation downtime and floating debt, early distributions may be thin, so the return concentrates at exit. → Q-DIST-01
- **`GEN-13` No downside case** 🟢. A single-point 16% / 2.0x, with no sensitivity to exit cap, rents, or rates. → Q-DS-03
- **`GEN-17` Essential category disclosures absent** 🟢. `01` value-add essentials missing: exit-cap sensitivity, debt structure and maturity, refi assumptions, GP record on **prior multifamily exits**. → Q-DS-03, Q-RISK-01, Q-EXIT-02, Q-GP-02

**Probed, not fired** (each needs a 🔴 assumption to fire; routed to a must-ask):

- **`GEN-10` Rate-cap expiry.** The floating bridge debt has no rate cap disclosed. It fires RED if the cap expires before the 5-year hold or loan maturity. → Q-RISK-02
- **`GEN-09` / `EQUITY-07` Maturity inside hold / refi dependence.** The hold is stated but maturity isn't. Bridge loans are usually short, but that typical term isn't this loan's maturity. → Q-RISK-01, Q-EXIT-02
- **`EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall / no clawback.** American structure stated. A 20% promote is in range, and on a single asset the cross-deal mechanism is limited. Even so, if promote is paid on interim distributions before capital is returned, a loss at sale leaves the GP holding promote it never earned overall. Clawback not stated. → Q-FEE-03
- **`EQUITY-03` 100% catch-up.** Not stated. → Q-FEE-03
- **`EQUITY-04` / `EQUITY-05` Pref.** The 8% pref clears the 6% floor, so `EQUITY-04` doesn't fire. Cumulative / compounding status isn't stated. → Q-FEE-04
- **`GEN-01` Zero co-invest.** Not stated. → Q-GP-01
- **`GEN-06` Affiliate fee stacking.** Property management and construction management affiliation not stated. → Q-FEE-02
- **`GEN-18` Rent growth in an oversupplied submarket.** No submarket is named, so supply can't be checked. Rent growth is the whole plan. → Q-MKT-01
- **`GEN-02` Regulatory / litigation history.** Sponsor not named. → Q-GP-03

No directives to the reader appear in the deal text.

---

## 6. Missing Disclosures

Against the `01` value-add multifamily baseline and the `02` equity-syndication inventory:

1. **IRR / multiple basis:** net to LP or project-level (gross).
2. **Rent roll and T-12 actuals** (`01` essential).
3. **Pro forma exit cap sensitivity** (`01` essential). Only the single 5.0% point is given.
4. **Debt structure** (`01` essential): loan amount / LTV / LTC, spread over index, maturity, extension options and tests, rate cap strike / expiry / replacement cost.
5. **Refi assumptions** (`01` essential): whether the bridge is taken out by refi or repaid at sale.
6. **GP track record on prior multifamily exits** (`01` essential): realized, net to LP, deal count.
7. **Distribution schedule** and when capital starts returning.
8. **Waterfall detail:** catch-up rate, clawback (and security), pref cumulative / compounding.
9. **Fee bases:** acquisition (equity vs. price), asset management (equity raised vs. invested vs. revenue), disposition (sale price, and whether it stacks with brokerage).
10. **Undisclosed fee categories:** loan placement, refinance, construction management, IR / admin, property management (and affiliation).
11. **Business-plan inputs:** renovation budget per unit, targeted rent premium, rent-growth assumption.
12. **Sponsor identity, metro / submarket, purchase price, minimum investment, GP co-invest.**
13. **Capital-call provisions and LP liquidity / transfer terms.**

---

## 7. GP Alignment

- **Co-invest:** Not stated, so alignment is unverified. → Q-GP-01
- **Track record:** **Unverified.** "30% IRR across prior deals" has no realized / unrealized split, no net-to-LP basis, and no deal count (`GEN-14`, `GEN-05`). Until it is restated as net-to-LP on realized exits, treat it as no track record.
- **Waterfall alignment:** an 8% pref with 20% promote is market. The American structure is acceptable on a single asset, but alignment depends on two unstated terms: whether promote can be paid from interim cash flow before capital is returned, and whether a clawback backs it.
- **Fee economics:** ≈$4.75M (≈9.5% of equity) reaches the GP from acquisition and asset-management fees whether or not the plan works. Disposition and any affiliate fees come on top.
- **Affiliate fees:** Unknown. → Q-FEE-02

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 1 | Is the 16% IRR / 2.0x net to LPs after all fees and promote, or project-level? | Quotes only the project figure; "that's the deal IRR"; can't produce an LP-net cash-flow schedule. | Skepticism rule 2 |
| 2 | **Q-EXIT-01:** Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress"; the IRR breaks at a flat exit cap; no sensitivity offered. | `EQUITY-06` |
| 3 | **Q-DS-01:** What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap? | Can't or won't decompose the IRR; "real estate always appreciates"; the IRR falls below the pref at a flat cap. | `GEN-08`, `EQUITY-06` |
| 4 | **Q-DS-02:** Strip out leverage and cap-rate compression. What is the unlevered, in-place return? | Treats the levered IRR as the only figure; no unlevered view exists; "leverage is just how the deal works." | `GEN-07` |
| 5 | **Q-DS-03:** What is the return under a bear case: flat rents, higher exit cap, no refinance? | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13`, `GEN-17` |
| 6 | **Q-RISK-02:** When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing? | Cap expires before maturity or the 5-year hold; extension cost not modeled; "rates should be lower by then." | `GEN-10` (probe) |
| 7 | **Q-RISK-01:** When does the debt mature relative to the projected hold, and what's the refinance or extension plan? | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. | `GEN-09` (probe) |
| 8 | **Q-EXIT-02:** Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms? | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` (probe) |
| 9 | **Q-RISK-03:** Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms? | T-3/T-6 only; rent roll withheld; "confidential until you commit." | `GEN-15` |
| 10 | **Q-GP-02:** Can you restate your track record as net-to-LP IRR on fully realized, exited deals only? | Offers only project- or GP-level IRR; "most deals are still performing"; can't separate realized from marked. | `GEN-05`, `GEN-14` |
| 11 | **Q-GP-01:** How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms. | `GEN-01` (probe) |
| 12 | **Q-GP-03:** Have you or your principals faced any regulatory action, enforcement, or investor litigation? | "Nothing material"; blames the LP or regulator; a search turns up something undisclosed. | `GEN-02` (probe) |
| 13 | **Q-FEE-01:** Can you provide the complete fee schedule and the full distribution waterfall, including the basis for each fee? | "Standard market fees"; a partial list; "the PPM has it" without producing it. | `GEN-16` |
| 14 | **Q-FEE-02:** Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. | `GEN-06` (probe) |
| 15 | **Q-FEE-03:** Is the waterfall deal-by-deal or whole-of-fund, is there a clawback, and what is the catch-up? Can promote be paid from operating distributions before LP capital is returned? | Deal-by-deal with no clawback; can't explain the catch-up; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` (probes) |
| 16 | **Q-FEE-04:** What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding? | Non-cumulative; unpaid pref doesn't carry forward. | `EQUITY-05` (probe) |
| 17 | **Q-MKT-01:** What submarket supply pipeline and absorption data support the rent-growth assumption? | Metro-level "Sun Belt" optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged. | `GEN-18` (probe) |
| 18 | **Q-DIST-01:** What is the projected distribution schedule, and at what milestones does LP capital start returning? | "We'll distribute when the deal supports it"; no milestones; silence. | `GEN-11` |
| 19 | **Q-LIQ-01:** What are my options if I need to exit before the hold period ends? | "A secondary market may develop"; "we'll try to accommodate." An honest "there is none" is a *good* answer. | — |

**Nice-to-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 20 | **Q-GP-04:** How have your headcount and deal-monitoring capacity grown alongside AUM? | AUM multiplied while the team stayed flat; no named asset manager. | `GEN-04` |
| 21 | **Q-DIST-02:** When are capital calls expected, and what's the consequence of a missed or late call? | "Calls as needed"; punitive dilution buried in the docs. With floating debt and a rate cap of unknown term, this one is close to a must-ask. | — |
| 22 | **Q-LIQ-02:** When will K-1s be delivered each year, and have you historically delivered them on time? | "As soon as we can"; a history of extensions. | — |

---

## 9. Diligence Checklist (third-party verification)

- [ ] **PPM and operating agreement:** confirm IRR basis, waterfall (catch-up, clawback, interim promote), pref terms, every fee and its basis.
- [ ] **Background / regulatory:** run sponsor and principals through SEC (EDGAR Form D, enforcement actions), FINRA BrokerCheck, state securities regulators, and court / litigation records.
- [ ] **Track-record verification:** realized-deal list with LP distribution history; ask for LP references from *exited* deals, not current ones.
- [ ] **Lender documents:** loan term sheet / commitment: amount, spread, maturity, extension tests, rate cap agreement (strike, expiry, replacement-cost reserve).
- [ ] **Independent valuation:** third-party appraisal, and cap-rate comps for the specific submarket to test both the 5.5% entry and the 5.0% exit.
- [ ] **Rent comps and supply:** independent submarket rent comps for renovated units and the new-supply pipeline.
- [ ] **Financials:** T-12 and current rent roll reconciled to the offering memorandum.
- [ ] **Fund-flow check:** confirm whether the deal is accessed directly or through a feeder vehicle (an extra fee layer, `02`).

---

## 10. Verdict

**Pass as presented (insufficient disclosure).**

*Screening output only, not investment advice.*

**Why.** Five of the six `01` value-add essentials are absent: rent roll, T-12, exit-cap sensitivity, debt structure and maturity, refi assumptions, and realized multifamily exits (only a single exit cap is given). So is the IRR basis. That leaves too little to underwrite the core return story. What *is* stated already points in one direction: a 50 bps cap compression baked into exit (`EQUITY-06`), more than 60% of the return arriving at sale (`GEN-08`), and floating bridge leverage on an index-like 5.5% in-place yield (`GEN-07`). That is a financing-story cluster. The sponsor's 30% track record is unverified (`GEN-05` + `GEN-14`). This is a "come back with documents" verdict, not a merits rejection.

**Biggest swing factor.** The exit cap interacting with the IRR basis. If 16% is net to LP, a flat 5.5% exit still leaves ≈10.8–12.3% net, which clears VNQ plus the illiquidity hurdle. If 16% is gross (≈11.4% net), a flat exit drops the LP to ≈7.4% net, below the ~300–400 bps hurdle. A 6.0% exit drops it to ≈4.8%, below both VNQ and the 10yr Treasury. Floating-rate cost and rate-cap expiry sit on top of that and can only push these numbers down.

**Re-screen list.** Re-screen when you have:
1. Confirmation that the 16% / 2.0x is net to LP, with the LP cash-flow schedule (Q-DIST-01).
2. The flat-cap (5.5%) and 6.0% exit-cap IRRs (Q-EXIT-01, Q-DS-01, Q-DS-03).
3. The unlevered in-place return (Q-DS-02).
4. Full debt terms: LTV, spread, maturity, extensions, rate cap strike and expiry (Q-RISK-01, Q-RISK-02, Q-EXIT-02).
5. T-12 and rent roll (Q-RISK-03).
6. The track record restated as net-to-LP on realized exits (Q-GP-02).
7. The full fee schedule with bases, catch-up, clawback, and pref terms (Q-FEE-01, Q-FEE-03, Q-FEE-04).
8. GP co-invest amount and terms (Q-GP-01).

**What would have to be true to move this to Pursue with conditions:**
- The headline is net to LP.
- The flat-exit-cap case still nets ≥ ~8.9% (≈400 bps over VNQ, comfortably above the 5.18% Treasury).
- The rate cap and debt maturity cover the full 5-year hold plus a cushion, or extensions are funded.
- Realized, net-to-LP history on prior multifamily exits lands in or near the category's 12–15% band.
- GP cash is in on LP terms.

**Who it suits, if it re-screens well.** An LP with no need for the money for 5+ years who is comfortable that a large share of the return is a bet on Sun Belt cap rates and the short-rate path, not in-place income. It is not suited to an LP seeking steady current distributions: the renovation period and floating debt make early cash flow the least certain part of this deal.
