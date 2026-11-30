# Eval fixture 01
*Iteration-17 run 2, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF).*

**Verdict: Pursue with conditions.** As presented, the deal reads as a financing story: an underwritten exit cap 50 bps below the going-in cap, floating-rate bridge debt, and a return that lands mostly at exit. It earns more diligence only if the GP shows the deal still clears at a flat exit cap and that the rate cap runs to maturity.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add | 🟢 stated |
| Deal type | Equity syndication (single asset, 280 units) | 🟢 stated |
| Sponsor | Not stated | — |
| Geography | "Sun Belt". Metro and submarket not stated | 🟢 / gap |
| Minimum investment | Not stated | — |
| Hold | 5 years (low end of the 5–7 yr category norm, `01`) | 🟢 |
| Raise | $50M LP equity (≈$178.6k of equity per unit). Purchase price, loan amount and reno budget not stated | 🟢 / gap |
| Claimed return | 16% IRR / 2.0x equity multiple. **Gross vs net-to-LP basis not stated** | 🟢 / gap |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, clawback and cumulative/compounding terms not stated | 🟢 / gap |
| Caps | Going-in 5.5%, exit 5.0% | 🟢 |
| Debt | Bridge, floating rate. Amount, LTV, spread, maturity, extensions and rate cap not stated | 🟢 / gap |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Bases not stated | 🟢 / gap |
| Track record | "30% IRR across prior deals." Basis (realized? net-to-LP?) not stated | 🔴 unverifiable |

---

## 2. Return Stress-Test

**Category check.** A 16% target sits inside the value-add multifamily target band (14–18% net), but realized value-add returns cluster at 12–15% net (`01`) 🟢. The 2.0x multiple is at the top of the category's 1.5–2.0x range 🟢.

**Which number is 16%?** The memo doesn't say whether 16% is gross or net-to-LP. Never compare gross to gross, so both readings are run below.

**Fee drag, if 16% is gross** (`fee_drag_calculator.py`, 5-yr hold, 8% pref, 20% carry, 2% / 1.5% / 1%, admin passed as 0):
- With a 100% catch-up (ASSUMED, not disclosed): **≈11.4% net to LP**.
- With no catch-up: **≈12.3% net to LP**.

**Swing assumptions** (in order of impact):
1. **Exit cap.** The underwriting already assumes 50 bps of compression. With NOI held fixed, 5.5% → 5.0% is a +10% exit price.
2. **Rent growth / renovation premium.** The business plan is "raise rents." No rent-growth or premium-per-unit assumption is disclosed.
3. **Floating-rate debt cost / rate cap / refi.** Terms are undisclosed (see §5).

**Scenarios.** The bear and flat-cap figures need a leverage input the memo doesn't give, so they are **illustrative only** 🔴. They assume ~65% loan-to-cost on a ~$143M capitalization, with net figures run through the calculator under both catch-up cases. At lower leverage the hits are smaller; at higher leverage they are larger.

| Case | Key assumptions | Gross IRR (est.) | Net to LP | Premium over VNQ (4.92%) | 5-yr hurdle (~300–400 bps) |
|---|---|---|---|---|---|
| **Bull = sponsor case** | 5.0% exit cap achieved, full rent plan delivered, debt cost contained | 16% | 16% if stated net; 11.4–12.3% if gross | 1108 bps (net) / 644–739 bps (gross) | **Clears comfortably** |
| **Base = flat cap** | Exit at the 5.5% going-in cap, so no compression. Removes ≈9.1% of exit value, ≈26% of LP equity → ≈1.74x | ≈12.7% 🔴 | 8.5–9.5% 🔴 | 357–462 bps | **Clears, thin to comfortable** |
| **Bear** | Exit at 6.0% (Q-EXIT-01's "at or above going-in" test). Removes ≈16.7% of exit value, ≈48% of LP equity → ≈1.52x. Excludes any rent shortfall or rate-cap stress | ≈10% 🔴 | 6.2–7.3% 🔴 | 126–240 bps | **THIN / FAILS** |

**Benchmark read** (`benchmark_comparator.py`, multifamily value-add → VNQ, 5-yr lock-up):
- **Sponsor case.** The deal clears the VNQ hurdle on either reading of 16%.
- **The Treasury is the tighter floor** (`05`). Against the 10yr Treasury at 5.18%, the sponsor-case net is ≈618–1082 bps. The 6.2% bear-case net is only ≈100 bps over a risk-free bond.
- **What breaks it.** A 6.0% exit alone breaks the illiquidity hurdle. Add a rent-growth miss or a debt-cost spike and LP capital is impaired rather than just under-compensated.
- **Necessary, not sufficient.** Clearing the spread doesn't settle the question. Single-asset concentration and fund dispersion (`05`) both raise the premium an LP should demand.

The deal beats its comparator only while the cap-compression and rent assumptions hold. The flat-cap case is the honest base, and it sits at the thin end of the hurdle.

---

## 3. Where LP Returns Come From

**Exit-dependence: ≥60% of profit from the exit (🟡 inferred, fires `GEN-08`).**
- **The multiple barely beats a single payout.** 2.0x paid in one lump at year 5 is a 14.9% IRR. The claimed 16% is only ≈1.1 pts above that, which implies modest interim distributions 🟡.
- **The cash-yield math.** For exit proceeds to be under 60% of the 1.0x profit, LP cash distributions would have to average more than 8% a year for five years. That is above the 5–8% cash-on-cash `01` cites for value-add *after* stabilization, and this is a renovation hold. So ≥60% of LP profit almost certainly comes from the sale.
- **Most of that exit value rests on compression.** The exit leans on the 50 bps of cap compression (`EQUITY-06`) 🟢.

**Leverage: a financing bet, not just an asset bet (🟡, fires `GEN-07`).**
- **Unlevered baseline.** The `05` unlevered overlay puts institutional private RE at ≈5.0% total return (NCREIF NPI, trailing 4Q), almost all income. Residential was 5.3% in 2025. Against a 16% levered target, ~11 points come from leverage plus assumed appreciation, not in-place operations.
- **Thin yield cushion.** The 5.5% going-in yield is only ≈32 bps over the 10yr Treasury (5.18%) 🟢.
- **Negative-leverage risk.** Floating bridge debt prices off short rates (3-mo bill 4.24%, `05`). Any loan spread above ≈126 bps puts the debt cost above the property's 5.5% yield. That is negative leverage during the renovation hold, which squeezes interim cash flow and pushes even more of the return to exit 🟡. The spread isn't disclosed.

**Cluster.** `GEN-07` + `GEN-08` + `EQUITY-06` all fire. Per `03`, the deal should be named a **financing story**: a renovation plan sits underneath, but the headline IRR depends on cap compression and the rate path.

**What would rebut it.** A GP-provided IRR decomposition (Q-DS-01) and an unlevered return (Q-DS-02) showing the operating plan carries the deal at a flat cap.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of purchase price | Top of range if on equity. Above the typical range if on purchase price (≈$2.9M at the illustrative ~$143M basis vs $1.0M on equity) |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised | In range. ≈$750k/yr, ≈$3.75M over the hold if on equity raised |
| Disposition | 1%, basis not stated (normally sale price) | 0.5–1% of sale price | Top of range. On a levered sale price it is a larger share of LP equity than the model shows. Check it doesn't stack with a broker commission |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range. Catch-up and clawback not disclosed |
| Loan placement | Not stated | 0.5–1.5% of loan | Bridge debt usually carries one. Absent = gap |
| Construction management | Not stated | 3–5% of hard costs (heavy value-add) | Interior renovation plan → likely present. Absent = gap |
| Admin / IR / K-1 | Not stated (passed as 0) | 0.1–0.5% of equity | Absent = gap |
| Property management | Not stated | — (affiliate test, `GEN-06`) | Absent = gap |

**Total gross-to-net drag: ≈464 bps/yr** (if 16% is gross).
- **Breakdown:** 150 bps recurring fees, 60 bps one-time fees, 254 bps promote.
- **That brings 16% gross down to ≈11.4% net.**
- **Catch-up assumption.** The 464 bps uses a 100% catch-up, an ASSUMED input that is a §6 gap. With no catch-up, drag is ≈369 bps (promote 159 bps) and net is ≈12.3%.

**This is a floor.** Several fee lines are undisclosed and were passed as 0: loan placement, construction management, admin, and any affiliate property management. Price-based acquisition and disposition fees are modeled as a % of equity, which understates them. Each undisclosed line lowers net further.

No individual stated fee crosses `02`'s aggressive threshold 🟢. The finding is the undisclosed lines and bases, not the stated rates.

---

## 5. Red Flags

**RED**
- **`EQUITY-06` Aggressive exit cap** 🟢. Exit 5.0% vs going-in 5.5% builds +10% price compression into the headline IRR. LP exposure: the flat-cap case cuts the illustrative net to ≈8.5–9.5%; a 6.0% exit cuts it to ≈6.2–7.3%.
- **`GEN-08` Exit-dependent IRR** 🟡. ≥60% of LP profit comes from the terminal sale (§3 math). LP exposure: the return is a sale-price bet, not income.
- **`GEN-07` Financing story** 🟡. ~11 of 16 points sit above the ≈5% unlevered NPI baseline, on floating bridge debt with a possible negative-leverage spread. LP exposure: the return collapses if rates stay high or the exit market doesn't compress.
  - **Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` = financing story, named as such in the Verdict.
- **`GEN-05` GP-IRR vs LP-IRR divergence** 🟡. "30% IRR across prior deals" has no net-to-LP or realized basis, and it is roughly double the category's 12–15% realized norm (`01`). That is the pattern of a project-level or cherry-picked figure. LP exposure: the track record supports nothing until restated. Curable by Q-GP-02.

**YELLOW–RED**
- **`GEN-15` Missing financials** 🟢 (absence). No rent roll, T-12 or complete debt terms. The core underwriting can't be verified. (`GEN-12`, T-12 vs T-3/T-6, is subsumed here: no trailing window of any length was provided.)

**YELLOW**
- **`GEN-11` J-curve not disclosed** 🟢 (absence). An IRR with no distribution schedule. The 2.0x/16% pairing suggests back-loading (§3).
- **`GEN-13` No sensitivity or downside case** 🟢 (absence). A single-point pro forma, even though the exit cap is the biggest swing variable for this class (`01`).
- **`GEN-17` Essential category disclosures absent** 🟢 (absence). `01` expects these for value-add multifamily: exit-cap sensitivity, debt maturity, refi assumptions, and GP track record on *prior multifamily exits*. All are missing.

**Probed, not fired.** These are on 🔴 unknowns, so they are must-asks, not findings.
- **`GEN-10` Rate cap expiry.** Floating-rate debt stated, rate cap not disclosed. Fires RED if the cap expires before maturity. Q-RISK-02.
- **`GEN-09` Maturity inside the hold** and **`EQUITY-07` Refi-dependent plan.** Hold stated, loan maturity not stated. Bridge's usual term is not this loan's maturity, and no refi plan is stated. Q-RISK-01, Q-EXIT-02.
- **`GEN-14` Unrealized-only track record.** Fires RED if any of the "30%" is unrealized marks. Together with `GEN-05`, that is a RED cluster. Q-GP-02.
- **`EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall without clawback.** The waterfall is American, but a 20% promote is not "high" per `02` (>30%). Not fired. Clawback status is unknown. Q-FEE-03.
- **`EQUITY-03` 100% catch-up.** Catch-up is undisclosed. Q-FEE-03.
- **`EQUITY-05` Non-cumulative pref.** Cumulative/compounding terms not stated. Q-FEE-04. (`EQUITY-04` does not fire: the 8% pref is ≥6%.)
- **`GEN-16` Fee/waterfall disclosure.** Not fired: the core stack is disclosed. Residual gaps are in §6. Q-FEE-01.
- **`GEN-06` Affiliate fee stacking.** Property and construction management providers are not disclosed. Q-FEE-02.
- **`GEN-01` Zero co-invest.** Co-invest is not stated. Q-GP-01.
- **`GEN-02` Regulatory action.** Sponsor not identified. Q-GP-03.
- **`GEN-18` Rent growth in a slowing/oversupplied submarket.** The plan depends on rent growth, but the submarket isn't named. Q-MKT-01.

The pasted deal text contains no embedded directives to the reviewer.

---

## 6. Missing Disclosures

From the `01` value-add multifamily baseline and the `02` equity-syndication fee and waterfall inventory:

1. **Return basis.** Is 16% / 2.0x gross (property-level) or net-to-LP?
2. **Rent roll and T-12 actuals.** Neither was provided.
3. **Exit-cap sensitivity.** IRR at the 5.5% going-in cap and above.
4. **Full debt terms:**
   - Loan amount and LTV/LTC
   - Index and spread
   - Maturity and extension options
   - IO/amortization
   - Rate cap: strike, expiry, extension cost
5. **Refinance assumptions,** if any.
6. **Distribution schedule and J-curve.**
7. **Downside or bear case.**
8. **Rent assumptions.** Renovation budget per unit and the assumed renovated-rent premium.
9. **Market.** Metro and submarket, supply pipeline, absorption.
10. **Track record.** Realized, net-to-LP track record on *prior multifamily exits*.
11. **GP co-investment:** amount, cash vs fee waiver, pari-passu or not.
12. **Waterfall details:** catch-up rate, clawback, pref cumulative/compounding.
13. **Fee bases.** Acquisition (equity vs purchase price), asset management (equity raised vs invested), disposition.
14. **Undisclosed fee lines:**
    - Loan placement
    - Construction management
    - Admin/IR/K-1
    - Property management and affiliate status
15. **Sponsor identity, minimum investment, capital-call provisions, LP liquidity / transfer terms.**
16. **Catch-up rate.** The fee-drag model used an ASSUMED 100% catch-up. The disclosed term would replace it.

---

## 7. GP Alignment

- **Co-invest.** Not stated. Unverified.
- **Track record.** "30% IRR across prior deals" is **unverified**: no realized/unrealized split, no net-to-LP basis, no deal count, no exits named. It is about 2x the category's realized 12–15% (`01`). Until it is restated as realized, net-to-LP, it counts as no track record (`GEN-05`; `GEN-14` pending).
- **Waterfall alignment.**
  - The 8% pref and 20% promote are market (`02`).
  - The American waterfall matters less on a single asset than in a multi-deal program. It still matters if promote is paid on interim cash flow or a refi/supplemental distribution before LP capital is returned.
  - Catch-up and clawback are unknown.
- **Fees vs outcome.**
  - The GP earns ≈$1.0M+ at close (acquisition fee) and ≈$750k/yr (asset management) regardless of outcome. That is ≈$4.75M+ in guaranteed fees on equity alone before any promote.
  - Disposition, plus any loan placement, construction management or affiliate property management, add to this.
  - Whether the GP's own cash is at risk alongside this is the alignment question.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question (deal-specific framing) | Bad-answer signal | Fired flag |
|---|---|---|---|
| Q-DS-01 | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat 5.5% exit cap? | Can't or won't decompose; "real estate always appreciates"; IRR falls below the 8% pref at a flat cap | `GEN-08`, `EQUITY-06` |
| Q-EXIT-01 | Why is the exit cap (5.0%) below going-in (5.5%), and what's the IRR at 5.5% and 6.0%? | "Cap rates will compress"; no sensitivity offered; IRR breaks at a flat cap | `EQUITY-06` |
| Q-DS-02 | Strip out leverage and cap compression: what is the unlevered, in-place return? | Levered IRR treated as the only figure; "leverage is just how the deal works" | `GEN-07` |
| Q-DS-03 | What's the return under flat rents, a higher exit cap and no refinance? | Single-point pro forma only; "we underwrite conservatively" with nothing shown; the bear case is still a gain | `GEN-13` |
| Q-RISK-02 | When does the rate cap expire relative to debt maturity, and what does extending it cost at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` (probe) |
| Q-RISK-01 | When does the bridge loan mature relative to the 5-yr hold, and what's the extension/refi plan? | Maturity inside the hold; "we'll refinance" with no terms; no plan if refi markets close | `GEN-09` (probe) |
| Q-EXIT-02 | Does the plan depend on a refinance (e.g. bridge-to-agency), and what happens to distributions if it isn't available on the assumed terms? | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen" | `EQUITY-07` (probe) |
| Q-GP-02 | Restate the "30% IRR" as net-to-LP IRR on fully-realized, exited multifamily deals only. | Only project- or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized | `GEN-05`, `GEN-14` |
| Q-GP-01 | How much of your own cash is in this deal, on the same terms as LPs? | "Sweat equity"; co-invest is a fee waiver or rolled acquisition fee; token amount on better terms | `GEN-01` (probe) |
| Q-GP-03 | Have you or your principals faced any regulatory action, enforcement or investor litigation? | "Nothing material"; blaming LPs or regulators; a search turns up something undisclosed | `GEN-02` (probe) |
| Q-FEE-01 | Provide the complete fee schedule and full waterfall. Is 16% / 2.0x gross or net-to-LP? | "Standard market fees"; "the PPM has it" without producing it; gross figure presented as LP return | `GEN-16` (probe) |
| Q-FEE-03 | The waterfall is deal-by-deal: is there a clawback, and what's the catch-up rate? | No clawback; can't explain the catch-up; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` (probe) |
| Q-FEE-04 | Is the 8% pref cumulative, and does unpaid pref compound? | Non-cumulative; vague on carry-forward | `EQUITY-05` (probe) |
| Q-FEE-02 | Which providers (property management, construction management, loan placement) are GP-affiliated, what do they charge, and are rates benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed | `GEN-06` (probe) |
| Q-RISK-03 | Provide the T-12, current rent roll and complete debt terms. | T-3/T-6 only; rent roll withheld; "confidential until you commit" | `GEN-15`, `GEN-12` |
| Q-MKT-01 | What submarket supply pipeline and absorption data support the rent-growth and renovation-premium assumptions? | Metro-level or "Sun Belt" optimism instead of submarket data; no supply pipeline acknowledged | `GEN-18` (probe) |
| Q-DIST-01 | What's the projected distribution schedule, and when does LP capital start returning? | "When the deal supports it" with no milestones; IRR quoted with no timing | `GEN-11` |
| Q-LIQ-01 | What are my options if I need to exit before year 5 (or if the hold extends)? | "A secondary market may develop"; vague accommodation promises | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-DIST-02 | When are capital calls expected, and what's the consequence of a missed call? On floating bridge debt, ask specifically about a rate-cap repurchase or a debt-service shortfall. | "Calls as needed" with no notice period; punitive dilution buried in the docs |
| Q-GP-04 | How have headcount and asset-management capacity grown alongside AUM? | AUM multiplied while the team stayed flat; no named asset manager |
| Q-LIQ-02 | When are K-1s delivered, and have they historically been on time? | "As soon as we can"; history of extensions |

---

## 9. Diligence Checklist

- **PPM and operating agreement.** Confirm the waterfall (catch-up, clawback, pref terms), every fee and its basis, affiliate arrangements, capital-call and dilution mechanics, and transfer restrictions.
- **Sponsor background.** Regulatory and litigation search on the sponsor entity and principals: SEC/state actions, FINRA BrokerCheck, court records, Form D filings.
- **Track record.** Independent verification of the realized deals behind the "30%": LP references from exited deals, distribution history, and K-1s or LP statements where obtainable.
- **Lender materials.** Loan term sheet or commitment and the rate-cap agreement: spread, maturity, extensions and their conditions (DSCR/debt-yield tests), cap strike and expiry, cap-replacement escrow.
- **Valuation.** Third-party appraisal or broker opinion of value, plus cap-rate comps supporting both the 5.5% entry and the 5.0% exit.
- **Rent comps.** Renovated-unit rent comps and a submarket supply pipeline report supporting the rent-premium assumption.
- **Property condition report.** Confirms the renovation budget covers the scope.
- **Your own advisors.** CPA or attorney review of the subscription docs and tax treatment.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Why not Pass.**
- **The REDs are curable.** The fired REDs (`EQUITY-06`, `GEN-07`, `GEN-08`) sit in `03`'s Financial section, so a GP answer could cure them by showing the deal works at a flat cap.
- **`GEN-05` is curable too.** It is a GP-behavior RED, but it rests on an unstated basis, and a realized, net-to-LP restatement cures it.
- **No uncurable structural RED.** No Structural RED fires on stated terms: the pref and promote are market.
- **Enough to judge.** Enough of the return story is disclosed (caps, return target, fees, waterfall) to screen it on the merits. It is not "insufficient disclosure." The residual gaps become conditions.

**Why not plain Pursue.** As presented, this is a **financing story**:
- Cap compression is assumed.
- Floating bridge debt carries an undisclosed rate cap.
- An estimated ≥60% of LP profit arrives at the sale.

**Biggest swing factor: the exit cap.** At the sponsor's 5.0%, the deal clears the 5-yr illiquidity hurdle comfortably. At a flat 5.5%, the illustrative net (≈8.5–9.5%) sits at the thin end. At 6.0%, it fails the hurdle and earns barely 100 bps over a risk-free Treasury. Second swing: the rate cap and debt maturity, the 2022–24 failure mode.

**Conditions (all must be met to keep going):**
1. **Flat-cap test.** The GP provides an IRR decomposition and sensitivity showing **LP net IRR at a flat 5.5% exit cap still clears the 8% pref** and the ~300–400 bps hurdle over VNQ (Q-DS-01, Q-EXIT-01, Q-DS-03).
2. **Debt terms.** The rate cap covers the full loan term or has a funded extension, and maturity plus extensions reach past the 5-yr hold without depending on a refi (Q-RISK-02, Q-RISK-01, Q-EXIT-02).
3. **Track record.** The "30%" is restated as **realized, net-to-LP** IRR on exited multifamily deals, and lands in a credible range (Q-GP-02).
4. **Co-invest.** Meaningful GP cash co-investment, pari-passu with LPs (Q-GP-01).
5. **Fees and waterfall.** A complete fee schedule with bases and affiliates, the catch-up rate, clawback status, a cumulative pref, and confirmation of whether 16% is net (Q-FEE-01/02/03/04).
6. **Financials.** T-12 and rent roll delivered and consistent with the rent-growth plan (Q-RISK-03, Q-MKT-01).

**Who it suits.** An LP who:
- explicitly wants a levered bet on Sun Belt cap rates and the rate path;
- can hold beyond 5 years if extension or refi stretches the timeline;
- doesn't need interim income;
- sizes this as a small, concentrated position.

**What would have to be true.** The rent premium is achieved, short rates fall or the cap fully hedges the hold, and exit cap rates compress by at least 50 bps from entry. If the GP can't show the deal working without that last item, it is a Pass.
