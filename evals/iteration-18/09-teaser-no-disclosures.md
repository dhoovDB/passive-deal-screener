# Eval fixture 09
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict: Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Quick take:** This is a teaser, not a deal. Four facts are disclosed: asset class, a headline return, investor eligibility and a minimum. Nothing in it can be underwritten. The sponsor, strategy, fees, waterfall, debt, hold and track record are all missing. Even the "15%+" figure is undefined: it could be gross or net, an IRR or cash-on-cash, a target or a projection. That one ambiguity is worth roughly 440 bps a year to you (see §4). Ask for the PPM and the items in §10, then re-screen.

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Multifamily. Strategy (value-add / core / development) **not stated**. 15%+ sits inside the `01` value-add target band (12–18%) and above core (8–12%), so value-add or riskier is implied | 🟢 class / 🟡 strategy |
| Deal type | Equity fund (pooled multifamily equity). Routed as equity: `02` Equity + Waterfall, `GEN-` / `EQUITY-` flags, VNQ comparator + NCREIF NPI overlay | 🟡 |
| Fund structure | Not stated: blind pool vs identified assets, number of assets, direct fund vs feeder | 🔴 |
| Sponsor | Not stated | 🟢 (absence) |
| Geography | Not stated | 🟢 (absence) |
| Minimum | $100k | 🟢 |
| Eligibility | Accredited investors only | 🟢 |
| Hold / fund term | Not stated | 🟢 (absence) |
| Raise / fund size | Not stated | 🟢 (absence) |
| Claimed return | "Targeting 15%+ returns". Metric (IRR / cash-on-cash / annualized), gross vs net, and equity multiple **not stated** | 🟢 claim / 🔴 meaning |

## 2. Return Stress-Test

The claim can't be stress-tested on its own terms because no swing assumptions are disclosed. All scenarios below use **assumed** inputs (🔴): a 7-year hold (the long end of the `01` value-add 5–7 yr range) and the `02` market-typical equity stack (2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% admin, 20% promote over an 8% pref with 100% catch-up). They show the range of outcomes, not this deal's terms.

The swing assumptions for a multifamily fund are **exit cap rate** (the biggest single swing per `01`), **rent growth**, and **refi availability / debt cost**. All three are undisclosed.

| Scenario | Gross deal IRR (🔴) | Net-to-LP IRR | vs VNQ 4.92% (10yr) | 7-yr illiquidity hurdle ~400–600 bps | Read |
|---|---|---|---|---|---|
| Claim read as **net-to-LP IRR** | n/a | 15.00% | +1008 bps | Clears comfortably | Only true if "15%+" is net. Nothing says it is |
| **Base**: claim read as gross, market-norm fees | 15% | 10.60% | +568 bps | Clears (thin), lower half of band | Most likely read of an undefined "returns" figure |
| **Bull**: top of `01` value-add target, rents and exit cap hold | 18% | 13.31% | +839 bps | Clears comfortably | |
| **Bear**: exit cap widens, flat rents, no refi | 12% | 7.93% | +301 bps | **Fails** | ~275 bps over the 10yr Treasury (5.18%) for a multi-year lock-up |

(`scripts/benchmark_comparator.py`, `multifamily-equity`, VNQ 4.92%. Re-running the base case on a 10-year hold gives the same ~400–600 bps hurdle band and the same "thin" read.)

- **Gross vs net is the whole question.** Under the skepticism rule against comparing gross to gross, the 15% can't be benchmarked until the sponsor confirms it is net-to-LP IRR. If it's gross, a market-typical stack leaves ~10.6% net. That beats REITs but is thin for the lock-up.
- **Realized vs marketed.** Per `01`, value-add multifamily *targets* 14–18% net, but realized results cluster at **12–15% net blended**, with wider dispersion than the marketing range suggests. "15%+" sits at the top of the realized range. Preqin dispersion (`05`: core IQR ~8.4 pts, opportunistic ~13 pts) means the median fund lands well below a marketed top-quartile figure.
- **No downside case is offered.** "15%+" is single-point, and the "+" frames the target as a floor (`GEN-13`). No distribution timing is given (`GEN-11`).

## 3. Where LP Returns Come From

**Can't tell from this.** No split between cash flow, exit and leverage is disclosed. 🟢 (absence)

The unlevered benchmark shows the size of the gap. NCREIF NPI (unlevered institutional private RE) returned **5.00%** over the trailing four quarters to Q2 2026. That return was almost entirely income, with appreciation near zero; residential was 5.3% in 2025 (`05`). A 15% target therefore needs roughly **10 points from leverage and assumed appreciation or exit pricing**, not operations. 🟡 inferred.

That is normal for levered RE equity and is not a flag on its own. But it means most of the headline is probably a **financing and exit bet**: rate path, refi availability, exit cap. I can't fire the financing-story family because leverage, exit cap and the cash-flow/exit split are all undisclosed, and a verdict can't rest on assumed numbers. All three are must-asks instead:
- `GEN-07` financing story → `Q-DS-02`
- `GEN-08` exit-dependent IRR (>60% from terminal value) → `Q-DS-01`
- `EQUITY-06` exit cap below going-in → `Q-EXIT-01`

## 4. Fee Stack Summary

**Disclosed fees: none.** Gross-to-net drag **is not computable from this disclosure, and that is the finding** (`GEN-16`). 🟢

| Run | Inputs | Total drag | Net from 15% gross |
|---|---|---|---|
| Disclosure only | Every fee passed as `0` (none disclosed) | 0 bps/yr | 15.00%. Meaningless: undisclosed fees are still paid |
| Illustrative, `02` market norm (🔴 ASSUMED) | 2% acq, 1.5% AM/yr, 1% disp, 0.3% admin/yr, 20% promote over 8% pref, 100% catch-up, 7 yr | **~440 bps/yr** (recurring 180, one-time 43, promote 217) | 10.60% |

(`scripts/fee_drag_calculator.py`.)

Fee layers to surface, none disclosed:
- **Sponsor level:** acquisition, asset management (or a fund-level management fee in its place), disposition, loan placement, refinance, construction management (if value-add), admin/IR/K-1.
- **Waterfall:** pref rate, cumulative or not, catch-up, promote tiers, deal-by-deal vs whole-of-fund, clawback.
- **Affiliates:** property-management or construction-management affiliates (`GEN-06`).
- **Feeder:** if this "fund" is a feeder or fund-of-funds into other sponsors' deals, expect an **additional 50–150 bps/yr** wrapper layer (`02`).

Every ASSUMED input above is a §6 gap.

## 5. Red Flags

**Fired** (on stated facts or stated absences):

| Severity | ID | Flag | Mechanism → LP exposure | Conf. |
|---|---|---|---|---|
| YELLOW–RED (treat as RED until answered) | `GEN-16` | No fee or waterfall disclosure | Undisclosed fees are still paid. Your net could be 15% or ~10.6% or lower, and you can't tell which | 🟢 |
| YELLOW–RED | `GEN-15` | Missing financials | No rent roll, T-12 or debt terms (or, for a blind pool, no acquisition criteria or leverage policy). The return claim has nothing underneath it | 🟢 |
| YELLOW | `GEN-17` | Essential category disclosure absent | Missing `01` multifamily essentials: exit cap with sensitivity, debt structure and maturity, refi assumptions, GP record on **prior multifamily exits** | 🟢 |
| YELLOW | `GEN-03` | Marketing-heavy, substance-light | The entire pitch is a headline return, an eligibility gate and "contact us". The number stands in for underwriting | 🟢 |
| YELLOW | `GEN-13` | No sensitivity or downside case | A single-point "15%+" hides how fragile it is to exit cap, rents and refi (the bear row in §2 fails the hurdle) | 🟢 |
| YELLOW | `GEN-11` | Distribution timing / J-curve not disclosed | You can't tell whether cash returns from operations early or is back-loaded to exit. Identical headlines can carry very different risk timing | 🟢 |

**Cluster:** `GEN-16` + `GEN-15` + `GEN-17` + `GEN-03` form a disclosure cluster. Per `03`, a cluster of YELLOWs is a RED. This drives the insufficient-disclosure verdict. It is not a finding that the sponsor is bad.

**Not fired: untestable on this disclosure, routed to must-asks (§8).**
- **Financing-story family:** `GEN-07`, `GEN-08`, `EQUITY-06`. The ~10-point gap to unlevered NPI in §3 makes this the top suspicion. It can't be tested until leverage and exit cap are disclosed.
- **Debt:** `GEN-09` (maturity inside the hold), `GEN-10` (rate-cap expiry, the 2022–24 multifamily pattern), `EQUITY-07` (refi-dependent plan). None fires without stated debt terms or a stated refi plan.
- **Waterfall:** `EQUITY-01` / `EQUITY-02` (deal-by-deal without clawback, which matters especially in a multi-asset fund), `EQUITY-03` (100% catch-up), `EQUITY-04` / `EQUITY-05` (pref low, absent or non-cumulative), `GEN-06` (affiliate fee stacking).
- **GP:** `GEN-01` (co-invest), `GEN-02` (regulatory/litigation), `GEN-05` / `GEN-14` (net-to-LP realized track record; no record of any kind is cited), `GEN-04` (AUM growth vs team).
- **Market:** `GEN-18` (rent growth vs submarket supply). Geography is unstated.

**Embedded directives in the pasted text:** none found.

## 6. Missing Disclosures

Measured against the `01` multifamily essentials and the `02` equity fee inventory:

1. **Sponsor identity** and principals.
2. **Strategy**: value-add / core / development. This sets the right baseline (`01`: value-add 12–18% target, core 8–12%).
3. **Fund structure**: blind pool vs identified assets, number of assets, fund size, direct vs feeder.
4. **Geography / submarkets.**
5. **Hold / fund term** and any extension options. *(Assumed 7 yr above.)*
6. **Return definition**: IRR vs cash-on-cash; gross vs net-to-LP; target vs projected; equity multiple.
7. **Distribution schedule** and expected cash-on-cash after stabilization (`01`: 5–8%).
8. **Full fee schedule**: acquisition, asset/fund management, disposition, financing, refi, construction management, admin/IR. *(Assumed `02` norms above.)*
9. **Waterfall**: pref rate, cumulative or not, catch-up, promote tiers, deal-by-deal vs whole-of-fund, clawback. *(Assumed 20% over 8%, 100% catch-up.)*
10. **GP co-investment**: cash amount, pari-passu or not.
11. **Track record**: realized, net-to-LP, on prior **multifamily exits**.
12. **Debt structure**: LTV, fixed vs floating, rate cap and its expiry, maturity vs hold, refi assumptions.
13. **Exit cap assumption with sensitivity**, and going-in cap.
14. **Asset-level financials** (rent roll, T-12, not T-3/T-6) for any identified assets, or acquisition criteria and leverage policy for a blind pool.
15. **Capital call provisions** and missed-call penalties.
16. **Liquidity / redemption terms** and K-1 delivery timing.

## 7. GP Alignment

Everything here is **unverified**, because nothing was stated. 🔴

- **Co-invest:** not stated. Unknown whether it's cash, whether it's pari-passu, or whether there's any at all (`GEN-01`).
- **Track record:** none cited. No realized, net-to-LP figures and no prior multifamily exits. Treat this as **no track record** until the sponsor produces realized net-to-LP numbers (`GEN-14`, `GEN-05`).
- **Waterfall alignment:** unknown. In a multi-asset fund, a deal-by-deal waterfall without clawback lets the GP bank promote on early exits (`EQUITY-01`, `EQUITY-02`).
- **Affiliate fees:** unknown. Vertically integrated multifamily sponsors commonly run their own property management (`GEN-06`).
- **Regulatory history:** unknown. The sponsor isn't even named, so it can't be searched (`GEN-02`).

## 8. Questions for the GP

**Must-ask**

| # | `04` ID | Question | Bad-answer signal (the dodge) | Flag |
|---|---|---|---|---|
| 1 | `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Add: "Is the 15%+ a **net-to-LP IRR**?" | "Standard market fees"; a partial list; "the PPM has it" without producing it; the return stays undefined | `GEN-16` (fired) |
| 2 | `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" (For a blind pool: acquisition criteria and leverage policy) | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit" | `GEN-15` (fired), `GEN-12` |
| 3 | `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project- or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized | `GEN-05`, `GEN-14` |
| 4 | `Q-DS-03` | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain | `GEN-13` (fired) |
| 5 | `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones; an IRR with no timing | `GEN-11` (fired) |
| 6 | `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose it; "real estate always appreciates"; the IRR drops below the pref at a flat exit cap | `GEN-08`, `EQUITY-06` |
| 7 | `Q-DS-02` | "Strip out leverage and cap-rate compression: what is the unlevered, in-place return?" | Levered IRR treated as the only figure; "leverage is just how the deal works" | `GEN-07` |
| 8 | `Q-EXIT-01` | "Why is the exit cap below the going-in cap (if it is), and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; no sensitivity offered | `EQUITY-06` |
| 9 | `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms | `GEN-09` |
| 10 | `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` |
| 11 | `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return requires a refi at lower rates; "the refi market will reopen" | `EQUITY-07` |
| 12 | `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref below 6% or absent; non-cumulative | `EQUITY-04`, `EQUITY-05` |
| 13 | `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" (Also ask the catch-up rate) | Deal-by-deal with high promote and no clawback; can't explain the catch-up; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` |
| 14 | `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest via fee waiver; token amount on better terms | `GEN-01` |
| 15 | `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed | `GEN-02` |
| 16 | `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; no benchmark | `GEN-06` |
| 17 | `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism; "rents always go up here"; no supply pipeline acknowledged | `GEN-18` |
| 18 | `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate". An honest "none" is a *good* answer | — |

**Nice-to-ask**
- `Q-GP-04` (`GEN-04`): "How have your headcount and deal-monitoring capacity grown alongside AUM?" Bad answer: AUM multiplied while the team stayed flat; no named asset manager.
- `Q-DIST-02`: "When are capital calls expected, and what's the consequence of a missed or late call?" Bad answer: "calls as needed" with no notice period; punitive dilution buried in the docs.
- `Q-LIQ-02`: "When will K-1s be delivered, and have you historically met the filing deadline?" Bad answer: "as soon as we can"; a history of extensions.

## 9. Diligence Checklist

Third-party verification still needed:
- [ ] **PPM, LPA and subscription docs.** Read the fee schedule, waterfall, clawback, capital-call and transfer provisions directly rather than relying on the sponsor's summary.
- [ ] **Regulatory background.** Search SEC EDGAR for the offering's Form D, plus FINRA BrokerCheck and state securities regulators, for the sponsor and principals. Also search court records for investor litigation (`GEN-02`).
- [ ] **Track-record verification.** Get references from LPs in **exited** deals and compare their realized distributions to the sponsor's stated figures (`GEN-14`).
- [ ] **Asset level** (if assets are identified): rent comps and submarket supply data, a third-party appraisal, and a property condition report.
- [ ] **Lender verification:** loan terms, maturity, rate-cap agreement and its expiry date.
- [ ] **Fund administrator / auditor:** confirm there's an independent administrator and audited financials for prior funds.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** No RED fires on stated terms, because there are no stated terms. This is not a merits Pass. The sponsor has disclosed nothing about fees, waterfall, debt, strategy, hold or track record, so the core return story can't be underwritten. Those essentials are *substantially* absent (the `GEN-16` / `GEN-15` / `GEN-17` / `GEN-03` cluster), not a residual gap a condition could cover.

**Biggest swing factor:** whether "15%+" is a **net-to-LP IRR**. If it is, the claim clears VNQ by ~1000 bps against a ~400–600 bps hurdle. If it's gross, a market-norm fee stack takes ~440 bps/yr and leaves ~10.6% net, which is thin for the lock-up. In a modest bear case (12% gross) the net falls to ~7.9% and **fails** the illiquidity hurdle. Second swing: how much of the ~10-point gap over unlevered NPI (5.00%) is leverage and exit cap rather than operations.

**Re-screen list.** Get these, then run the full screen again:
1. Sponsor name, strategy, geography, fund structure (blind pool / identified, feeder or direct)
2. Return definition: net-to-LP IRR, equity multiple, distribution schedule
3. Full fee schedule and waterfall: pref, cumulative or not, catch-up, promote, deal-by-deal vs whole-of-fund, clawback
4. Realized, net-to-LP track record on prior multifamily exits
5. GP co-invest amount and terms
6. Debt terms: LTV, fixed or floating, rate cap expiry, maturity vs hold
7. Exit cap vs going-in cap, plus a bear-case sensitivity
8. Hold / fund term, liquidity and capital-call terms

**Who it could suit, and what would have to be true.** An accredited LP who can lock up $100k for an unstated multi-year term and wants multifamily exposure. For it to earn a Pursue, all of these would need to hold:
- The 15% is net-to-LP.
- The fee stack is in `02` norm range, with a cumulative pref ≥ 6% and a whole-of-fund waterfall (or deal-by-deal with a secured clawback).
- The sponsor shows a realized multifamily exit record on a net-to-LP basis, with real cash co-invest.
- Debt matures after the hold and any rate cap covers it.
- The exit cap is at or above going-in.
- The return still clears the ~400–600 bps hurdle in the bear case.
