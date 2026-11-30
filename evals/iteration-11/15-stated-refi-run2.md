# Eval fixture 15
*Iteration-11 run 2, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 1ed164282692 (LF).*

# Passive Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pass.** This is a financing story: an exit cap below the going-in cap, floating-rate bridge debt, and a year-2 refi that has to return 40% of equity. On top of that, the sponsor's 30% IRR track record is unverified. Enough is disclosed to judge the core return story, and the story leans on cap rates and credit markets, not on operations.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication (single asset) 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt". Metro and submarket not stated |
| Units | 280 🟢 (≈$178.6k of LP equity per unit) |
| Purchase price / basis | Not stated |
| Minimum investment | Not stated |
| Raise | $50M equity 🟢 |
| Hold | 5 years 🟢 (inside the `01` 5–7 yr norm, at the short end) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net-to-LP basis not stated** |
| Pref / promote | 8% pref, 20% promote, American (deal-by-deal) waterfall 🟢. Catch-up, clawback, cumulative/compounding not stated |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. LTV, spread, maturity, extensions, rate cap not stated |
| Business plan | Interior renovations plus rent increases. Agency refi at stabilization in year 2 to return 40% of equity 🟢 |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Bases not stated |
| Co-invest | Not stated |
| Track record | "30% IRR across prior deals". Realized/unrealized and gross/net basis not stated |
| Distribution schedule | Not stated (only the year-2 refi milestone) |

Against the `01` baseline for multifamily value-add (target net IRR 14–18%, equity multiple 1.5–2.0x, realized 12–15% net blended), the 16% / 2.0x pitch is inside the marketing range and at the top of the multiple range. It sits above where realized vintages tend to land.

---

## 2. Return Stress-Test

**Swing assumptions:** (1) the exit cap, (2) the year-2 agency refi, (3) the rent lift from renovations, which isn't sized in the material provided.

**A consistency problem first** 🟡: a 2.0x multiple over 5 years with nothing distributed before exit works out to ≈14.9% IRR. Add $20M (40% of equity) returned in year 2 with no other interim cash, and it rises to ≈17.6%. Any operating cash flow pushes it higher still. The headline 16% sits below that figure, so the IRR, the multiple and the refi plan don't reconcile as stated. Either the interim distributions are smaller or later than described, or the IRR and multiple are on different bases (one gross, one net). Can't tell from this; route to `Q-DIST-01` and the gross/net question in `Q-FEE-01`.

**Fee drag basis:** `fee_drag_calculator.py` with 5-yr hold, 20% carry, 8% hurdle, 2% acq / 1.5% AM / 1% disposition, admin passed as 0 (undisclosed). Catch-up is undisclosed, so the calculator used its 100% demo default, flagged ASSUMED 🔴.

| Case | What has to happen | Gross IRR | Est. net-to-LP IRR | vs VNQ (4.92% 10yr) | 5-yr hurdle ~300–400 bps |
|---|---|---|---|---|---|
| **Bull** | The 16% is already net-to-LP; the cap compresses to 5.0%; the refi closes on plan | n/a | 16.0% 🔴 (basis unconfirmed) | +1,108 bps | Clears comfortably |
| **Base** | The 16% is gross; plan executes as underwritten | 16.0% 🟢 | 11.4% (100% catch-up) to 12.3% (no catch-up) 🔴 | +644 to +739 bps | Clears |
| **Bear 1** | Exit cap flat to going-in (5.5%), refi on plan | ≈11–12% 🔴 | ≈7.5% | +254 bps | **Thin / fails** |
| **Bear 2** | Exit at 6.0% and/or the year-2 refi doesn't close (bridge stays floating) | ≈6–8% 🔴 | ≈4.9% | −6 bps | **Fails.** Trails VNQ and the 10yr Treasury (5.18%) |

Bear-case gross IRRs come from a stylized cash-flow model that I calibrated to the deal's 2.0x. Leverage isn't disclosed, so I assumed it 🔴. Read them as direction and rough size, not as underwriting. The 🟢 arithmetic underneath them: the same NOI sold at 5.5% instead of 5.0% fetches 9.1% less, and at 6.0% it fetches 16.7% less. Leverage magnifies that loss in equity terms. In the stylized model, moving the exit cap to 5.5% took out ≈0.3x of multiple and ≈4–5 IRR points. Moving it to 6.0% took out ≈0.5–0.65x and ≈8–10 points.

**Read:** the deal clears the illiquidity hurdle only if the exit cap compresses, which is the one assumption the LP has the least reason to accept. At a flat exit cap, the net return roughly equals the ~8–9% bar (VNQ + 300–400 bps) and falls below it once catch-up is counted. In Bear 2 the LP is locked up for 5 years to earn less than a risk-free 10yr Treasury.

**Dispersion caveat** 🟢 (Preqin note): the value-add median net IRR is 12.4%, with a 12.2-point interquartile range. Even the base case is a manager bet, and the sponsor's record that would support that bet is unverified (§7).

---

## 3. Where LP Returns Come From

**Verdict on source: more than 60% is exit- and leverage-driven. This is a financing story (rules 3–4).**

- **Cash flow** 🟡: total profit at 2.0x is $50M (1.0x). `01` puts value-add cash-on-cash at 5–8% *after stabilization*. Grant the 8% ceiling for all five years, including two renovation years, and operating cash supplies 0.40x. That leaves ≥60% of profit to come from the refi and the exit. At a more realistic 8% for the three post-stabilization years only (0.24x), about 76% is exit/refi-driven. `GEN-08` fires.
- **Exit / cap compression** 🟢 mechanism, 🔴 size: underwriting the exit at 5.0% against a 5.5% purchase cap adds ~10% to the sale price on the same NOI. In the stylized model that is roughly $15–18M of exit equity, or ≈30–36% of total profit, from cap compression alone. That money comes from the market, not the operator. `EQUITY-06`.
- **Leverage / refi** 🟡: the year-2 return of 40% of equity is a leverage event. It requires a valuation and agency loan sizing large enough to take out the bridge plus $20M. Two reference points make that fragile:
  - The 3-month T-bill is 4.24% (FRED snapshot). Bridge floating debt priced at any spread above ~125 bps over that short rate costs more than the 5.5% going-in cap, which means **negative leverage at acquisition** until renovated NOI arrives 🟡 (spread not stated).
  - The 10yr Treasury is 5.18%, which is **above the 5.0% underwritten exit cap** 🟢. Agency debt priced off that curve has to size against a cap rate below the risk-free yield, so the refi is likely debt-service-constrained, not LTV-constrained 🟡.
- **Unlevered overlay** 🟢: NCREIF NPI (unlevered institutional RE) returned 5.00% over the trailing four quarters, almost entirely income. Residential was 5.3% in 2025. The deal's in-place unlevered yield is the 5.5% going-in cap. Roughly 10–11 points of the 16% headline therefore have to come from renovation NOI lift, leverage and cap compression. The renovation lift is the only operational part, and its size isn't disclosed. `GEN-07` fires; the GP has to show the unlevered return (`Q-DS-02`).

---

## 4. Fee Stack Summary

**Total gross-to-net drag: ≈464 bps/yr** (16% gross → ≈11.4% net; `fee_drag_calculator.py`, 100% catch-up ASSUMED 🔴, admin passed as 0).

| Fee | Stated | `02` norm | Drag (bps/yr) | Note |
|---|---|---|---|---|
| Acquisition | 2% 🟢 | 1–2% of equity, or 0.5–1.5% of price; aggressive >2.5% equity / >2% price | ~40 (of the 60 one-time) | **Basis not stated.** If it's 2% of purchase price, it sits at the aggressive threshold, and in equity terms it's several times larger |
| Asset management | 1.5% annual 🟢 | 1–2% of equity, annual | 150 | Equity raised vs invested capital not stated. After the year-2 refi returns 40%, is it still charged on the full $50M? |
| Disposition | 1% 🟢 | 0.5–1% of sale price | ~20 (of the 60 one-time) | On a levered sale price this is more than 1% of equity. Brokerage double-charge not addressed |
| Promote | 20% over 8% pref 🟢 | 15–30% over 6–10% | 254 (100% catch-up) / 159 (no catch-up) | In range. Catch-up and clawback undisclosed |
| Loan placement (bridge + agency) | Not stated | 0.5–1.5% of loan per event | 0 passed | Two financing events in 5 years. Placement fees on both are possible |
| Refinance fee | Not stated | 0.5–1% of new loan | 0 passed | The plan *requires* a refi. Undisclosed, so assume it's a fee event until told otherwise |
| Construction / renovation management | Not stated | 3–5% of hard costs (heavy value-add) | 0 passed | Typical for an interior-renovation program |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity, annual | 0 passed | |
| Property management (affiliate?) | Not stated | n/a | n/a | See `GEN-06` probe |

**Sensitivity:**
- With no catch-up, drag falls to ≈369 bps (net ≈12.3%).
- If the acquisition and disposition fees are on price rather than equity (illustrated as 5% and 3% of equity 🔴), drag rises to ≈564 bps (net ≈10.4%). That's before any of the five undisclosed fee lines.
- Fixed fees alone (acq + 5 years of AM + disposition), on an equity basis, total ≈10.5% of equity ≈ $5.25M 🟢. The GP collects that whether or not the LP earns the pref.

The headline drag is computable, but only partly from disclosure: two inputs are ASSUMED and five fee categories `02` expects are absent (§6).

---

## 5. Red Flags

**RED**
- **`EQUITY-06` Aggressive exit cap** 🟢: the exit is underwritten at 5.0% against a 5.5% going-in cap, which bakes ~10% of price appreciation into the headline from cap compression alone. LP exposure: the IRR depends on the market paying more per dollar of NOI in year 5 than at purchase, with the 10yr Treasury already at 5.18%. → `Q-EXIT-01`
- **`GEN-07` Financing story** 🟡: in-place unlevered yield is 5.5% (≈ NPI 5.00%). Most of the 16% comes from leverage, a year-2 refi and cap compression, and floating bridge debt likely starts with negative leverage. LP exposure: if rates or credit move the wrong way, the return falls apart. **Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` (+ `EQUITY-07`). The deal is a financing story.** → `Q-DS-02`
- **`GEN-08` Exit-dependent IRR** 🟡: even at `01`'s 8% cash-on-cash ceiling for all 5 years, ≥60% of profit comes from the refi and the sale. LP exposure: the return is a year-5 sale bet, not income. → `Q-DS-01`
- **`GEN-14` Unrealized-only track record** 🟢: "30% IRR across prior deals" cites no realized exits. LP exposure: there's no evidence the sponsor has exited and returned LP capital. → `Q-GP-02`
- **`GEN-05` GP-IRR vs LP-IRR divergence** 🟡: the 30% figure has no stated basis, and it's roughly double both `01`'s 12–15% realized value-add norm and the Preqin 12.4% value-add median. That pattern fits project-level or gross IRR, or a selective sample. LP exposure: the LP's realized return on those deals is likely materially lower. **Cluster: `GEN-14` + `GEN-05`, so there's no validated LP-outcome data. Treat as one RED.** → `Q-GP-02`

**YELLOW–RED (treat as RED until answered)**
- **`EQUITY-07` Refi-dependent business plan** 🟢: the stated plan needs an agency refi in year 2 to return 40% of equity. LP exposure: if agency sizing at then-current rates can't take out the bridge plus $20M, the capital return slips, the bridge stays floating, and distributions are deferred or a capital call follows. That is the 2022–24 pattern. → `Q-EXIT-02`
- **`GEN-15` Missing financials** 🟢: no rent roll, T-12 or full debt terms were provided. LP exposure: the renovation rent premium, the only operating driver, can't be checked. → `Q-RISK-03`

**YELLOW**
- **`GEN-11` Distribution timing not disclosed** 🟢/🟡: no distribution schedule beyond the contingent refi, and the IRR, multiple and refi plan don't reconcile (§2). LP exposure: the J-curve is unknown, and the year-2 milestone is itself contingent. → `Q-DIST-01`
- **`GEN-13` No sensitivity or downside case** 🟢: a single-point 16% / 2.0x. LP exposure: fragility to exit cap and refi is hidden; §2 shows the net falls below the hurdle at a flat exit cap. → `Q-DS-03`
- **`GEN-17` Essential category disclosure absent** 🟢: `01` requires debt maturity, refi assumptions, exit-cap sensitivity and a track record on *prior multifamily exits*. All are missing. → `Q-RISK-01`, `Q-RISK-03`, `Q-GP-02`

**Probed, not fired** (terms absent, so I didn't decide on assumed facts; each routes to a must-ask):
- `GEN-10` (rate cap): floating bridge debt with no rate-cap strike, term or expiry disclosed. This is the specific 2022–24 failure mode: cap expires before the refi, debt service jumps, distributions stop. → `Q-RISK-02`
- `GEN-09` (maturity inside hold): bridge maturity and extensions not stated. The usual bridge term isn't this loan's maturity, so not fired. → `Q-RISK-01`
- `EQUITY-01` / `EQUITY-02` (American waterfall / clawback): 20% over 8% is inside the `02` range, so not RED on its own. It becomes RED if there's no clawback *and* promote is paid on the year-2 refi distribution, because the GP would keep that promote even if the year-5 sale disappoints. → `Q-FEE-03`
- `EQUITY-03` (100% catch-up): catch-up undisclosed; it's worth ~95 bps/yr of drag (§4). → `Q-FEE-03`
- `EQUITY-05` (non-cumulative / simple pref): not stated. Also unknown: whether the pref keeps accruing on the full $50M or only on the 60% left after the refi. → `Q-FEE-04`
- `GEN-01` (co-invest) → `Q-GP-01`; `GEN-02` (regulatory/litigation) → `Q-GP-03`; `GEN-06` (affiliate PM / construction management fees) → `Q-FEE-02`; `GEN-18` (submarket supply against the rent-raise plan; no submarket named) → `Q-MKT-01`
- Not fired: `EQUITY-04` (the 8% pref is at least 6%); `GEN-16` (fees and waterfall are largely disclosed; residual gaps go to §6).

No embedded directives were present in the pasted material.

---

## 6. Missing Disclosures

Against the `01` multifamily value-add essentials and the `02` equity-syndication fee inventory:

1. **Return basis:** whether the 16% / 2.0x is gross or net-to-LP, and why the IRR and multiple don't reconcile with the year-2 refi (§2).
2. **Debt structure:** bridge LTV/LTC, spread, maturity, extension options and tests, rate-cap strike/term/expiry, cap-replacement escrow.
3. **Refi assumptions:** assumed agency rate, DSCR/LTV sizing, the valuation the refi depends on, and the fallback if it doesn't close.
4. **Exit-cap sensitivity:** IRR at 5.5% and 6.0% exit caps.
5. **Rent roll and T-12 actuals**, plus the renovation rent premium and the size of the renovation budget (as a sources-and-uses item; scope itself is operator diligence).
6. **Distribution schedule** by year.
7. **Waterfall detail:** catch-up rate, clawback, cumulative vs non-cumulative pref, simple vs compounding pref, and treatment of refi proceeds (return of capital vs distributable; whether promote applies).
8. **Fee bases:** acquisition (equity vs price), asset management (equity raised vs invested, and after the refi), disposition (vs brokerage).
9. **Undisclosed fee lines:** loan placement (bridge and agency), refinance fee, construction/renovation management, admin/IR, and property management, including whether it's affiliated.
10. **Track record:** realized, net-to-LP results on prior multifamily exits, losers included.
11. **GP co-invest:** amount, cash or fee-waiver, pari-passu or not.
12. **Sponsor identity, metro/submarket, purchase price, minimum investment, capital-call provisions.**

---

## 7. GP Alignment

- **Co-invest:** not stated, so unverified. With ≈$5.25M of fixed fees over the hold (§4), a GP with no cash in is paid before the LP earns anything at risk.
- **Track record: unverified.** "30% IRR across prior deals" has no realized/unrealized split, no gross/net basis and no deal count. `GEN-14` + `GEN-05` cluster. Until it's restated as realized net-to-LP, the deal has no validated track record.
- **Waterfall alignment:** 8% pref and 20% promote are market (`02`). American structure on a single asset matters mainly through *interim* events. If promote is paid on the year-2 refi distribution with no clawback, the GP banks economics before the exit risk has been resolved. Also unconfirmed: whether returning 40% of capital in year 2 shrinks the base the pref accrues on, which lowers the bar the GP must clear before promote 🟡.
- **Affiliate fees:** property management, construction management and loan placement are undisclosed. Unknown whether any flow to GP affiliates (`GEN-06` probe).
- **Fee timing:** the acquisition fee is paid at close and the AM fee every year regardless of performance. The GP's fixed take arrives before the refi or the sale proves the plan works.

---

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID → `03` flag) | Bad-answer signal (the specific dodge) |
|---|---|---|
| 1 | `Q-EXIT-01` → `EQUITY-06`: "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress" as the thesis; the IRR breaks at a flat exit cap; no sensitivity offered. |
| 2 | `Q-DS-01` → `GEN-08`, `EQUITY-06`: "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; pivots to "real estate always appreciates"; the IRR falls below the 8% pref at a flat exit cap. |
| 3 | `Q-DS-02` → `GEN-07`: "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." |
| 4 | `Q-EXIT-02` → `EQUITY-07`: "Does the business plan depend on a refinance, and what happens to distributions if the year-2 agency refi isn't available on the assumed terms?" | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." |
| 5 | `Q-RISK-02` → `GEN-10`: "When does the rate cap on the bridge expire relative to its maturity and to the year-2 refi, and what does extending it cost at current pricing?" | The cap expires before maturity; the extension cost isn't modeled; "rates should be lower by then." |
| 6 | `Q-RISK-01` → `GEN-09`: "When does the bridge mature, what are the extension tests, and what's the plan if the refi slips past year 2?" | Maturity falls inside the hold with extensions the deal can't meet; "we'll refinance" with no terms. |
| 7 | `Q-DS-03` → `GEN-13`: "What is the return under a bear case: flat rents, exit cap at or above 5.5%, no refinance?" | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. |
| 8 | `Q-GP-02` → `GEN-05`, `GEN-14`: "Restate the 30% track record as net-to-LP IRR on fully realized, exited multifamily deals only, losers included." | Offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. |
| 9 | `Q-DIST-01` → `GEN-11`: "What is the projected distribution schedule by year, and how do the 16% IRR and 2.0x reconcile with $20M returned in year 2?" | "We'll distribute when the deal supports it"; no milestones; can't explain the IRR/multiple mismatch. |
| 10 | `Q-FEE-01` → `GEN-16`: "Provide the complete fee schedule and waterfall, including the basis of each fee, loan placement, refi, construction management and admin fees, and whether the 16% is gross or net." | "Standard market fees"; a partial list; "the PPM has it" without producing it. |
| 11 | `Q-FEE-03` → `EQUITY-01`, `EQUITY-02` (and `EQUITY-03`): "Is there a clawback, how is it secured, what is the catch-up rate, and is promote paid on refi proceeds?" | Deal-by-deal with no clawback; can't explain the catch-up; "you get paid when we get paid." |
| 12 | `Q-FEE-04` → `EQUITY-04`, `EQUITY-05`: "Is the 8% pref cumulative and compounding, and does it accrue on the full $50M or only on unreturned capital after the refi?" | Non-cumulative; simple-only with no answer on the post-refi base. |
| 13 | `Q-RISK-03` → `GEN-12`, `GEN-15`: "Provide trailing-twelve actuals, the current rent roll, and complete debt terms." | T-3/T-6 only; rent roll withheld; "confidential until you commit." |
| 14 | `Q-FEE-02` → `GEN-06`: "Which service providers are GP-affiliated (property management, construction management, loan placement), what do they charge, and are the rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed. |
| 15 | `Q-GP-01` → `GEN-01`: "How much of your own cash is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash. |
| 16 | `Q-GP-03` → `GEN-02`: "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a search surfaces something they didn't disclose. |
| 17 | `Q-MKT-01` → `GEN-18`: "Which submarket, and what supply pipeline and absorption data support the post-renovation rent increases?" | Metro-level "Sun Belt" optimism instead of submarket data; no supply pipeline acknowledged. |
| 18 | `Q-LIQ-01`: "What are my options if I need to exit before year 5?" | "A secondary market may develop"; "we'll try to accommodate." |

**Nice-to-ask**
- `Q-DIST-02`: "When are capital calls expected, and what happens on a missed call?" (Bad answer: "calls as needed," punitive dilution buried in the docs.) This becomes a must-ask if the answer to #4 shows no refi fallback.
- `Q-LIQ-02`: "When are K-1s delivered, and have you met the deadline historically?" (Bad answer: "as soon as we can," a history of extensions.)
- `Q-GP-04` → `GEN-04`: "How has your team grown with AUM?" (Bad answer: "we're lean and efficient" as the whole answer.)

---

## 9. Diligence Checklist

- [ ] **PPM / operating agreement:** waterfall text (catch-up, clawback, pref accrual base, refi-proceeds treatment), complete fee schedule and fee bases, capital-call and dilution provisions.
- [ ] **Bridge lender term sheet / loan agreement:** maturity, extension tests, spread, rate-cap strike/expiry, cap-replacement escrow requirement.
- [ ] **Agency refi evidence:** a lender soft quote or sizing memo showing proceeds at current rates that cover bridge payoff plus $20M.
- [ ] **Appraisal / BOV:** as-is value, and the stabilized value the refi depends on.
- [ ] **Rent comps** for the named submarket: renovated vs classic rents supporting the premium.
- [ ] **T-12 and rent roll** (third-party verified where possible).
- [ ] **Background / regulatory check** on sponsor and principals: SEC/FINRA/state actions, litigation search.
- [ ] **Track-record verification:** prior-deal distribution statements or K-1s, plus LP reference calls on *realized* exits.
- [ ] **Co-invest verification:** subscription evidence that GP capital is cash and pari-passu.
- [ ] **Affiliate disclosure:** list of GP-related service providers and their contracts.

---

## 10. Verdict

**Pass.**

*Screening output only, not investment advice.*

**Reasoning.** This is a merits verdict, not "as presented": the core return story (caps, debt type, refi plan, fees, waterfall) is disclosed well enough to judge, and judged as disclosed, it's a financing story. Three REDs in the same family fire together (`GEN-07` + `GEN-08` + `EQUITY-06`), resting on a stated refi dependency (`EQUITY-07`). The sponsor credential behind the bet is unverified (`GEN-14` + `GEN-05`).

The stress test makes it concrete. If the 16% is gross, the LP nets ≈11.4–12.3%. With the exit cap flat at the purchase cap, the net falls to ≈7.5%, below the ~8–9% bar for a 5-year lock-up. If the exit drifts to 6.0% or the refi doesn't close, the net is ≈4.9%, below both VNQ and a risk-free 10yr Treasury.

**Biggest swing factor:** the **exit cap** (5.0% underwritten vs 5.5% going-in). The year-2 refi, which needs agency debt to size against a cap rate below the 5.18% 10yr Treasury, compounds it.

**Who it suits:** an LP who knowingly wants a levered bet on Sun Belt cap rates and the credit market, can leave capital in for 5+ years with no liquidity, and has independently verified this sponsor's realized results. It is not a fit for an LP buying value-add as an operating, income-led return.

**What would have to be true to re-screen as Pursue with conditions:**
1. Rerun at an exit cap of 5.5% or higher, the deal still clears the 8% pref and roughly 8–9% net (VNQ plus the 300–400 bps hurdle).
2. The 16% is confirmed net-to-LP, and the IRR, multiple and distribution schedule reconcile.
3. The bridge rate cap covers through maturity with extension costs budgeted, and the plan survives a missed year-2 refi without a capital call or forced sale.
4. The track record is restated as realized net-to-LP on prior multifamily exits and holds up near the category's 12–15% realized norm or better.
5. The GP has cash co-invest on pari-passu terms, and either a clawback exists or no promote is paid on refi proceeds.
