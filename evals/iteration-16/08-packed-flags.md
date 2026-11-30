# Eval fixture 08
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

**Verdict: Pass** (on the merits). Two GP-behavior REDs on stated facts (zero sponsor capital, a principal named in a prior SEC action), a structural RED cluster (American waterfall, 50% promote, no clawback), and a rate cap that expires before the loan matures. No GP answer turns these stated terms into a fundable deal.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily (value-add vs core not stated; screened against value-add, the dominant syndication category in `01`) | 🟢 / 🟡 |
| Deal type | Equity syndication, single asset | 🟢 |
| Sponsor | Not stated (name). Contributes no capital: "our expertise is our investment." One principal named in a prior SEC action. | 🟢 |
| Geography / submarket | Not stated | — |
| Minimum investment | Not stated | — |
| Hold period | Not stated (`01` multifamily value-add norm: 5–7 yrs) | — |
| Raise size / equity / purchase price | Not stated | — |
| Claimed return (IRR, multiple, cash-on-cash) | Not stated as a figure; projections show an upside case only | 🟢 |
| Gross vs net basis of projections | Not stated | — |
| Waterfall | American (deal-by-deal), 50% promote, no clawback | 🟢 |
| Preferred return / catch-up | Not stated | — |
| Other fees (acquisition, asset mgmt, disposition, financing, admin) | Not stated | — |
| Debt | Floating rate; rate cap expires in ~12 months (≈ Nov 2027); loan matures 2028 | 🟢 |
| Track record | All current, unrealized marks; no exits cited | 🟢 |

---

## 2. Return Stress-Test

No return figure, hold, pref or fee schedule was given, so every number below rests on 🔴 ASSUMED inputs (the calculator's demo defaults: 15% gross, 7-yr hold, 8% pref, 100% catch-up; every undisclosed fee passed as 0). The only stated economic input is the 50% promote. Read these as the *shape* of the deal, not its return. None of them decide the verdict.

**Swing assumptions (named):**
1. **Debt service after the rate cap expires (≈ Nov 2027).** From that date to the 2028 maturity the loan floats uncapped. The Treasury curve is upward-sloping and moved 50–70 bps higher between the June and September 2026 snapshots (3mo 4.24%, 2yr 4.87%, 10yr 5.18%), so cap replacement pricing is unlikely to be cheap. 🟡
2. **Refinance or sale at the 2028 maturity.** That date falls roughly 1–2 years from today, inside any normal multifamily hold (`01`: 5–7 yrs). The plan either refinances or sells into whatever market exists then. 🟡 (hold unstated)
3. **Exit cap rate.** `01` names it the single biggest swing in most multifamily pro formas. Not disclosed. 🔴

| Case | Gross deal IRR (🔴 assumed) | Net LP IRR (`fee_drag_calculator.py`, 50% promote, other fees 0) | Promote drag | vs VNQ (`benchmark_comparator.py`, 7-yr) |
|---|---|---|---|---|
| Bull (the sponsor's only case, figures not given) | 15% | 9.02% | 598 bps/yr | +410 bps; hurdle ~400–600 bps: **CLEARS (thin)** |
| Base | 10% | 6.56% | 344 bps/yr | +164 bps: **THIN / FAILS** |
| Bear (cap expires, refi at higher rate or forced sale, cap-rate expansion) | 6% (below the assumed 8% pref) | 6.00% (no promote earned on these inputs) | 0 | +108 bps (arithmetic from the same comparator): **fails** |

**Readings:**
- **Even the upside case only barely clears.** The sponsor's best case, run through a 50% promote, lands at about 9% net. That is ~410 bps over VNQ's 4.92% 10-yr and ~384 bps over the 10-yr Treasury (5.18%), the tighter floor at this snapshot (`05`). At a 7-yr lock-up the hurdle is ~400–600 bps, so it sits at the very bottom of the band. If the hold is 5 years the hurdle drops to ~300–400 bps and the same 9.02% clears comfortably, which is one more reason the hold must be disclosed.
- **The 9.02% is a ceiling, not an estimate.** Every non-promote fee was passed as 0 because none were disclosed. The `02` worked example's non-promote stack (2% acquisition, 1.5% asset mgmt, 1% disposition, 0.3% admin) adds roughly 225 bps/yr. If this deal carries anything like it, the upside case falls to the high-6% range and fails the hurdle. 🔴
- **Single-asset concentration raises the bar** (`05`, illiquidity framework). One building against VNQ's basket of hundreds is not a clean swap, so the hurdle should sit at the top of the band, not the bottom.
- **Bear-case caveat on "no promote earned":** with no clawback (`EQUITY-02`), any promote paid on interim distributions (operating cash or a refi) before a losing exit stays with the GP. The calculator's 0 bps in the bear row assumes nothing was paid early. 🟡
- **No downside case was provided** (`GEN-13`), so the sponsor has not shown what swing 1 (cap expiry) does to distributions. That is the case an LP most needs.

---

## 3. Where LP Returns Come From

Cannot be decomposed from what was disclosed: no going-in cap, exit cap, leverage, NOI or distribution schedule. 🔴 The exit-dependence test (`GEN-08`, >60% of return from terminal value) and the financing-story test (`GEN-07`, `EQUITY-06`) are **probed, not fired**.

Indicators point toward a financing and exit story, all 🟡:
- **Unlevered baseline.** NCREIF NPI trailing four quarters to Q2 2026 is 5.00%, almost all income (latest quarter: 1.17% income, 0.12% appreciation; residential 2025: 5.3%). Any projected levered return well above ~5% is coming from leverage and assumed appreciation, not operations (`05`, unlevered overlay).
- **Floating-rate leverage with a cap that runs out before maturity.** The return depends on the rate path (`GEN-10`) and on the 2028 refinance or sale (`GEN-09`, `EQUITY-07` probe).
- **No distribution schedule.** Without one, nothing shows how much LP capital comes back as cash flow before the exit (`GEN-11`, probed).

Ask for the split directly (`Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`). If more than 60% of the projected LP IRR comes from the exit, or the deal relies on exit cap below going-in cap, the financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`) fires on top of everything below.

---

## 4. Fee Stack Summary

| Fee | Disclosed | `02` norm | Read |
|---|---|---|---|
| Promote / carry | **50%** 🟢 | 15–30% above 6–10% pref; aggressive >30% | **Far above the aggressive threshold** (`02`). With an assumed 8% pref and 100% catch-up, the GP takes 50% of total profit. |
| Preferred return | Not stated | 6–10%, cumulative | Unknown whether any pref exists (`EQUITY-04` probe) |
| Catch-up | Not stated | 50–100% | Unknown (`EQUITY-03` probe) |
| Acquisition | Not stated | 1–2% of equity | Passed as 0 |
| Asset management | Not stated | 1–2% of equity/yr | Passed as 0 |
| Disposition | Not stated | 0.5–1% of sale | Passed as 0 |
| Loan placement / refinance | Not stated | 0.5–1.5% / 0.5–1% of loan | Passed as 0. A 2028 maturity makes a refi fee likely. |
| Admin / IR | Not stated | 0.1–0.5% of equity | Passed as 0 |
| Affiliate fees (property mgmt, construction mgmt) | Not stated | Disclosed and benchmarked | `GEN-06` probe |

**Gross-to-net drag: ≈598 bps/yr from the promote alone** (🔴 at the assumed 15% gross, 7-yr, 8% pref, 100% catch-up). That is the **floor** on total drag because every other fee is undisclosed and entered as 0. For scale, the same run at a market-norm 20% promote gives 217 bps/yr, so the 50% promote costs the LP about 380 bps/yr more than a norm-range promote. Total drag cannot be computed from this disclosure, and that is the finding (`GEN-16`).

---

## 5. Red Flags

### RED

| ID | Flag | Mechanism → LP exposure | Tag |
|---|---|---|---|
| `GEN-01` | Zero GP co-investment | The sponsor puts in no capital. It earns fees and a 50% promote whatever happens to LP capital, so alignment is asserted, not structural. "Our expertise is our investment" is, almost word for word, the bad-answer signal `04` lists for `Q-GP-01`. | 🟢 |
| `GEN-02` | Prior regulatory action | A principal was named in a prior SEC action. Per `03`, that signals a pattern of investor harm or compliance failure. Nature, outcome and date are unknown. | 🟢 (fact) / 🔴 (details) |
| `GEN-14` | Unrealized-only track record | Every cited result is a current mark, self-reported and unproven. The sponsor has not shown it can exit and return capital, so the track record is unverified. (`GEN-05`: whether the marks are project-level or net-to-LP is not stated. Probe, and treat as the `GEN-14` + `GEN-05` RED cluster until restated.) | 🟢 |
| `EQUITY-01` | American waterfall with high promote | The promote is paid as distributions occur rather than after LP capital and pref are fully returned. At 50%, more than 20 points above the `02` aggressive threshold, the GP's share of any interim distribution is large. In a single-asset deal the cross-deal version of this risk is muted; the interim-distribution version (operating cash, a 2028 refi) is not. | 🟢 terms / 🟡 single-asset read |
| `EQUITY-02` | No clawback in a deal-by-deal waterfall | Promote the GP takes on early distributions or a refi is never returned if the eventual exit loses LP capital. Paired with `EQUITY-01` and a 50% promote, `03` scores this combination RED. | 🟢 |
| `GEN-10` | Rate-cap expiry risk | The cap expires in about 12 months (≈ Nov 2027); the floating-rate loan matures in 2028. That leaves months of uncapped floating debt service immediately before a forced refi or sale. It is the 2022–24 pattern exactly: the cap expires, rates stay elevated, refi markets tighten, debt service spikes and distributions disappear, often followed by a capital call. | 🟢 |

### YELLOW–RED / YELLOW

| ID | Flag | Severity | Mechanism → LP exposure | Tag |
|---|---|---|---|---|
| `GEN-16` | Fee / waterfall disclosure incomplete | YELLOW–RED (treat as RED until the schedule is produced) | Pref, catch-up and every non-promote fee are absent, so total drag is unknowable. Undisclosed fees are still paid. | 🟢 (absence) |
| `GEN-13` | No downside case | YELLOW | Upside-only projections hide how fragile the return is to the cap expiry, the 2028 refi and the exit cap: the three swings that matter here. | 🟢 |

### Probed, not fired (stated facts insufficient; each routes to a must-ask)

- `GEN-09`: debt matures in 2028, hold unstated. Probed per the maturity-stated, hold-unstated trigger. 2028 falls inside any normal multifamily hold, so this will almost certainly fire once the hold is disclosed (🟡). → `Q-RISK-01`
- `EQUITY-07`: no refi plan stated. Probe only. → `Q-EXIT-02`
- `GEN-07`, `GEN-08`, `EQUITY-06`: no return decomposition, leverage or cap rates disclosed. → `Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`
- `GEN-11`: no distribution schedule (no IRR quoted either). → `Q-DIST-01`
- `EQUITY-03`, `EQUITY-04`, `EQUITY-05`: catch-up and pref undisclosed. → `Q-FEE-03`, `Q-FEE-04`
- `GEN-06`: affiliate providers undisclosed. → `Q-FEE-02`
- `GEN-12`, `GEN-15`: rent roll, T-12 and complete debt terms not shown. → `Q-RISK-03`
- `GEN-18`: no rent-growth assumption or submarket disclosed. → `Q-MKT-01`

### Clusters
- **GP alignment and conduct:** `GEN-01` + `GEN-02` + `GEN-14` (+`GEN-05`). No capital at risk, a regulatory history, and no realized results. Each is RED alone; together nothing on the sponsor side is verified.
- **Structure:** `EQUITY-01` + `EQUITY-02` + a 50% promote. The GP's economics are front-loaded and cannot be recovered, with nothing invested.
- **Debt (2022–24 pattern):** `GEN-10` + probed `GEN-09` / `EQUITY-07`, made worse by `GEN-13`. The single scenario most likely to impair capital is the one the projections leave out.
- **Incentive interaction (🟡):** zero co-invest plus a 50% uncapped promote plus no clawback gives the sponsor an option-like payoff. It gains from risk-taking (stay floating, refi aggressively, push the exit) and loses nothing on the downside. That combination is the alignment failure, more than any single term.

---

## 6. Missing Disclosures

Against the `01` multifamily essential disclosures and the `02` equity-syndication fee inventory:

- **Rent roll and T-12 actuals** (`01`; `GEN-12` / `GEN-15` probe)
- **Pro forma exit cap with sensitivity** (`01`; only an upside case shown)
- **Debt structure in full:** loan amount / LTV, spread and index, amortization, extension options and their conditions, prepayment terms, cap strike and replacement cost (`01`)
- **Refi assumptions at the 2028 maturity** (`01`)
- **GP track record on prior multifamily *exits*** (`01`; only unrealized marks given)
- **Hold period**, which is also what decides `GEN-09`
- **Claimed return figure and basis** (IRR, equity multiple, cash-on-cash; gross or net to LP)
- **Distribution schedule** (`GEN-11`)
- **Preferred return** (rate, cumulative?, compounding?) and **catch-up rate** (`02` waterfall mechanics)
- **Full fee schedule:** acquisition, asset management, disposition, loan placement / refinance, admin / IR (`02`)
- **Affiliate service providers and their fees** (`GEN-06`)
- **The SEC action:** which principal, the allegations, the outcome or sanctions, the date, and that principal's current role in this deal
- **Sponsor identity, submarket, raise size, minimum, capital-call provisions, LP liquidity / transfer terms**
- **Calculator inputs ASSUMED (§2, §4):** gross IRR 15, hold 7 yrs, pref 8, catch-up 100; all non-promote fees entered as 0

---

## 7. GP Alignment

- **Co-invest:** **none, stated** (🟢). No cash, pari-passu or otherwise. "Expertise" is not capital at risk. `Q-GP-01`'s bad-answer signal ("Our sweat equity is our investment") has already been given.
- **Track record:** **unverified** (🟢). All current, unrealized marks; no realized, net-to-LP exits. Under the skepticism contract that counts as no track record. Basis (project-level vs net-to-LP) unknown (`GEN-05`).
- **Conduct:** a principal named in a prior SEC action (🟢). Details unverified (🔴); requires independent background and regulatory search, not the sponsor's own account.
- **Waterfall alignment:** poor (🟢). 50% promote, deal-by-deal, no clawback. The sponsor shares heavily in upside, puts nothing at risk, and returns nothing if the exit fails.
- **Affiliate fees:** unknown (🔴).
- **Net read:** every alignment lever an LP normally relies on (capital at risk, a realized record, a clean history, promote discipline, a clawback) is absent or negative on the stated facts.

---

## 8. Questions for the GP

Per the Verdict these are re-screen conditions, not a path to commitment on current terms. Every one below is must-ask unless marked. Nice-to-asks whose `03` flag fired are escalated.

**Must-ask**

| ID | Question (short) | Bad-answer signal (the specific dodge) | Fired / probed flag |
|---|---|---|---|
| `Q-GP-03` | Regulatory action, enforcement or investor litigation, for you or any principal? | "Nothing material"; blames the regulator or the LP; an independent search turns up something not disclosed. | `GEN-02` (fired) |
| `Q-GP-01` | How much of your own capital is in this deal, on LP terms? | "Our sweat equity is our investment" (already given); a fee waiver presented as co-invest; a token amount on better terms. | `GEN-01` (fired) |
| `Q-GP-02` | Restate the track record as net-to-LP IRR on fully realized exits only. | Only project- or GP-level IRR; "most deals are still performing"; can't separate realized from marked. | `GEN-14` (fired), `GEN-05` |
| `Q-RISK-02` | When does the cap expire relative to maturity, and what does extending it cost at current pricing? | Cap expires before maturity (already true) with the extension cost unmodeled; "rates should be lower by then." | `GEN-10` (fired) |
| `Q-RISK-01` | When does the debt mature relative to the hold, and what is the refi or extension plan? | Maturity inside the hold; "we'll refinance" with no terms; no plan if refi markets close. | `GEN-09` (probed) |
| `Q-EXIT-02` | Does the plan depend on a refinance, and what happens to distributions if it isn't available on assumed terms? | Capital return needs a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` (probed) |
| `Q-FEE-03` | Deal-by-deal or whole-of-fund, and is there a clawback? | Deal-by-deal, high promote, no clawback (already stated); can't explain the catch-up; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` (fired) |
| `Q-FEE-04` | What pref do LPs get before promote, and is it cumulative and compounding? | Pref below 6% or none; non-cumulative. | `EQUITY-04`, `EQUITY-05` (probed); `EQUITY-03` catch-up |
| `Q-FEE-01` | The complete fee schedule and the full waterfall. | "Standard market fees"; a partial list; "the PPM has it" without producing it. | `GEN-16` (fired) |
| `Q-FEE-02` | Which providers are GP-affiliated, what do they charge, and are rates benchmarked? | "All arm's-length" without naming providers; no benchmark. | `GEN-06` (probed) |
| `Q-DS-03` | What is the return in a bear case: flat rents, higher exit cap, no refinance? | No downside offered; "we underwrite conservatively" with nothing to show; a bear case that still shows a gain. | `GEN-13` (fired) |
| `Q-DS-01` | What share of LP IRR comes from cash flow vs exit, and what is the IRR at a flat exit cap? | Won't decompose; "real estate always appreciates"; IRR drops below the pref at a flat cap. | `GEN-08`, `EQUITY-06` (probed) |
| `Q-DS-02` | Strip out leverage and cap compression: what is the unlevered in-place return? | Levered IRR is the only figure; "leverage is just how the deal works." | `GEN-07` (probed) |
| `Q-EXIT-01` | Exit cap vs going-in cap, and the IRR at exit cap ≥ going-in? | Exit below going-in on "cap rates will compress"; no sensitivity. | `EQUITY-06` (probed) |
| `Q-RISK-03` | T-12, rent roll and complete debt terms. | T-3/T-6 only; "confidential until you commit." | `GEN-12`, `GEN-15` (probed) |
| `Q-DIST-01` | The distribution schedule, and when LP capital starts coming back. | "When the deal supports it"; no milestones. | `GEN-11` (probed) |
| `Q-MKT-01` | Submarket supply and absorption behind the rent-growth assumption. | Metro-level optimism; no supply pipeline acknowledged. | `GEN-18` (probed) |
| `Q-LIQ-01` | My options if I need out before the hold ends? | "A secondary market may develop"; "we'll try to accommodate." | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-DIST-02` | Capital-call expectations and the penalty for a missed call. Raise this toward must-ask given `GEN-10`: capital calls were the 2022–24 consequence of cap expiry. | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-GP-04` | Team and monitoring capacity vs AUM. | AUM grew while the team stayed flat; no named asset manager. |
| `Q-LIQ-02` | K-1 delivery timing and history. | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist

Third-party verification. Needed only if a materially re-structured offer comes back (see Verdict).

- [ ] **Regulatory background:** SEC enforcement actions and litigation releases, FINRA BrokerCheck, state securities regulators and court records for every principal. Confirm the action's substance, outcome and date independently of the sponsor.
- [ ] **PPM and operating agreement, read in full:** waterfall, pref, catch-up, clawback (or its absence), every fee, affiliate arrangements, capital-call and dilution provisions, removal-of-GP rights, transfer restrictions.
- [ ] **Loan documents and lender confirmation:** maturity date, extension options and their tests (DSCR / debt yield), rate cap strike, expiry and replacement-cost requirement, recourse and carve-outs.
- [ ] **Rate cap replacement quote** from an independent hedge provider for coverage from expiry to maturity.
- [ ] **Appraisal / broker opinion of value and sales comps** to test the exit cap and current LTV.
- [ ] **Rent roll and T-12 actuals**, reconciled to bank statements or audited financials where possible.
- [ ] **Submarket supply and absorption** from a third-party data provider.
- [ ] **Track-record verification:** for each marked deal, the valuation method and who set the mark; references from LPs in prior deals, ideally one that has had a distribution event.

---

## 10. Verdict

**Pass** (on the merits)

*Screening output only, not investment advice.*

**Reasoning.** Under the decision rule, a GP-behavior or structural RED on stated terms that no GP answer could cure is a Pass on the merits. This deal has several:
- **`GEN-01`:** the sponsor has stated it is putting in no capital. That is a stated term, not a gap an answer fills.
- **`GEN-02`:** a principal named in a prior SEC action is a historical fact. Context can explain it but not erase it, and here it comes alongside every other alignment failure.
- **`EQUITY-01` + `EQUITY-02` at a 50% promote:** these are the stated deal terms. Only renegotiation changes them.
- **`GEN-14`:** an unrealized-only record means nothing about this sponsor is proven.
- **`GEN-10`:** the cap expires roughly a year before a 2028 maturity. This is a debt fact, curable only by buying an extension the sponsor has not budgeted or shown.

The verdict uses only 🟢 stated facts. None of the 🔴 calculator figures in §2 and §4 are load-bearing; they show only that even the sponsor's own upside case, after a 50% promote, barely clears a public-REIT-plus-illiquidity hurdle before any other fees.

**Biggest swing factor:** the rate cap expiring (≈ Nov 2027) ahead of the 2028 maturity. Uncapped floating debt service runs straight into a forced refinance or sale, which is exactly the scenario the upside-only projections leave out (`GEN-10`, with `GEN-09` / `EQUITY-07` likely once the hold and refi plan are disclosed). Under the no-clawback waterfall, any promote paid before that point stays with the GP.

**Who it suits:** no passive LP on these terms. The structure pays the sponsor for upside and charges it nothing for downside, and the LP carries the full debt-rollover risk.

**What would have to be true to re-screen** (a different offer, not answers to questions):
1. Material GP cash co-investment on pari-passu terms.
2. Full written disclosure of the SEC matter, confirmed by an independent background check, with that principal's role in this deal clear.
3. Promote cut into the `02` norm range (15–30%) above a market pref (≥6–10%, cumulative), with a secured clawback or a structure that pays no promote before LP capital and pref are returned.
4. A rate cap extended (or replacement funded in reserves) through maturity, plus a modeled refi or extension path at current rates.
5. A real downside case (flat rents, higher exit cap, no refinance) that LP capital survives.
6. A realized, net-to-LP track record on prior multifamily exits.
7. Full disclosure of hold, return basis, distribution schedule, fee stack, affiliates, rent roll and T-12.
