# Eval fixture 01
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pursue with conditions.** As presented this is a financing story (`GEN-07` + `GEN-08` + `EQUITY-06`): the 16% IRR rests on a 5.0% exit cap below the 5.5% going-in cap, with an estimated 63–73% of profit arriving at sale, all on floating-rate bridge debt whose maturity and rate cap aren't disclosed. The deal is worth more diligence only if it still clears the hurdle at a flat exit cap and the debt terms hold up through the full hold. Biggest swing factor: the exit cap.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated / from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication (single asset) 🟢 |
| Sponsor | Not stated |
| Geography | "Sun Belt". Metro and submarket not stated |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 (in line with the 5–7 yr value-add norm, `01`) |
| Raise | $50M equity 🟢; 280 units 🟢 (≈$179k of LP equity per unit 🟡; purchase price, loan amount and capex budget not stated) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP: not stated** |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up, clawback, cumulative/compounding: not stated |
| Caps | Going-in 5.5%, exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. LTV, maturity, extensions, rate cap: not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Fee bases not stated |
| Track record | "30% IRR track record across prior deals" 🔴 unverified (no realized/unrealized split, no net/gross basis, no deal count) |
| Distribution schedule | Not stated |
| GP co-invest | Not stated |

---

## 2. Return Stress-Test

**IRR basis matters first.** The deck doesn't say whether 16% is gross or net to LP. Both readings are run below (rule: never gross-to-gross).

| Reading | Net-to-LP IRR | Premium over VNQ (4.92% 10yr) | 5-yr illiquidity hurdle | Result |
|---|---|---|---|---|
| 16% is net | 16.0% 🟢 | ≈1,108 bps | ~300–400 bps | Clears comfortably |
| 16% is gross, no catch-up | ≈12.3% 🔴 | ≈739 bps | ~300–400 bps | Clears comfortably |
| 16% is gross, 100% catch-up | ≈11.4% 🔴 | ≈644 bps | ~300–400 bps | Clears comfortably |

(`scripts/benchmark_comparator.py --deal-type multifamily-value-add --hold-years 5`; net figures from `scripts/fee_drag_calculator.py`, §4.)

Against the duration-matched floor: the 10yr Treasury is 5.18% (FRED, 2026-09-24), which **out-yields VNQ's trailing decade**. That makes the Treasury the tighter floor right now. Even the 11.4% reading sits ≈620 bps above it.

**Context from `01`/`05`:** value-add multifamily targets 14–18% net, but realized vintages cluster at **12–15% net blended** 🟢. Preqin's value-added median is 12.4% with a 12.2-pt interquartile range 🟢. A 16% claim is above where realized deals typically land. Top quartile is a narrow door.

**Scenarios.** 🔴 These are illustrative. Debt terms and NOI weren't disclosed, so I assumed **exit LTV 55–65%**, level distributions, and the sponsor's 16% treated as net. If 16% is gross, take another ~370–460 bps off each row. The three swing assumptions are **exit cap, NOI/rent growth (renovation premiums achieved), and debt cost / refi availability.**

| Case | Swing assumptions | LP IRR | Multiple | vs hurdle |
|---|---|---|---|---|
| Bull | Exit cap 4.75% | ≈18–19% | ≈2.2x | Clears |
| Base (sponsor) | Exit cap 5.0% | 16.0% | 2.0x | Clears |
| Flat exit cap | Exit cap = going-in 5.5% | ≈10.0–11.4% | ≈1.55–1.65x | Clears (≈508–650 bps over VNQ) |
| Exit cap above going-in | Exit cap 6.0% | ≈3.6–6.9% | ≈1.17–1.36x | **Thin to fails** (≈198 bps at best; −132 bps at worst) |
| Bear | Exit cap 6.0%, NOI 10% below plan, distributions halved (e.g. rate-cap expiry lifts debt service) | ≈−9.5% to −2.1% | ≈0.63–0.90x | **Fails, with capital loss** |

**Read:** the sponsor case and the flat-cap case both clear the bar, *if 16% is net*. The return turns fragile fast once the exit cap rises above going-in. Every 25 bps of exit-cap expansion cuts gross sale value by ~5% (5.0/5.25), and the leverage multiplies that loss on the equity. No sensitivity or downside case was provided (`GEN-13`).

---

## 3. Where LP Returns Come From

- **In-place, unlevered:** the 5.5% going-in cap 🟢 is the asset's starting unlevered yield. It sits right next to the NCREIF NPI unlevered baseline (5.00% trailing 4Q, almost all income; residential 5.3% in 2025) 🟢. That's the operating floor.
- **The rest, ~10.7 pts of the 16%,** comes from leverage, renovation-driven NOI growth, and cap-rate compression. The renovations are the genuine asset story. The leverage and cap compression are the financing story, and nothing disclosed separates the two.
- **Exit vs cash flow** 🟡: a 16% IRR together with a 2.0x multiple over 5 years is a tight constraint. Level distributions consistent with both numbers are ~5.3%/yr, which puts **~73% of profit at exit**. A ramping schedule (low during renovations, rising after) still puts **~63% at exit**. To get the exit share under 60%, distributions would need to average ~8%/yr from year one. That's the top of the 5–8% *post-stabilization* range in `01`, and it's unlikely mid-renovation. **>60% exit-dependent → `GEN-08`.**
- **Cap compression alone** 🟢/🔴: at the same NOI, a 5.0% exit cap prices the asset **10% above** a 5.5% exit (5.5/5.0; 🟢 arithmetic). At an assumed 55–65% exit LTV (🔴), that 10% equals **~35–45% of the projected 1.0x profit**. The flag doesn't rest on the LTV figure: `EQUITY-06` fires on the stated caps alone.
- **Conclusion:** exit-dependent (`GEN-08`), resting on an aggressive exit cap (`EQUITY-06`), levered with floating bridge debt. That's the financing-story cluster (`GEN-07`).

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2% 🟢 (basis not stated) | 1–2% of equity, or 0.5–1.5% of price; aggressive >2.5% equity / >2% price | Top of range if on equity (≈$1.0M). If on purchase price it sits **at the aggressive edge**, and the fee is larger relative to equity |
| Asset management | 1.5%/yr 🟢 (basis not stated) | 1–2% of equity, annual; aggressive >2.5% | In range (≈$750k/yr, ≈$3.75M over 5 yrs, if on equity raised) |
| Disposition | 1% 🟢 (presumably of sale price) | 0.5–1% of sale price; aggressive >1.5% | Top of range. On a sale price this scales with leverage, and it can stack with brokerage commission |
| Promote | 20% over 8% pref 🟢 | 15–30% over 6–10% pref | In range |
| Catch-up | Not stated | 50/80/100% common | ASSUMED in the calculator (0% and 100% bracketed) |
| Loan placement / refi | Not stated | 0.5–1.5% of loan per event | Passed as 0. Bridge financing usually carries one, and a refi would add another |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity, or $1–3k/LP | Passed as 0 |
| Construction mgmt | Not stated | 3–5% of hard costs (value-add) | Not modeled. Common on renovation plans |
| Property management (affiliate?) | Not stated | n/a | Possible affiliate stacking, unknown (`GEN-06`) |

**Total gross-to-net drag: ≈460 bps/yr** (screening figure, 100% catch-up ASSUMED). With no catch-up it's ≈370 bps/yr.
Breakdown: recurring 150 bps, one-time 60 bps, promote 159–254 bps. On a 16% gross, LP net comes out ≈11.4–12.3%.
(`scripts/fee_drag_calculator.py --gross-irr 16 --hold-years 5 --carry 20 --hurdle 8 --catch-up {0,100} --acquisition-fee 2 --disposition-fee 1 --mgmt-fee 1.5 --admin-fee 0`.)

**This is a floor.** Admin, loan-placement, refinance and construction-management fees were passed as 0 because they weren't disclosed. The calculator also treats every fee as a % of equity, so price-based acquisition and disposition fees would drag more. Each assumed input is a §6 gap.

---

## 5. Red Flags

**RED (fired)**
- **`EQUITY-06`: exit cap below going-in** 🟢. 5.0% exit vs 5.5% going-in bakes in 50 bps of cap compression, a ~10% price uplift the market has to hand over at sale. LP exposure: the headline IRR depends on a cap-rate move the GP doesn't control.
- **`GEN-08`: exit-dependent IRR (>60% from terminal value)** 🟡. The 16%/2.0x pair implies ~63–73% of profit at exit under any plausible distribution shape (§3). LP exposure: most of the return is a future-sale bet in whatever market exists in year 5.
- **`GEN-07`: financing story** 🟡. Cluster of `EQUITY-06` + `GEN-08`, floating bridge debt, and a ~10.7-pt gap over the unlevered NPI baseline. LP exposure: if rates stay high or credit tightens, the cap compression and the cheap refi/exit both fail together.

**Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` = financing story (`03`). The verdict names it as such.

**RED: unverified, treated as RED until answered (must-ask; a bad answer confirms the flag)**
- **`GEN-05` / `GEN-14`: track record basis** 🔴. "30% IRR across prior deals" is about double `01`'s realized 12–15% value-add range and Preqin's 12.4% median. That's consistent with project-level IRR, unrealized marks, or selective deals. None is shown to be net-to-LP or realized. If it's both project-level and unrealized, that's a RED cluster: no validated LP-outcome data at all.
- **`GEN-10`: rate-cap expiry** (probe, not fired; cap terms 🔴 unknown). Floating bridge debt with no disclosed rate cap or cap term. This is the 2022–24 pattern: the cap expires, debt service spikes, distributions stop.
- **`GEN-09`: debt maturity inside the hold** (probe, not fired). The 5-yr hold is stated and the maturity isn't. A bridge loan's *usual* term isn't this loan's maturity, so `Q-RISK-01` probes it.
- **`GEN-01`: GP co-invest** (not disclosed; absence isn't zero). Probe with `Q-GP-01`.
- **`GEN-02`: regulatory / litigation history** (not disclosed). Probe with `Q-GP-03` and the background check in §9.

**YELLOW–RED**
- **`GEN-15`: missing financials** 🟢 (absent from what was shared). No rent roll, T-12 or full debt terms. The deal can't be underwritten on NOI until they arrive.
- **`EQUITY-07`: refi dependence** (probe, not fired). Value-add on bridge debt often relies on a refi at stabilization. Whether this plan does isn't stated. Probe with `Q-EXIT-02`.

**YELLOW**
- **`GEN-11`: no distribution schedule** 🟢. An IRR with no timing hides how back-loaded the return is. §3 suggests it is back-loaded.
- **`GEN-13`: no sensitivity or downside case** 🟢. A single-point pro forma. §2 shows the return breaks at an exit cap ~50 bps above going-in.
- **`GEN-17`: essential category disclosures absent** 🟢. Per `01`, value-add multifamily normally discloses a rent roll, T-12, exit cap with sensitivity, debt structure and maturity, refi assumptions, and a track record on prior multifamily *exits*. All are missing here (§6).

**Considered, not fired**
- `EQUITY-01`: deal-by-deal waterfall. A 20% promote is inside the 15–30% norm, not "high", and with a single asset the American/European distinction matters less. What still matters is promote paid on interim capital events (e.g. a refi) → clawback question (`EQUITY-02`, `Q-FEE-03`).
- `EQUITY-02`: no clawback disclosed. Not fired because the promote isn't high; asked via `Q-FEE-03`.
- `EQUITY-03`: catch-up not disclosed. Asked via `Q-FEE-04` / `Q-FEE-03`.
- `EQUITY-04`: 8% pref is ≥6%. Not fired. `EQUITY-05` (cumulative?) is asked via `Q-FEE-04`.
- `GEN-18`: rent-growth vs supply. No submarket was named, so it can't be tested. Asked via `Q-MKT-01`.
- `GEN-06`: affiliate fees. Unknown. Asked via `Q-FEE-02`.
- `GEN-16`: headline fees and waterfall *are* disclosed. Catch-up, fee bases and financing/admin fees aren't (§6), so it's not fired, and `Q-FEE-01` covers the remainder.

---

## 6. Missing Disclosures

Measured against `01` (value-add multifamily essentials) and `02` (equity-syndication fee inventory):

1. **IRR basis**: gross or net to LP. Every benchmark read depends on it.
2. **Rent roll and T-12 actuals** (not T-3/T-6).
3. **Debt terms**: loan amount / LTV, maturity, extension options and their tests, spread and index, **rate cap strike, term and replacement cost**, interest reserve.
4. **Exit-cap sensitivity** and any downside case.
5. **Refi assumptions**, if the plan depends on one.
6. **Distribution schedule** by year.
7. **Sources and uses**: purchase price, capex budget, fees, reserves. $50M of equity on 280 units (≈$179k/unit) can't be reconciled to a capital stack without it 🟡.
8. **Track record on prior multifamily exits**: realized, net-to-LP, deal by deal.
9. **Waterfall details**: catch-up rate, clawback, pref cumulative and compounding vs simple.
10. **Fee bases** (equity vs price), plus undisclosed fee lines: loan placement, refinance, construction management, admin/IR, affiliate property management. These were passed as 0 in §4, so §4's drag is a floor.
11. **GP co-invest**: amount and whether pari-passu.
12. **Sponsor identity and submarket**: needed for the background check and supply data.
13. **Minimum investment, capital-call provisions, LP liquidity / transfer terms.**

---

## 7. GP Alignment

- **Co-invest:** not stated. Alignment can't be assessed. 🔴
- **Track record:** **unverified.** The "30% IRR" has no basis (project vs net-to-LP), no realized/unrealized split, and no deal count. Until it's restated as realized net-to-LP IRR, treat it as no track record (rule 5; `GEN-05`, `GEN-14`). 🔴
- **Waterfall:** an 8% pref / 20% promote is market (`02`) 🟢. American structure on a single asset is standard. Undisclosed catch-up and clawback leave the actual split open: 80/20 vs ~87/13 LP/GP of profit at a 16% gross, depending on catch-up (calculator) 🔴.
- **Fee income independent of outcome** 🟡: if fees are on equity, ≈$1.0M acquisition + ≈$3.75M asset management over 5 years + a disposition fee on sale. That's roughly $4.75M+ (≈9.5% of equity), earned whether or not LPs get their pref. If acquisition and disposition fees are price-based, it's more.
- **Affiliate fees:** not disclosed. Property management and construction management are the usual affiliate lines on a renovation plan (`GEN-06`).

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | `03` |
|---|---|---|---|
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap? *(Also confirm: is 16% gross or net to LP?)* | Can't or won't decompose the IRR; pivots to "real estate always appreciates"; IRR collapses below pref at a flat exit cap. | `GEN-08`, `EQUITY-06` |
| `Q-EXIT-01` | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress"; IRR breaks at a flat exit cap; no sensitivity offered. | `EQUITY-06` |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? *(Provide sources and uses.)* | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." | `GEN-07` |
| `Q-DS-03` | What is the return under a bear case: flat rents, higher exit cap, no refinance? | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` |
| `Q-RISK-01` | When does the debt mature relative to the projected hold, and what's the refinance or extension plan? | Maturity inside the 5-yr hold; "we'll refinance" with no terms; no plan if the refi market is shut. | `GEN-09` |
| `Q-RISK-02` | When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." | `GEN-10` |
| `Q-EXIT-02` | Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms? | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` |
| `Q-RISK-03` | Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms? | T-3/T-6 only; rent roll withheld; "confidential until you commit." | `GEN-12`, `GEN-15` |
| `Q-GP-02` | Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only? *(Escalated: the 30% claim is the trigger.)* | Offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. | `GEN-05`, `GEN-14` |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. | `GEN-01` |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement, or investor litigation? | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed. | `GEN-02` |
| `Q-FEE-03` | Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback? *(Here: is promote paid on a refi or other interim capital event, and is it clawed back if the sale underperforms?)* | Can't explain the catch-up; no clawback; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` |
| `Q-FEE-04` | What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding? *(Plus: the catch-up rate.)* | Non-cumulative; vague on the catch-up; pref accrues but isn't paid ahead of promote. | `EQUITY-04`, `EQUITY-05` (`EQUITY-03`) |
| `Q-FEE-01` | Can you provide the complete fee schedule and the full distribution waterfall? *(Including the basis of each fee, and any loan-placement, refinance, construction-management and admin fees.)* | "Standard market fees"; partial list; "the PPM has it" without producing it. | `GEN-16` |
| `Q-FEE-02` | Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. | `GEN-06` |
| `Q-DIST-01` | What is the projected distribution schedule, and at what milestones does LP capital start returning? | "We'll distribute when the deal supports it"; no milestones; IRR quoted with no timing. | `GEN-11` |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the rent-growth assumption? | Metro-level "Sun Belt" optimism standing in for submarket data; no supply pipeline acknowledged. | `GEN-18` |
| `Q-LIQ-01` | What are my options if I need to exit before the hold period ends? | "A secondary market may develop"; "we'll try to accommodate"; silence. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | `03` |
|---|---|---|---|
| `Q-GP-04` | How have your headcount and deal-monitoring capacity grown alongside AUM? | AUM multiplied while the team stayed flat; no named asset manager. | `GEN-04` |
| `Q-DIST-02` | When are capital calls expected, and what's the consequence of a missed or late call? | "Calls as needed"; punitive dilution buried in the docs. Matters here: a rate-cap replacement or a failed refi is a classic capital-call trigger. | — |
| `Q-LIQ-02` | When will K-1s be delivered, and have you historically delivered them before the filing deadline? | "As soon as we can"; a history of extensions. | — |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm waterfall, catch-up, clawback, pref terms, fee bases, capital-call and dilution provisions, transfer restrictions.
- [ ] **Loan documents / term sheet:** maturity, extensions and their DSCR/LTV tests, spread, rate cap strike and expiry, required cap replacement, interest and capex reserves.
- [ ] **Rent roll and T-12:** independent review against the pro forma NOI and achieved in-place rents.
- [ ] **Appraisal or broker opinion of value:** support for the 5.5% going-in cap. Independent view on a defensible exit cap.
- [ ] **Submarket data:** supply pipeline, absorption, and rent comps for the specific submarket (`Q-MKT-01`).
- [ ] **Track record verification:** deal-level realized statements for prior multifamily exits (net-to-LP), plus LP references from at least one deal that underperformed.
- [ ] **Background and regulatory check on the sponsor and principals:** SEC and state securities actions, FINRA BrokerCheck where relevant, litigation and lien searches (`Q-GP-03`).
- [ ] **Sources and uses reconciliation:** tie the $50M raise to price, loan, capex, fees and reserves.
- [ ] **Tax / legal review** of the LP agreement by the LP's own advisers.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The headline terms are market: 8% pref, 20% promote, fees in or at the top of `02` ranges, and a 5-yr hold. On either IRR reading the deal clears VNQ plus a 5-yr illiquidity hurdle (≈644–1,108 bps vs ~300–400 bps). Enough is disclosed to see the core return story, so this is a merits verdict, not "insufficient disclosure". But the story it shows is a **financing story** (`GEN-07` + `GEN-08` + `EQUITY-06`): ~63–73% of profit at exit, a 50-bp cap compression assumed, floating bridge debt with no disclosed maturity or rate cap, and a 30% track record nobody has verified. Illustratively, the deal still clears at a flat 5.5% exit cap (≈10–11% if 16% is net). It goes thin or negative once exit caps rise above going-in, and it loses capital if that coincides with a rate-cap expiry and an NOI shortfall.

**Biggest swing factor:** the exit cap, together with the debt terms that decide whether the GP can hold for a better exit or is forced to sell.

**Conditions. Each must be met to continue diligence; failing any one is a Pass:**
1. GP confirms the IRR basis and provides a model run at an exit cap **≥5.5%** in which LP net IRR still clears the pref and the ~8–9% hurdle (VNQ + 300–400 bps) (`Q-DS-01`, `Q-EXIT-01`).
2. Debt matures at or after the 5-yr hold (including extensions with achievable tests), and the rate cap runs to maturity or has a budgeted replacement (`Q-RISK-01`, `Q-RISK-02`, `Q-EXIT-02`).
3. Track record restated as **realized, net-to-LP** IRR on prior multifamily exits (`Q-GP-02`).
4. Meaningful GP cash co-invest on pari-passu terms, and a clean background check (`Q-GP-01`, `Q-GP-03`).
5. Full fee schedule with bases, catch-up and clawback terms, plus rent roll, T-12 and a distribution schedule (`Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`, `Q-RISK-03`, `Q-DIST-01`).

**Who it suits:** an LP who can lock capital up for 5+ years (longer if the debt is extended or the exit is deferred), can tolerate a capital-loss scenario, and holds this as one position among several. It doesn't suit someone who needs the income or might need early liquidity.

**What would have to be true:** the renovation premium has to show up in NOI, so the return holds without cap compression. The debt has to survive the full hold without a forced refi or sale. And the sponsor's record has to hold up as realized net-to-LP returns, not a project-level headline.
