# Eval fixture 15
*Iteration-12 run 2, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 d303930f7049 (LF).*

**Verdict: Pursue with conditions.** This is a financing story more than an asset story. The 16% / 2.0x relies on an exit cap 50bps below going-in, a year-2 refinance out of floating-rate bridge debt, and a 30% track record nobody has verified. Before committing, make the GP show the return at a flat exit cap, the bridge debt terms and the realized net-to-LP record.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations, rent increases) | 🟢 |
| Deal type | Equity syndication | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt". Metro and submarket not stated | 🟢 / gap |
| Size | 280 units; $50M equity raise (≈$178.6k of LP equity per unit) | 🟢 |
| Purchase price / basis | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years (inside `01`'s 5–7 yr norm) | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. **Gross or net-to-LP not stated** | 🟢 claim / 🔴 basis |
| Preferred return | 8%. Cumulative or compounding not stated | 🟢 / gap |
| Promote / waterfall | 20% promote, American (deal-by-deal). Catch-up and clawback not stated | 🟢 / gap |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% | 🟢 |
| Debt | Floating-rate bridge. Loan amount, LTV/LTC, maturity, extensions and rate cap all not stated | 🟢 / gap |
| Refinance plan | Agency refi at stabilization in year 2, returning 40% of equity (≈$20M) | 🟢 |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Fee bases not stated | 🟢 / gap |
| Track record | "30% IRR track record across prior deals". Basis, realized vs unrealized and deal count all not stated | 🟢 claim / 🔴 unverified |

---

## 2. Return Stress-Test

**The headline doesn't reconcile with itself.** 🟡 A 2.0x multiple over 5 years with 40% of equity back in year 2 implies at least ≈17.6% IRR, even with zero interim cash flow (assuming a single closing-date funding). A pure year-5 bullet at 2.0x is ≈14.9%. A quoted 16% therefore points to one of four things: the IRR and multiple are on different bases (gross vs net), capital is called in stages, the effective hold is longer than 5 years, or the refi is later or smaller than described. Ask for the distribution schedule (`Q-DIST-01`) and the basis of each figure (`Q-FEE-01`).

**Swing assumptions:** (1) exit cap, (2) year-2 refi availability and proceeds, (3) renovation rent premiums and rent growth.

| Scenario | Swing assumptions | LP multiple (approx) | LP IRR (approx) | Tag |
|---|---|---|---|---|
| Sponsor base | 5.0% exit, year-2 refi returns 40%, rent plan achieved | 2.0x | 16% (as quoted) | 🟢 claim |
| Bull | 4.75% exit, all else per plan | ≈2.2x | ≈18–19% | 🔴 |
| Flat exit cap | 5.5% exit (= going-in), all else per plan | ≈1.65x | ≈11% | 🔴 |
| Modest expansion | 6.0% exit, all else per plan | ≈1.4x | ≈6% | 🔴 |
| Bear | 6.0% exit, refi unavailable (bridge extended), flat rents | ≈1.1x | ≈0–3% | 🔴 |

*Illustrative build. The deal discloses neither leverage nor cash-flow timing, so these are assumptions, not disclosed figures: ≈65% exit leverage on the 5.0%-cap value, ≈$15M of interim cash flow over the hold, and ≈$65M of the $100M total distributions arriving at exit. My reconstruction puts the base case near 19% IRR, not 16% (the inconsistency above), so the scenario rows apply the modeled IRR deltas to the sponsor's 16%. Treat the direction and magnitude as the finding, not the point estimates.*

**Exit-cap math, which needs no leverage assumption:** 🟢 on the same NOI, a 5.5% exit gives a sale price 9.1% below the 5.0% underwriting, and a 6.0% exit gives one 16.7% below. On a levered exit, LP equity absorbs that drop several times over.

**Net-to-LP vs the `05` comparator (`benchmark_comparator.py`, multifamily-value-add → VNQ 4.92% 10yr; 5-yr lock-up → ~300–400bps illiquidity hurdle):**

| LP net IRR used | Premium over VNQ | Read |
|---|---|---|
| 16.0% (if the 16% is already net) | ≈1108bps | Clears comfortably |
| 11.4% (if the 16% is gross; fee-drag script net, §4) | ≈644bps | Clears comfortably |
| ≈11% (flat 5.5% exit) | ≈608bps | Clears |
| ≈6% (6.0% exit) | ≈108bps | **Thin / fails**: below the illiquidity hurdle |

🟢 The duration-matched Treasury is currently the tighter floor (10yr ≈5.18%, 2026-09-24, per `05`). A 6% outcome is roughly a risk-free return for a 5-year illiquid, levered, single-asset position. The deal clears the lock-up only if the exit cap holds at or near going-in. The pro forma beating its own target says nothing about whether the lock-up is paid for. That depends on the exit cap.

Dispersion caveat (`05`, Preqin note): clearing the spread is necessary, not sufficient. This is also a single asset against VNQ's diversified basket, which raises the premium you should demand.

---

## 3. Where LP Returns Come From

**Decomposition of the 2.0x (≈$100M of distributions on $50M):** 🟡 inferred from stated terms plus the `01` value-add norm (cash-on-cash 5–8% after stabilization)

| Source | ≈ $ | Share of the $50M profit | What drives it |
|---|---|---|---|
| Interim operating cash flow | ≈$10–17M | ≈20–35% | Operations (lower in the renovation years 1–2, and after the refi as debt service rises) |
| Year-2 refi distribution | ≈$20M | 0% profit (return of capital) | **Leverage**: new agency debt, not operations |
| Exit proceeds | ≈$63–70M | ≈65–80% | Terminal value at a **5.0% cap** |

- **Exit-dependent (rule 3, `GEN-08`):** 🟡 roughly 65–80% of LP profit comes from the sale, above the 60% threshold. The refi raises IRR by returning capital early, but it doesn't add to the multiple. It also puts the remaining 60% of equity behind larger debt for years 3–5, so exit equity becomes more sensitive to the exit cap, not less.
- **Cap compression baked in (`EQUITY-06`):** 🟢 the 50bps compression alone lifts exit value 10% on the same NOI. 🔴 Illustratively, at ≈65% exit leverage that is ≈$17M of LP equity, about one-third of the projected profit, coming from the cap assumption rather than from renovations.
- **Unlevered overlay (`05`, `GEN-07`):** 🟢 NCREIF NPI (unlevered institutional RE) returned 5.00% for the trailing four quarters to Q2 2026, almost all of it income, and NPI residential returned 5.3% in 2025. Against a 16% levered IRR, ≈11 points come from leverage, assumed appreciation and cap compression rather than in-place operations. Value-add renovations are a real operating lever, but the stated plan layers three financing dependencies on top of it: cap compression, a year-2 refi and floating-rate bridge debt.
- **Read:** 🟡 the return is driven mainly by exit and leverage. The `GEN-07` + `GEN-08` + `EQUITY-06` cluster fires, and `EQUITY-07` (refi dependence) adds to it. This is a financing story.

---

## 4. Fee Stack Summary

**Fee inventory vs `02` (equity syndications):**

| Fee | Stated | `02` typical | `02` aggressive | Read |
|---|---|---|---|---|
| Acquisition | 2% (basis not stated) | 1–2% of equity, or 0.5–1.5% of price | >2.5% of equity or >2% of price | Top of range on equity (≈$1.0M). On purchase price it sits above the typical price range, right at the aggressive line, and is a larger dollar figure |
| Asset management | 1.5% annual (basis not stated) | 1–2% of equity raised | >2.5% | In range (≈$750k/yr, ≈$3.75M over 5 yrs on $50M). 🟡 If it stays on *equity raised* after the year-2 refi returns 40%, the fee equals ≈2.5% of the equity still invested |
| Disposition | 1% of sale price | 0.5–1% of sale price | >1.5% | Top of range. 🔴 On a levered sale, 1% of gross price is several times that share of LP exit equity. Confirm it doesn't stack with the brokerage commission |
| Promote | 20% over 8% pref, American | 15–30% over 6–10% pref | >30%, pref <6%, or none | In range |
| Catch-up | Not stated | 50 / 80 / 100% | 100% (`EQUITY-03`) | Gap |
| Loan placement (bridge) | Not stated | 0.5–1.5% of loan | >2% | Gap. Most debt-financed deals carry one |
| Refinance fee (year-2 agency) | Not stated | 0.5–1% of new loan | >1.5% | **Gap that matters**: the plan has a stated refi event |
| Construction management | Not stated | 3–5% of hard costs | >6% | Gap. Interior-renovation plans commonly carry one |
| Investor relations / admin | Not stated | 0.1–0.5% of equity or $1–3k/LP | >$5k/LP | Gap |

**Gross-to-net drag (`fee_drag_calculator.py`, 16% gross, 5-yr hold, 2% / 1.5% / 1% fees, 20% over 8%, undisclosed fees passed as 0):**

- **Total drag ≈ 464bps/yr → net LP IRR ≈ 11.4%** if the 16% is gross. Breakdown: recurring 150bps, one-time 60bps, promote 254bps. 🔴 Catch-up is ASSUMED at 100% (the script's default, not a disclosed term), so it is a §6 gap.
- At 0% catch-up, drag is ≈369bps and net is ≈12.3%. **The undisclosed catch-up alone is worth ≈95bps/yr to the LP.**
- **This is a floor.** It excludes the undisclosed loan-placement, refi, construction-management and admin fees. It also treats one-time fees as a % of equity, so if acquisition or disposition is charged on purchase or sale price, true drag is higher. 🟡
- At the flat-exit-cap outcome (≈11% gross), the same stack nets ≈7.0%, below the 8% pref the LP was offered. 🔴
- If the 16% is already net-to-LP, the drag is embedded and these figures are the gross-up the GP should be able to reproduce. The basis is the first question (`Q-FEE-01`).

---

## 5. Red Flags

**RED**

- **`EQUITY-06`: exit cap below going-in (5.0% vs 5.5%).** 🟢 The headline IRR has 50bps of unproven cap compression built in, worth a 10% higher sale price on the same NOI. LP exposure: a flat cap cuts the multiple to ≈1.65x, and expansion to 6.0% cuts it to ≈1.4x (🔴 illustrative). → `Q-EXIT-01`, `Q-DS-01`
- **`GEN-08`: exit-dependent IRR.** 🟡 ≈65–80% of LP profit comes from the sale (§3), above the 60% threshold. LP exposure: the return is a bet on the year-5 sale market, not on income. → `Q-DS-01`
- **`GEN-07`: financing story.** 🟡 Cap compression, a refi-funded capital return and floating bridge debt together carry ≈11 points of IRR above the 5.0% NCREIF NPI unlevered baseline. LP exposure: the return collapses if rates stay high or credit tightens at the year-2 refi or at exit. → `Q-DS-02`, `Q-DS-03`
- **`GEN-05` + `GEN-14`: unverified track record (RED cluster).** 🟢 "30% IRR across prior deals" states no basis (project, GP or net-to-LP), no realized-vs-unrealized split, no deal count and no exits. 30% sits roughly double `01`'s 12–15% realized value-add band. LP exposure: you have no validated evidence of LP outcomes. Treat it as no track record until restated. → `Q-GP-02`

**YELLOW–RED (treated as RED until answered)**

- **`EQUITY-07`: refi-dependent business plan.** 🟢 Returning 40% of equity requires an agency refi in year 2. Agency proceeds are sized on DSCR at that day's rates, and the 10yr Treasury is ≈5.18% at the `05` snapshot. LP exposure: if proceeds come in short, the 40% return shrinks or vanishes and the asset stays on floating bridge debt (the 2022–24 frozen-refi pattern). → `Q-EXIT-02`, `Q-RISK-01`
- **`GEN-15`: missing financials (as presented).** 🟢 No rent roll, T-12 or debt terms. LP exposure: neither the in-place NOI behind the 5.5% going-in cap nor the leverage can be tested. → `Q-RISK-03`

**YELLOW**

- **`GEN-11`: no distribution schedule.** 🟢 An IRR with no timing, and the 16% / 2.0x / 40%-in-year-2 figures don't reconcile (§2). LP exposure: you can't tell how back-loaded the return is. → `Q-DIST-01`
- **`GEN-13`: no sensitivity or downside case.** 🟢 A single-point pro forma, while `01` lists exit cap *with sensitivity* as essential. → `Q-DS-03`
- **`GEN-17`: essential category disclosure absent.** 🟢 `01` expects the GP's record on *prior multifamily exits*, the refi assumptions and the debt maturity. All are missing. → `Q-GP-02`, `Q-RISK-01`, `Q-EXIT-02`

**Probed, not fired (stated facts don't trigger them; the answers decide)**

- `GEN-10` (rate cap expiry): floating bridge stated, but cap strike, term and expiry unstated → `Q-RISK-02`. If the cap expires before the year-2 refi or the extension, this becomes RED.
- `GEN-09` (maturity inside the plan): hold stated, bridge maturity and extensions unstated → `Q-RISK-01`.
- `EQUITY-01` / `EQUITY-02` (American waterfall, clawback): a 20% promote is within the `02` range, so the structure isn't RED on its own. Clawback is unstated and matters if promote is paid on interim or refi distributions before the exit proves out → `Q-FEE-03`.
- `EQUITY-03` (catch-up) and `EQUITY-05` (cumulative pref): both unstated. The catch-up is worth ≈95bps/yr (§4) → `Q-FEE-03`, `Q-FEE-04`.
- `GEN-01` (co-invest): not stated → `Q-GP-01`.
- `GEN-02` (regulatory or litigation history): sponsor unnamed, background unknown → `Q-GP-03`.
- `GEN-06` (affiliate fees): property-management and construction-management providers unstated → `Q-FEE-02`.
- `GEN-16` (fee and waterfall disclosure): partial. Core fees are disclosed; catch-up, clawback, refi, loan-placement, construction-management and admin are not → `Q-FEE-01`.
- `GEN-12` (short trailing windows): no financials offered at all, covered under `GEN-15` → `Q-RISK-03`.
- `GEN-18` (rent growth vs submarket supply): the rent-growth assumption and submarket are unstated → `Q-MKT-01`.

**Not applicable:** `EQUITY-04` (8% pref is in range), `PREF-01`, `HML-01`–`05`, `CREDIT-01`–`02`, `GEN-19` (not office), `GEN-03` / `GEN-04` (no evidence either way).

**Clusters:** (1) **`GEN-07` + `GEN-08` + `EQUITY-06` = financing story**, compounded by `EQUITY-07`. (2) **`EQUITY-07` → `GEN-10` / `GEN-09`** is the 2022–24 failure chain: floating bridge debt, a cap of unknown expiry, and a refi that has to happen. (3) **`GEN-05` + `GEN-14`**: the track record gives you no validated LP-outcome data.

---

## 6. Missing Disclosures

Against `01` (multifamily value-add essentials) and `02` (equity fee stack):

**Core return story**
- Purchase price and price per unit; total capitalization (renovation budget, closing costs, reserves)
- In-place NOI behind the 5.5% going-in cap; **rent roll; T-12 actuals** (`01` essential)
- Renovation premium and rent-growth assumptions; submarket and supply pipeline
- **Exit cap sensitivity table** (`01` essential)
- Distribution schedule by year; whether 16% and 2.0x are gross or net-to-LP, and whether they share a basis

**Debt** (`01` essential: debt structure and maturity, refi assumptions)
- Bridge loan amount, LTV/LTC, spread, maturity, extension options and tests
- Rate cap: strike, term, expiry date, replacement-cost budget
- Agency refi assumptions: rate, DSCR, LTV, proceeds, and the fallback if proceeds come in short

**Fees and waterfall** (`02`)
- Basis of the acquisition fee (equity or price) and the asset management fee (equity raised or invested)
- GP catch-up % (🔴 **ASSUMED at 100% in the fee-drag script**); clawback; whether the pref is cumulative or compounding; whether promote is paid on interim or refi distributions
- Loan placement fee, refi fee, construction management fee, admin/IR fee
- Affiliated property manager or construction manager and their rates

**GP and LP terms**
- Sponsor identity; GP co-invest (cash, pari-passu?)
- **Realized, net-to-LP track record on prior multifamily exits** (`01` essential)
- Minimum investment; capital-call provisions; liquidity and transfer options; K-1 timing

---

## 7. GP Alignment

- **Co-invest:** Not stated. 🔴 Alignment is unverified. Whether it's cash, its size and pari-passu terms are all unknown (`GEN-01` probe).
- **Track record:** 🟢 "30% IRR across prior deals" is **unverified**. It doesn't say whether it is project-level, GP-level or net-to-LP, whether it is realized or marked, how many deals it covers, or whether any were multifamily exits. Under rule 5 a figure with no realized net-to-LP basis counts as no track record (`GEN-05`, `GEN-14`). 30% is far enough above `01`'s realized band that a project-level, unrealized or small-sample basis is the likeliest explanation (🟡), and it is what the GP has to rule out.
- **Waterfall alignment:** 🟢 8% pref and 20% promote are market terms (`02`). On a single-asset deal-by-deal structure, the open questions are the catch-up (≈95bps/yr to LP at stake), whether promote is paid on interim or refi cash before the exit proves out, and clawback.
- **Fee alignment:** 🟡 the fees are front- and middle-loaded: acquisition at close, asset management every year (and possibly on equity already returned after the refi), plus a likely refi fee. The GP gets paid at close and at the refi whether or not the 5.0% exit happens. The LP's upside depends on the exit.
- **Affiliate fees:** Not stated (`GEN-06` probe).

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the dodge) | Flag |
|---|---|---|---|
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Can't or won't split the IRR; "real estate always appreciates"; IRR falls below the 8% pref at a 5.5% exit | `GEN-08`, `EQUITY-06` |
| `Q-EXIT-01` | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap at or above 5.5%? | "Cap rates will compress"; no sensitivity offered; the IRR breaks at a flat cap | `EQUITY-06` |
| `Q-DS-02` | Strip out leverage and cap-rate compression. What is the unlevered, in-place return? | Treats the levered IRR as the only relevant figure; "leverage is just how the deal works" | `GEN-07` |
| `Q-DS-03` | What is the return in a bear case: flat rents, higher exit cap, no refinance? | A single-point pro forma; "we underwrite conservatively" with nothing to show; the "bear case" is still a gain | `GEN-13` |
| `Q-EXIT-02` | Does returning 40% of equity depend on the year-2 agency refi, and what happens to distributions if proceeds come in short or the refi isn't available? | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen" | `EQUITY-07` |
| `Q-RISK-01` | When does the bridge loan mature relative to the 5-year hold, what extension options and tests apply, and what's the plan if the refi slips? | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut | `GEN-09` |
| `Q-RISK-02` | When does the rate cap expire relative to maturity and the refi date, and what does extending it cost at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` |
| `Q-RISK-03` | Can you provide T-12 actuals, the current rent roll and complete debt terms? | T-3/T-6 only; rent roll withheld; "financials are confidential until you commit" | `GEN-15`, `GEN-12` |
| `Q-GP-02` | Can you restate the 30% as net-to-LP IRR on fully realized, exited deals only, listing every deal, including multifamily exits? | Offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked | `GEN-05`, `GEN-14`, `GEN-17` |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms | `GEN-01` |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement or investor litigation? | "Nothing material"; blames the LP or regulator; a search turns up something undisclosed | `GEN-02` |
| `Q-FEE-01` | Can you provide the complete fee schedule (including loan placement, refi, construction management, admin and the basis of each fee) and the full waterfall? Are the 16% and 2.0x gross or net-to-LP? | "Standard market fees"; a partial list; "the PPM has it" without producing it | `GEN-16` |
| `Q-FEE-02` | Which service providers are GP-affiliated, what do they charge, and are the rates benchmarked to third parties? | "All arm's-length" without naming providers; affiliate fees undisclosed | `GEN-06` |
| `Q-FEE-03` | The waterfall is deal-by-deal. What is the catch-up rate, is promote paid on interim or refi distributions, and is there a clawback? | Can't explain the catch-up; no clawback despite interim promote; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` |
| `Q-FEE-04` | Is the 8% pref cumulative, and does unpaid pref carry forward and compound? | Non-cumulative; simple-only with no carry-forward | `EQUITY-05` (`EQUITY-04` checked: 8% is in range) |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the rent-growth and renovation-premium assumptions? | Sun Belt metro optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged | `GEN-18` |
| `Q-DIST-01` | What is the projected distribution schedule by year, and how do 16% and 2.0x reconcile with 40% returned in year 2? | "We'll distribute when the deal supports it"; no milestones; can't reconcile the figures | `GEN-11` |
| `Q-LIQ-01` | What are my options if I need to exit before the hold ends? | "A secondary market may develop"; "we'll try to accommodate"; silence | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-DIST-02` | When are capital calls expected, and what happens on a missed or late call? *(Close to must-ask here: a failed refi on floating bridge debt is the usual route to a capital call.)* | "Calls as needed" with no notice period; punitive dilution buried in the docs | — |
| `Q-GP-04` | How have headcount and deal-monitoring capacity grown alongside AUM? | AUM multiplied while the team stayed flat; no named asset manager | `GEN-04` |
| `Q-LIQ-02` | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist

Third-party verification still needed:

- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, clawback, promote on interim or refi cash), pref terms, every fee and its basis, and capital-call and dilution provisions.
- [ ] **Sponsor background:** SEC / FINRA / state regulator search and a litigation search on the sponsor and its principals.
- [ ] **Track-record verification:** a deal-by-deal realized list, plus distribution statements or K-1s from prior-deal LPs (reference calls with two or three of them).
- [ ] **Lender documents:** bridge term sheet or loan agreement (maturity, extensions, tests), rate cap confirmation (strike and expiry), and an indicative agency sizing at current rates.
- [ ] **Financials:** rent roll and T-12, checked against the 5.5% going-in cap.
- [ ] **Market evidence:** independent rent comps for renovated units and submarket supply and absorption data.
- [ ] **Valuation:** appraisal or broker opinion of value, with exit-cap evidence for comparable stabilized sales.
- [ ] **Fee benchmarking:** quotes or comparables for any affiliated property-management or construction-management providers.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** 🟢 The deal discloses enough to underwrite the core return story: hold, return, fees, pref, promote, waterfall type, cap rates, debt type and refi plan. That story is a **financing story**. Three financing dependencies support the return: a 5.0% exit cap below the 5.5% going-in (`EQUITY-06`), a year-2 agency refi needed to return 40% of equity (`EQUITY-07`), and floating-rate bridge debt with no disclosed cap or maturity. ≈65–80% of profit comes from the sale (`GEN-08`, 🟡), and the return sits ≈11 points above the unlevered NCREIF NPI baseline (`GEN-07`, 🟡). The fees and promote are market-standard (`02`). The weak points are the exit and refi assumptions and the unverified 30% track record (`GEN-05` / `GEN-14`). It isn't a Pass on the merits, because the 🔴-illustrative flat-cap case (≈11%) still clears the pref and the VNQ + illiquidity hurdle. Whether that holds depends on leverage and debt terms the GP hasn't disclosed. Those make it a set of conditions, not a reason to Pass.

**Biggest swing factor: the exit cap**, and behind it the year-2 refi. Moving from 5.0% to 5.5% removes ≈5 points of IRR. At 6.0% the deal falls below its own 8% pref and fails the illiquidity hurdle (🔴 illustrative). If the refi fails as well, the outcome is roughly return of capital.

**Conditions (each must be met, or the verdict becomes Pass):**
1. The GP's own model shows LP net IRR at or above the 8% pref at a **5.5% exit cap**, with a full exit-cap sensitivity (`Q-DS-01`, `Q-EXIT-01`, `Q-DS-03`).
2. Bridge **maturity and extensions run past the year-2 refi with room to spare**, the **rate cap covers through that date** (or extension is budgeted), and there is a stated fallback if agency proceeds come in short (`Q-RISK-01`, `Q-RISK-02`, `Q-EXIT-02`).
3. The 30% is restated as **realized, net-to-LP, deal-by-deal**, with multifamily exits shown (`Q-GP-02`).
4. The 16% / 2.0x are confirmed **net-to-LP**, reconciled to a year-by-year distribution schedule (`Q-FEE-01`, `Q-DIST-01`).
5. Catch-up, clawback, refi and loan-placement fees, and the fee bases are disclosed, and the drag stays close to the ≈464bps floor (`Q-FEE-01`, `Q-FEE-03`).
6. Meaningful GP cash co-invest on pari-passu terms, and a clean background check (`Q-GP-01`, `Q-GP-03`).

**Who it suits.** An LP who can commit for 5+ years (longer if the refi or exit slips), can hold capital for a possible call if the refi fails, already has diversified real-estate exposure, and is knowingly taking a rate-path and exit-cap bet in exchange for a return that clears public REITs only if the exit cap holds.

**What would have to be true.** Renovations lift NOI enough that the deal works at a flat 5.5% exit. Agency debt at year-2 rates sizes to roughly $20M of cash-out. The bridge and its rate cap outlast any delay. The sponsor's realized net-to-LP record holds up somewhere near the 12–15% that `01` shows the category actually delivers.
