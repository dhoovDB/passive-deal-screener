# Eval fixture 15
*Iteration-18 run 2, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pursue with conditions.** As presented, this is a financing story (`GEN-07` + `GEN-08` + `EQUITY-06`). The 16% IRR depends on an exit cap 50bps below the going-in cap and on a year-2 cash-out refinance. Pursue only if the GP shows the deal still clears the illiquidity hurdle at a flat 5.5% exit cap with no refi, and restates the "30% IRR" track record as realized net-to-LP.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt". Metro and submarket not stated. |
| Units | 280 🟢 |
| Equity raise | $50M 🟢 (≈$178.6k of LP equity per unit, before any debt) |
| Purchase price / basis per unit | Not stated |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Net or gross not stated.** 🔴 |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Cumulative/compounding, catch-up and clawback not stated. |
| Cap rates | 5.5% going-in, 5.0% exit 🟢 |
| Debt | Bridge loan, floating rate 🟢. LTV, spread, rate cap, maturity and extensions not stated. |
| Business plan | Renovate interiors, raise rents. Refinance into agency debt at stabilization in year 2 and return 40% of equity (≈$20M) 🟢 |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Fee bases not stated. |
| Track record | "30% IRR track record across prior deals" 🟢 (as claimed). Basis unstated. |

---

## 2. Return Stress-Test

**The stated numbers don't reconcile.** 🟡 A 2.0x multiple with $20M (40% of equity) returned in year 2 and everything else at year 5 works out to at least **17.6% IRR**, even with zero operating distributions. Any interim cash flow pushes it higher. A 16% IRR fits only if the refi comes later than year 2 (a year-3 refi gives ≈16.5%), if the hold runs past 5 years, or if the IRR and the multiple are on different bases (for example, net IRR and gross multiple). The annual cash-flow schedule is needed to know which. This goes to `GEN-11` and `Q-DIST-01`.

**Swing assumptions:** (1) exit cap, (2) whether the year-2 refi happens, (3) rent growth from the renovation premium.

The scenarios below are illustrative. They use an assumed 55–65% LTV at exit and a light operating-distribution profile (≈$10.5M over 5 years), applied as point deltas to the stated 16%. 🔴 These numbers are not used to reach the verdict.

| Scenario | Exit cap | Refi in yr 2 | Gross deal IRR (illustrative) | Net-to-LP IRR (fee_drag_calculator, stated fees, 100% catch-up assumed) | Premium over VNQ (4.92%) | Clears 5-yr hurdle (~300–400bps)? |
|---|---|---|---|---|---|---|
| Bull / sponsor case | 5.0% (as underwritten) | Yes | 16% | **11.36%** if 16% is gross. 16.00% if 16% is already net. | 644bps / 1108bps | Clears comfortably |
| Base (analyst) | 5.5% (flat to going-in) | Yes | ≈11.5% (−4 to −5 pts; multiple ≈1.64–1.72x) | **7.46%** | ≈254bps | **Thin / fails** |
| Bear | 6.0% (+50bps over going-in) | Yes | ≈7% (−8 to −10 pts; multiple ≈1.34–1.49x) | **4.86%** | ≈−6bps | **Fails.** Below VNQ and below the 10yr Treasury (5.18%) |
| Bear + no refi | 6.0% | No | ≈4–5% (refi timing alone is worth ≈2.7 pts) | below 4% | negative | Fails |

**Benchmark read (`benchmark_comparator.py`, multifamily-value-add vs VNQ, 5-year lock-up → ~300–400bps hurdle):**
- If 16% is the LP's net, the deal clears comfortably at ≈1108bps over VNQ. If it is gross, the estimated net of 11.36% still clears at ≈644bps. 🟢 (script output)
- At a flat exit cap the net falls to ≈7.5%, about 254bps over VNQ and ≈228bps over the 10yr Treasury (5.18%, `05`). That is below the hurdle for a 5-year lock-up. 🔴 (depends on assumed leverage)
- The `05` Treasury floor is binding right now: the 10yr (5.18%) out-yields VNQ's trailing 10yr (4.92%). In the bear case, the LP takes illiquid, levered equity risk for less than the risk-free rate.
- Dispersion caveat (`05`, Preqin note): value-added private RE's median net IRR is 12.4%, with a 12.2-point interquartile range. The sponsor case sits in the upper half, and the flat-cap case sits well below the median.

**Bottom line:** the deal clears the illiquidity hurdle only if the 50bps of cap-rate compression happens. With a flat exit cap it is thin to failing. 🟡

---

## 3. Where LP Returns Come From

| Source | Read | Tag |
|---|---|---|
| In-place unlevered yield | 5.5% going-in cap. The unlevered overlay (`05`, NCREIF NPI) is 5.00% trailing four quarters (residential 5.3% in 2025), almost entirely income. | 🟢 |
| Gap to the 16% target | ≈10.5 points must come from leverage, renovation-driven NOI growth, cap-rate compression and refi timing. | 🟡 |
| Cap-rate compression | A 5.0% exit cap on a 5.5% going-in values the same NOI ≈10% higher (5.5/5.0). This is assumed, not earned through operations. | 🟢 (math on stated caps) |
| Refi | Returns $20M of the LP's own capital early, funded with debt. It adds **no profit** (the multiple is unchanged) but lifts IRR by ≈2.7 points through timing (17.6% vs 14.9% for the same 2.0x). | 🟡 (computed from stated figures) |
| Exit | Of the $50M projected profit: if operating distributions total $10–20M over 5 years (`01`: 5–8% cash-on-cash only *after* stabilization), sale proceeds are $60–70M and **60–80% of profit comes from the sale**. 60% is the floor, and it requires 8% cash-on-cash in every year, including the renovation years. | 🟡 |

**Flags fired here:** exit-dependent IRR over 60% (`GEN-08`). The exit cap is below the going-in cap (`EQUITY-06`). Most of the return above the ~5% unlevered baseline comes from leverage, compression and refi timing (`GEN-07`). Together these three make this a **financing story**. The renovation and rent increases are the real asset story, but the GP hasn't isolated them. `Q-DS-02` asks the GP to show the unlevered, flat-cap return on its own.

Negative leverage at entry (🟡): a floating bridge loan prices off short rates (3-month T-bill 4.24%, `05`) plus a lender spread. If that spread exceeds ≈125bps, the loan costs more than the 5.5% the property yields at purchase. In that case, early distributions are squeezed while units are offline for renovation, and that period overlaps with the rate-cap question (`GEN-10`).

---

## 4. Fee Stack Summary

| Fee | Stated | `02` range | Read |
|---|---|---|---|
| Acquisition | 2% (base unstated) | 1–2% of equity, or 0.5–1.5% of purchase price. Aggressive >2.5% of equity or >2% of price. | At the top of the range. 2% of equity is $1.0M. 2% of purchase price would be at the aggressive edge and roughly 5–6% of equity at typical leverage 🔴. |
| Asset management | 1.5% annual (base unstated) | 1–2% of equity raised | In range: ≈$750k/yr on $50M raised. **Open question: does it step down to invested capital after the refi returns $20M?** If not, LPs pay a fee on capital they've already gotten back. |
| Disposition | 1% (base unstated) | 0.5–1% of sale price | At the top of the range. Charged on sale price, it is a larger share of equity than the headline suggests. Check it doesn't double up with the broker commission. |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range |
| Loan placement (bridge) | **Not disclosed** | 0.5–1.5% of loan | Gap |
| Refinance fee (agency refi) | **Not disclosed** | 0.5–1% of new loan | Gap. The plan has two debt events in 2 years (bridge, then agency), and `02` warns about fees stacking on each one. |
| Construction / renovation management | **Not disclosed** | 3–5% of hard costs | Gap. Interior renovation across 280 units is where this fee usually sits. |
| Admin / IR | **Not disclosed** | 0.1–0.5% of equity or $1–3k/LP | Gap |
| Property management (affiliate?) | **Not disclosed** | Not covered by `02` | Gap (`GEN-06` probe) |

**Gross-to-net drag: ≈464 bps/yr** (`fee_drag_calculator.py`: 16% gross, 5-year hold, 2% / 1.5% / 1% treated as % of equity, 20% over 8%, catch-up **ASSUMED 100%**, undisclosed fees passed as 0). This is a **floor**, because undisclosed fees were entered as zero. 🟡
- With no catch-up, drag is ≈369 bps/yr (net 12.31%). With fees re-based to purchase and sale price, it is ≈578 bps/yr (net 10.22%) 🔴.
- Breakdown at the headline figure: recurring fees 150, one-time fees 60, promote 254 bps/yr.
- If the 16% is gross, the LP nets about 10–12%. That is inside `01`'s realized range for value-add (12–15%) only at the top of the calculator's range, and below it otherwise.

---

## 5. Red Flags

**RED**
- **`EQUITY-06`: exit cap below going-in (5.0% vs 5.5%).** 🟢 About 10% of terminal value comes from assumed cap compression. The LP is exposed because a flat exit cap cuts the illustrative gross IRR by about 4–5 points and the multiple to ≈1.6–1.7x. → `Q-EXIT-01`
- **`GEN-08`: exit-dependent IRR.** 🟡 60–80% of projected profit comes from the sale, even with cash-on-cash at the top of the `01` range. If the exit market is soft in year 5, there is little operating income to fall back on. → `Q-DS-01`
- **`GEN-07`: financing story.** 🟡 The unlevered baseline is ≈5% (NPI) against a 5.5% going-in cap. The other ≈10.5 points depend on leverage, compression and refi timing, with negative leverage likely at entry. If rates stay high, all three fail together. → `Q-DS-02`
  - *Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` = financing story (named per `03`).*
- **`GEN-05` / `GEN-14`: "30% IRR track record" with no stated basis.** 🟢 claim, 🟡 inference. 30% is about twice `01`'s realized value-add range (12–15% net) and far above Preqin's value-added median (12.4%). That gap usually means project-level IRR, unrealized marks, or only the winning deals. Until the GP restates it as realized net-to-LP, treat it as **no track record** (skepticism rule 5). A GP answer can fix this, so it is not an automatic Pass. → `Q-GP-02`

**YELLOW–RED (treat as RED until answered)**
- **`EQUITY-07`: refi-dependent business plan.** 🟢 The plan relies on a year-2 cash-out refi into agency debt to return 40% of equity. Agency proceeds depend on stabilized NOI, the appraised cap rate and long rates (10yr Treasury 5.18%, `05`). If the renovation premium lags or rates stay high, the new loan may not cover the bridge payoff plus $20M. The result is no capital return, a forced extension on bridge terms, or a capital call. → `Q-EXIT-02`
- **`GEN-15`: missing financials.** Rent roll, T-12 and complete debt terms aren't in what was shared. This is standard OM content, so a request will likely fix it, but the deal can't be underwritten without it. → `Q-RISK-03`

**YELLOW**
- **`GEN-11`: no distribution schedule, and the IRR/multiple/refi figures don't reconcile.** 🟡 A 2.0x multiple with 40% returned in year 2 implies at least 17.6%, not 16%. The LP can't tell when capital comes back or what basis the numbers are on. → `Q-DIST-01`
- **`GEN-13`: no sensitivity or downside case.** 🟢 (none shown) The 16% is a single point estimate. → `Q-DS-03`
- **`GEN-17`: essential `01` disclosures missing** (pro forma exit cap with sensitivity, debt structure and maturity, refi assumptions, track record on prior multifamily *exits*). See §6. → `Q-RISK-03`, `Q-RISK-01`, `Q-GP-02`

**Probed, not fired.** Each would need an assumed (🔴) term to fire. They are routed to must-asks instead.
- **`GEN-10` (rate cap expiry):** floating bridge debt 🟢, but no cap terms were given. The proactive trigger applies: if the cap expires before the bridge matures, or before a delayed refi, debt service rises during the renovation period. → `Q-RISK-02`
- **`GEN-09` (debt maturity inside the hold):** the hold is stated, the maturity isn't. A bridge loan's usual term is not this loan's maturity. → `Q-RISK-01`
- **`EQUITY-01` / `EQUITY-02` (deal-by-deal waterfall, clawback):** the American waterfall is stated 🟢. A 20% promote isn't "high" under `02` (>30%), so `EQUITY-01` isn't RED here. Clawback is unstated. The specific risk in this deal: if the $20M refi distribution runs through the promote tiers before LP capital is fully returned, the GP could collect promote in year 2 on a deal that later underperforms. → `Q-FEE-03`
- **`EQUITY-03` (catch-up):** unstated. The drag estimate assumes 100%. → `Q-FEE-03`
- **`EQUITY-05` (cumulative pref):** unstated. → `Q-FEE-04`. (`EQUITY-04` isn't triggered: an 8% pref is within the 6–10% norm.)
- **`GEN-06` (affiliate fee stacking):** property management, renovation management and loan placement may go to GP affiliates. None are disclosed. → `Q-FEE-02`
- **`GEN-16` (fee/waterfall disclosure):** not fired, because a headline stack was disclosed. The gaps (financing fees, renovation management, admin, catch-up, clawback) are §6 items. → `Q-FEE-01`
- **`GEN-18` (rent growth vs submarket):** "raise rents" with no submarket, no rent-premium assumption and no supply data. → `Q-MKT-01`
- **`GEN-01` (co-invest), `GEN-02` (regulatory/litigation), `GEN-12` (T-12 vs T-3/T-6), `GEN-04` (AUM growth vs team):** nothing disclosed. → `Q-GP-01`, `Q-GP-03`, `Q-RISK-03`, `Q-GP-04`

---

## 6. Missing Disclosures

Against `01` (value-add multifamily essentials) and `02` (equity-syndication fee inventory and waterfall):

1. **Whether the 16% IRR / 2.0x are net to LP or gross**, and the annual cash-flow schedule that reconciles them with the year-2 refi.
2. **Rent roll and T-12 actuals** (`01` essential).
3. **Pro forma sensitivity**: IRR at a 5.5% and 6.0% exit cap, flat rents, and no refi (`01`: "pro forma exit cap with sensitivity").
4. **Debt structure**: bridge LTV/LTC, spread and index, **rate cap strike and expiry**, maturity and extension options with their conditions, prepayment terms (`01` essential).
5. **Refi assumptions**: assumed agency rate, DSCR/LTV sizing, stabilized NOI and appraisal cap behind the 40% return (`01` essential).
6. **Purchase price and price per unit, and renovation budget per unit with the targeted rent premium.** $178.6k of equity per unit before debt implies a high basis, a large renovation/reserve budget, or low leverage, and the LP can't tell which.
7. **Fee bases**: acquisition (equity or price), asset management (raised or invested, and whether it steps down after the refi), disposition (sale price).
8. **Undisclosed fee categories**: bridge loan placement, refinance fee, renovation/construction management, admin/IR, property management and whether it is an affiliate (`02`).
9. **Waterfall detail**: whether the pref is cumulative and compounding, the catch-up rate, clawback, and how refi proceeds move through the waterfall (`02`).
10. **Track record on realized multifamily exits**, net to LP (`01` essential).
11. **GP co-investment**: amount, whether it is cash, whether it is pari passu.
12. **Sponsor identity, metro/submarket, minimum investment.**

---

## 7. GP Alignment

- **Co-invest:** Not stated. Unverified. 🔴
- **Track record:** "30% IRR across prior deals" is **unverified**. The claim doesn't say whether it is realized or unrealized, project-level or net to LP, or how many deals and exits it covers. At about twice `01`'s realized range, it most likely reflects project-level or marked returns (🟡). Treated as no track record until restated (`GEN-05`, `GEN-14`).
- **Waterfall alignment:** 8% pref / 20% promote is market (`02`). The single-asset American waterfall matters less here than in a multi-deal program. The real alignment question is the **year-2 refi distribution**: if it goes through the waterfall as profit rather than return of capital, the GP collects promote before the business plan is proven.
- **Fee alignment:** about $1.0M at close (if the fee is on equity) plus ≈$750k/yr asset management, paid whatever the outcome. The GP gets paid even if the deal fails. If the asset management fee doesn't step down after the refi, the GP keeps earning on capital the LP already has back.
- **Affiliate fees:** Not disclosed (`GEN-06` probe).

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-EXIT-01` | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress", the IRR breaks at a flat exit cap, or no sensitivity is offered. |
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap? | Can't or won't break down the IRR. "Real estate always appreciates." IRR falls below the 8% pref at a flat cap. |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? | Treats the levered IRR as the only number. "Leverage is just how the deal works." |
| `Q-DS-03` | What is the return under a bear case: flat rents, higher exit cap, no refinance? | A single point estimate. "We underwrite conservatively" with nothing to show. A "bear case" that still shows a gain. |
| `Q-EXIT-02` | Does the plan depend on the year-2 refi, and what happens to distributions if it isn't available on the assumed terms? | The 40% return requires a refi at assumed rates. No fallback. "The agency market will be there." |
| `Q-RISK-01` | When does the bridge loan mature relative to the 5-year hold, and what are the extension options and their conditions? | Maturity falls inside the hold. "We'll refinance" with no terms. Extensions depend on tests the deal might fail. |
| `Q-RISK-02` | When does the rate cap expire relative to debt maturity, and what does it cost to extend at current pricing? | The cap expires before maturity or before a delayed refi. Extension cost isn't modeled. "Rates should be lower by then." |
| `Q-RISK-03` | Can you provide T-12 actuals, the rent roll and complete debt terms? | T-3 or T-6 only. Rent roll withheld. "Confidential until you commit." |
| `Q-DIST-01` | What is the projected annual distribution schedule, and is the 16% / 2.0x net to LP? | No milestones. IRR given without timing. Can't explain why 2.0x with 40% back in year 2 shows only 16%. |
| `Q-GP-02` | Restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only. | Only project-level or GP-level IRR. "Most deals are still performing." Can't separate realized from marked. |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment." Co-invest is a fee waiver. A token amount on better terms. |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement or investor litigation? | "Nothing material." Blames the LP or regulator. A search turns up something undisclosed. |
| `Q-FEE-01` | Can you provide the complete fee schedule, including loan placement, refinance, renovation management and admin fees, and the full waterfall? | "Standard market fees." "The PPM has it" without producing it. Fees show up only after commitment. |
| `Q-FEE-02` | Which service providers (property management, renovation management, loan placement) are GP-affiliated, what do they charge, and are the rates benchmarked against third parties? | "All arm's-length" without naming providers. Affiliate fees undisclosed. |
| `Q-FEE-03` | Deal-by-deal is stated. Is there a clawback, what is the catch-up rate, and do year-2 refi proceeds go to return of capital before any promote? | Can't explain the catch-up. No clawback. Refi proceeds are promoted. "You get paid when we get paid." |
| `Q-FEE-04` | Is the 8% pref cumulative and compounding? | Non-cumulative, or unpaid pref doesn't carry forward. |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the post-renovation rent premium? | Metro-level optimism in place of submarket data. "Rents always go up in the Sun Belt." No mention of the supply pipeline. |
| `Q-LIQ-01` | What are my options if I need to exit before the hold ends, including if the hold extends because the refi or sale slips? | "A secondary market may develop." Silence. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | How have headcount and asset-management capacity grown alongside AUM? | AUM multiplied while the team stayed flat. No named asset manager. |
| `Q-DIST-02` | Are capital calls possible, for example if the refi falls short or the rate cap must be bought, and what happens to an LP who misses one? | "Calls as needed." Punitive dilution buried in the documents. |
| `Q-LIQ-02` | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can." A history of extensions. |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm fee bases, waterfall (pref type, catch-up, clawback, how refi proceeds are treated), capital-call and dilution terms, and whether the asset management fee steps down.
- [ ] **Loan documents / term sheet:** bridge maturity, extension tests, rate cap strike and expiry, required cap replacement reserves, recourse.
- [ ] **Independent agency-lender quote or sizing memo:** check that year-2 refi proceeds can cover the bridge payoff plus $20M at current long rates.
- [ ] **Appraisal / broker opinion:** support for the going-in value and for a 5.0% exit cap in this submarket.
- [ ] **Rent and sales comps:** independent comps for renovated units at the targeted premium, plus the submarket supply pipeline.
- [ ] **Track-record verification:** realized deal list with LP-level distribution history. Reference calls with LPs in exited deals, including any underperformers.
- [ ] **Background and regulatory check:** SEC/FINRA/state actions and litigation searches on the sponsor and principals.
- [ ] **Affiliate disclosure:** any property-management or construction affiliates and their contracts.
- [ ] **Your own sensitivity check:** rerun the GP model at a 5.5% and 6.0% exit cap with no refi, and confirm the net-to-LP figure.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.**
- None of the RED flags is in `03`'s GP-behavior or Structural sections on terms a GP answer couldn't fix. The track-record REDs can be fixed by restating the record.
- The core return story is visible enough to judge on the merits, so this is not a disclosure Pass.
- On the merits, the stated terms are ordinary: market fees, an 8% / 20% waterfall, a 5-year hold. The return, though, is a **financing story** (`GEN-07` + `GEN-08` + `EQUITY-06`, with `EQUITY-07` attached). It rests on 50bps of cap compression and a year-2 agency refi, with no sensitivity shown and an IRR/multiple/refi combination that doesn't reconcile.
- The headline 16% clears the VNQ-plus-illiquidity hurdle by a wide margin. At a flat exit cap the illustrative net falls to ≈7.5%, which is below the 5-year hurdle and close to the 10yr Treasury.

**Biggest swing factor:** the exit cap. 5.0% versus a flat 5.5% is the difference between clearing comfortably and failing the illiquidity hurdle. The year-2 refi comes second: it adds about 2.7 IRR points through timing alone and creates no profit.

**Conditions (each a pass/fail gate):**
1. The GP provides an annual cash-flow schedule showing **net-to-LP** IRR and multiple, and reconciles 16% / 2.0x with the year-2 refi (`Q-DIST-01`).
2. At an exit cap of **at least 5.5% with no refi**, net-to-LP IRR is **≥ ~8–9%** (VNQ 4.92% + the 300–400bps hurdle for a 5-year lock-up) and stays above the 8% pref (`Q-EXIT-01`, `Q-DS-01`, `Q-DS-03`).
3. The bridge loan's maturity plus extensions runs past the hold, and the rate cap covers the bridge term or has a funded extension (`Q-RISK-01`, `Q-RISK-02`).
4. The track record is restated as **realized net-to-LP** on exited multifamily deals (`Q-GP-02`).
5. Refi proceeds go to return of capital before any promote. The asset management fee steps down after the refi, or the GP explains why it doesn't. All undisclosed fees and affiliates are listed (`Q-FEE-01`, `Q-FEE-02`, `Q-FEE-03`).
6. The GP's cash co-investment is meaningful and pari passu (`Q-GP-01`).

**Who it suits:** an LP who can lock up capital for 5+ years and tolerate it running longer if the refi or sale slips, can meet a possible capital call, and knowingly accepts a rate-path and exit-cap bet in exchange for the upside.

**What would have to be true:** the renovation premium has to show up in stabilized NOI by year 2, long rates have to let an agency loan cover the bridge payoff plus $20M, and the year-5 exit market has to pay at least the going-in cap rate.

**If the flat-cap / no-refi net comes back below ≈8%, or the track record can't be restated as realized net-to-LP, this becomes a Pass.**
