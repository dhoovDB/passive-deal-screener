# Eval fixture 11
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal A vs Deal B: LP screen (compare mode)

**Verdict: both deals get "Pass as presented, insufficient disclosure."** Neither says who the sponsor is, whether 14% is gross or net, what the fees are, or how much debt is involved. On the one thing they do disclose, the timing of distributions, Deal A is the stronger structure for an LP. Deal B pays the same 14% but puts the whole return on one Year-5 sale, and that trips `GEN-08` (RED) on its own stated terms.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Deal A | Deal B |
|---|---|---|
| Asset class | Multifamily 🟢. Subtype not stated. 14% falls in the value-add range in `01` (target 14–18%, realized 12–15% blended) 🟡 | Multifamily 🟢. Subtype not stated. Same read 🟡 |
| Deal type | Equity syndication, inferred from the distributions and the property-level return 🟡 | Equity syndication, inferred from the property sale at exit 🟡 |
| Sponsor | Not stated | Not stated |
| Geography | Not stated | Not stated |
| Minimum | Not stated | Not stated |
| Raise | Not stated | Not stated |
| Hold | Not stated ("over the hold") | 5 years (sale in Year 5) 🟢 |
| Claimed return | 14% projected IRR 🟢. Gross or net not stated | 14% projected IRR 🟢. Gross or net not stated |
| Distribution shape | 7% cash-on-cash, paid quarterly from Year 1. Capital returned "progressively" 🟢. How much capital, when, and from what source: not stated | Nothing until the Year-5 sale. 100% of the return arrives at exit 🟢 |
| Implied equity multiple | Can't tell without a hold. About 1.81x if held 5 years with all capital back at exit 🔴 (assumed hold) | About 1.93x (1.14^5, if 14% is the LP's IRR on one terminal payment) 🟡 |
| Leverage / debt terms | Not stated | Not stated |
| Going-in / exit cap | Not stated | Not stated |
| Fees, pref, waterfall | Not stated | Not stated |
| GP co-invest, track record | Not stated | Not stated |

---

## 2. Return Stress-Test

**Benchmark (`scripts/benchmark_comparator.py`, VNQ 10yr 4.92%):**

- **If 14% is net to the LP:** 908bps over VNQ. A 5-year lock-up needs about 300–400bps of illiquidity premium, so this **clears comfortably**. It is also about 880bps over the 10yr Treasury (5.18%, which `05` says is currently the tighter floor). 🟢 for the reference figures, 🔴 for treating 14% as net.
- **If 14% is gross:** the `02` demo fee stack (`scripts/fee_drag_calculator.py`, every input marked ASSUMED) brings it down to **9.32% net**. That is 440bps over VNQ, and the script still reads it as clearing the 5-year hurdle. It is only about 414bps over the 10yr Treasury. 🔴
- **Deal A's hold is unknown.** If it runs 7–10 years, the `05` hurdle rises to 400–600bps, and a 9.32% net would sit at the low end of that band.
- **The benchmark can't tell these deals apart.** Both have the same headline, so both get the same read. What separates them is timing.

**Scenarios.** This is arithmetic on the stated 14%, run annually. Deal A is modeled in its least favorable shape: a 5-year hold, 7% a year, and all capital returned at exit 🔴. Its real "progressive" capital return would make it less sensitive to the exit than shown here, so the gap below is a floor.

| Scenario (swing assumption) | Deal A IRR | Deal B IRR |
|---|---|---|
| Bull: exit proceeds +20% (cap compression / strong rent growth) | 17.6% | 18.2% |
| Base: as projected | 14.0% | 14.0% |
| Bear: exit proceeds −20% (exit cap expands, flat rents) | 9.8% | 9.0% |
| Bear: sale slips 2 years at the same price (sale/refi window shut; A keeps paying 7%) 🔴 | 11.6% | 9.8% |
| Severe: exit proceeds −35% | 6.1% | 4.6% (below the 10yr Treasury) |
| Exit-proceeds cut at which LP capital is lost | > ~56% | > ~48% |

The swing assumptions:

- **Exit cap.** `01` calls it the single biggest swing in most multifamily pro formas. Deal B depends on it entirely.
- **Rent growth.** It sets the NOI the buyer pays for in Year 5.
- **Refi or sale-window availability.** For Deal B, this is the sale date. For Deal A, it is probably the source of the "progressive" capital return (see §3).

The upside is concentrated in the same place as the downside: Deal B gains more only when the exit beats plan.

---

## 3. Where LP Returns Come From

**Deal B: 100% from the exit 🟢, which fires `GEN-08` (RED).**

- All of the LP's return comes through one terminal event, well past the 60% threshold in skepticism rule 3.
- Operating cash flow kept inside the deal until the sale doesn't change this. The LP holds nothing until the sale closes.
- The disclosed schedule is the extreme back-load that `GEN-11` describes. The timing is stated rather than hidden, so `GEN-11` folds into `GEN-08` here.

**Leverage share (both deals), from the `05` unlevered overlay:**

- NCREIF NPI is 5.00% (trailing 4Q to Q2 2026), almost all of it income. Residential returned 5.3% in 2025.
- A 14% IRR therefore needs about 9 points from leverage and assumed appreciation rather than in-place operations 🟡.
- In Deal B, all 9 of those points arrive at the sale.
- `GEN-07` (financing story) is **not fired**, because neither leverage nor the exit cap is stated 🔴. It goes to must-asks `Q-DS-02` and `Q-DS-01`.

**Deal A: exit dependence can't be determined.**

- 7% a year over 5 years accounts for about 24% of the present value of a 14% IRR 🟡 (arithmetic; the 5-year hold is 🔴). The other ~76% has to come from capital return plus the exit.
- To get under the 60% `GEN-08` line, Deal A's pre-sale capital return has to deliver roughly 16 or more points of PV.
- In multifamily, capital returned mid-hold at that scale usually means a refinance or a partial sale 🟡. That makes the source of the "progressive" return a refi question (`EQUITY-07` is probed, not fired, because no refi plan is stated).

**Deal A's Year-1 yield needs a source.**

- `01` puts value-add cash-on-cash at 5–8% *after stabilization*.
- 7% from Year 1 means one of two things 🟡:
  - in-place income is already near stabilized, which is a core-plus profile, or
  - early distributions are being paid from reserves or raised equity, which is return of capital labeled as yield.
- A T-12 settles which one (`Q-RISK-03`, `Q-DIST-01`).

---

## 4. Fee Stack Summary

**Neither deal discloses any fee, pref, or waterfall, so the gross-to-net drag can't be computed for either. That gap is the finding (`GEN-16`).**

| Run | Inputs | Net LP IRR | Drag |
|---|---|---|---|
| Disclosed terms only (`0` passed for every undisclosed fee) | All zero | 14.00% | 0 bps/yr. Meaningless: it treats silence as "free" |
| Illustrative `02` demo stack | 2% acquisition, 1.5% asset management, 1% disposition, 0.3% admin, 20% promote over an 8% pref, 100% catch-up, 5-yr hold. **All ASSUMED** 🔴 | 9.32% | **468 bps/yr** (recurring 180, one-time 60, promote 228) |

How the distribution shape changes what the fee terms mean:

- **Deal B, pref terms.** Nothing is paid for five years, so every year's pref goes unpaid until the sale.
  - If the pref is **non-cumulative**, unpaid pref is lost (`02`). In Deal B that could mean the whole pref (`EQUITY-05`).
  - **Compounding versus simple** also matters more here than in almost any other structure.
- **Deal B, asset-management fee.** It is an annual recurring fee (`02`), so it keeps accruing for five years while the LP receives nothing.
- **Deal A, pref terms.** A 7% cash-on-cash is below an 8% pref (if that is the pref). Part of the pref would go unpaid each year, so cumulative treatment matters for Deal A too (`EQUITY-05`).

---

## 5. Red Flags

**Deal B**

| Severity | ID | Mechanism and LP exposure | Routes to |
|---|---|---|---|
| RED | `GEN-08` | 100% of the LP return depends on one Year-5 sale 🟢. Nothing is in hand to absorb a miss on the exit cap or the sale date. A 35% exit shortfall drops the IRR below the 10yr Treasury. (Subsumes `GEN-11`: the timing is disclosed, and the disclosed timing is the extreme back-load.) | `Q-DS-01`, `Q-DIST-01` |
| YELLOW–RED | `GEN-16` | No fee, pref, or waterfall disclosure, so drag can't be known. Non-cumulative pref would be especially costly in a no-distribution deal (`EQUITY-05`). | `Q-FEE-01`, `Q-FEE-04` |
| YELLOW–RED | `GEN-15` | No rent roll, T-12, or debt terms, so the 14% can't be underwritten. | `Q-RISK-03` |
| YELLOW | `GEN-13` | A single-point 14% with no downside case, on a deal whose return sits entirely on the exit. | `Q-DS-03` |
| YELLOW | `GEN-17` | Missing multifamily essentials from `01`: exit cap with sensitivity, debt structure and maturity, GP record on prior multifamily exits. | `Q-EXIT-01`, `Q-RISK-01`, `Q-GP-02` |

**Deal A**

| Severity | ID | Mechanism and LP exposure | Routes to |
|---|---|---|---|
| YELLOW–RED | `GEN-16` | No fee, pref, or waterfall disclosure. A 7% cash-on-cash against an unknown pref makes the cumulative terms matter (`EQUITY-05`). | `Q-FEE-01`, `Q-FEE-04` |
| YELLOW–RED | `GEN-15` | No rent roll, T-12, or debt terms. Without a T-12, nobody can show that operations fund the Year-1 7%. | `Q-RISK-03` |
| YELLOW | `GEN-11` (partial) | Distributions are scheduled, but "progressive" capital return gives no milestones and no source. | `Q-DIST-01` |
| YELLOW | `GEN-13` | Single-point 14%, no downside case. | `Q-DS-03` |
| YELLOW | `GEN-17` | Same missing multifamily essentials as Deal B, plus the hold period. | `Q-EXIT-01`, `Q-RISK-01`, `Q-GP-02` |

**Cluster note.** `GEN-08` is one leg of the financing-story family (`GEN-07` + `GEN-08` + `EQUITY-06`). For Deal B, the other two legs are **unknown, not cleared**. If the exit cap sits below the going-in cap, or leverage drives the 14%, Deal B is a financing story by name.

**Probed, not fired.** Each of these needs a 🔴 assumption the deals don't support:

- `GEN-07` (`Q-DS-02`)
- `EQUITY-06` (`Q-EXIT-01`)
- `EQUITY-07` (`Q-EXIT-02`; the source of Deal A's capital return)
- `GEN-09` (`Q-RISK-01`)
- `GEN-10` (`Q-RISK-02`)
- `GEN-18` (`Q-MKT-01`)
- `GEN-01` (`Q-GP-01`)
- `GEN-05` / `GEN-14` (`Q-GP-02`)
- `GEN-02` (`Q-GP-03`)
- `GEN-06` (`Q-FEE-02`)
- `EQUITY-01` / `EQUITY-02` / `EQUITY-03` (`Q-FEE-03`)
- `EQUITY-04` (`Q-FEE-04`)

---

## 6. Missing Disclosures

Missing from both, per the `01` multifamily essentials and the `02` fee baseline:

- Whether 14% is **gross or net to the LP**
- Sponsor identity
- Geography and submarket
- Minimum investment and raise size
- Rent roll and T-12 actuals
- Going-in cap, and exit cap with sensitivity
- Debt structure: amount/LTV, rate type, maturity, rate cap, extension options
- Refi assumptions
- GP track record on **prior multifamily exits** (realized, net to the LP)
- Full fee schedule
- Pref: rate, cumulative or not, compounding or simple
- Waterfall: structure, catch-up, splits, clawback
- GP co-invest
- Capital-call provisions
- LP liquidity options

Deal A only:

- **Hold period**
- Capital-return schedule and its source (operations, refi, or partial sale)
- What funds the Year-1 7%

Deal B only:

- What happens to five years of operating cash flow (retained, reinvested in capex, or absorbed by debt service)
- Sale-timing flexibility if Year 5 is a bad market

Script inputs that were ASSUMED and are therefore gaps:

- the entire fee stack in the illustrative drag run
- Deal A's 5-year hold in §§2–3

---

## 7. GP Alignment

- **Unverified across the board.** Co-invest, track record, waterfall, and affiliate fees are all undisclosed for both deals. No alignment claim exists to test.
- **Deal B, structurally:** the LP receives nothing for five years while any annual GP fees keep accruing.
  - That makes three things decisive: whether the pref is cumulative and compounding, whether the promote is paid only after LP capital *plus* accrued pref comes back at the sale, and whether the GP's own capital rides the same single exit (`Q-GP-01`, `Q-FEE-03`, `Q-FEE-04`).
- **Deal A:** if the "progressive" capital return comes from a refi, find out whether the GP takes a refinance fee or promote at that event before the LP is made whole (`Q-FEE-01`, `Q-FEE-03`).
- **Track record:** only a realized, net-to-LP record counts (`GEN-05`, `GEN-14`). Projected IRRs on current deals don't.

---

## 8. Questions for the GP

**Must-ask (both deals unless noted)**

| ID | Question | Bad-answer signal | Why here |
|---|---|---|---|
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap? | Can't or won't decompose the IRR; "real estate always appreciates"; IRR falls below the pref at a flat exit cap | `GEN-08` fired (B); undetermined (A) |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? | Levered IRR is the only figure offered; "leverage is just how the deal works" | `GEN-07` probe; 9-point gap to NCREIF |
| `Q-DS-03` | What is the return under a bear case: flat rents, higher exit cap, no refinance? | No downside case; "we underwrite conservatively" with nothing to show | `GEN-13` fired (both) |
| `Q-DIST-01` | What is the projected distribution schedule, and at what milestones does LP capital start returning? | "We'll distribute when the deal supports it"; no milestones. **A:** "progressive" with no amounts or source. **B:** no answer on where five years of cash flow goes | `GEN-11` (A partial; B subsumed in `GEN-08`) |
| `Q-EXIT-01` | Why is the exit cap below the going-in cap (if it is), and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress"; IRR breaks at a flat exit cap | `EQUITY-06` probe; B depends on it entirely |
| `Q-EXIT-02` | Does the plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms? | **A:** capital return requires a refi at lower rates, no fallback. **B:** a refi is offered as the fix for a delayed sale | `EQUITY-07` probe (A primarily) |
| `Q-RISK-01` | When does the debt mature relative to the projected hold, and what's the refinance or extension plan? | Maturity inside the hold; "we'll refinance" with no terms | `GEN-09` probe. **B:** maturity at or before Year 5 forces the sale date |
| `Q-RISK-02` | When does the rate cap expire relative to debt maturity, and what does extending it cost at current pricing? | Cap expires before maturity; extension cost not modeled | `GEN-10` probe (rate type unknown) |
| `Q-RISK-03` | Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms? | T-3/T-6 only; "confidential until you commit." **A:** T-12 NOI doesn't cover a 7% Year-1 distribution | `GEN-15` fired (both) |
| `Q-FEE-01` | Can you provide the complete fee schedule and the full distribution waterfall? | "Standard market fees"; "the PPM has it" without producing it | `GEN-16` fired (both) |
| `Q-FEE-02` | Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked? | "All arm's-length" without naming providers | `GEN-06` probe |
| `Q-FEE-03` | Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback? | Can't explain the catch-up; "you get paid when we get paid" | `EQUITY-01`/`02`/`03` probe |
| `Q-FEE-04` | What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding? | Pref below 6% or absent; **non-cumulative (critical for B)** | `EQUITY-04`/`05`; escalated by `GEN-16` |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment"; the co-invest is a fee waiver | `GEN-01` probe |
| `Q-GP-02` | Can you restate your track record as net-to-LP IRR on fully realized, exited deals only? | Project-level IRR only; "most deals are still performing" | `GEN-05`/`GEN-14`; `GEN-17` fired |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement, or investor litigation? | "Nothing material"; a search turns up something undisclosed | `GEN-02` probe |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the rent-growth assumption? | Metro-level optimism standing in for submarket data | `GEN-18` probe; sets B's exit NOI |
| `Q-LIQ-01` | What are my options if I need to exit before the hold ends? | "A secondary market may develop." **B:** five years with no cash and no exit | LP liquidity; most acute for B |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-DIST-02` | When are capital calls expected, and what's the consequence of a missed or late call? | "Calls as needed"; punitive dilution buried in the docs |
| `Q-GP-04` | How have headcount and deal-monitoring capacity grown alongside AUM? | AUM multiplied while the team stayed flat |
| `Q-LIQ-02` | When will K-1s be delivered, and have you historically met the filing deadline? | "As soon as we can"; a history of extensions |

---

## 9. Diligence Checklist

- [ ] PPM and operating agreement: fee schedule, waterfall, pref terms (cumulative/compounding), distribution policy, capital-call and dilution provisions
- [ ] Sponsor background and regulatory search: SEC, FINRA, and state actions; investor litigation
- [ ] Realized track record on prior multifamily exits, net to the LP, checked against K-1s or LP statements from prior investors
- [ ] Rent roll and T-12 reconciled. **Deal A:** confirm operating cash covers the Year-1 7%
- [ ] Sale comps and cap-rate comps for the submarket, to test the exit cap. **This is the decisive item for Deal B**
- [ ] Third-party appraisal, to set the going-in basis
- [ ] Lender term sheet or loan documents: amount, rate type, maturity, rate-cap expiry, extension options
- [ ] Submarket supply pipeline and absorption data (`Q-MKT-01`)

---

## 10. Verdict

**Deal A: Pass as presented, insufficient disclosure.**

*Screening output only, not investment advice.*

- **Why:** the multifamily essentials in `01` (financials, debt, exit cap, track record) are missing, and so are the fee stack and whether 14% is net. That is too little to underwrite the return story.
- **On the merits so far:** nothing fires RED. The distribution shape is the more LP-protective of the two.
- **Biggest swing factor:** the source of the "progressive" capital return. If operations fund it, Deal A is a cash-flow deal. If it needs a refi, Deal A carries refi risk (`EQUITY-07`) and could still land above the 60% exit-dependence line (`GEN-08`).
- **Who it suits:** an LP who wants current income and earlier return of capital.
- **What would have to be true:**
  - the 14% is net, or the net still clears the `05` hurdle for the actual hold
  - the T-12 covers the 7%
  - the capital return doesn't depend on a refi at lower rates
  - the pref is cumulative
- **Re-screen with:** sponsor, hold, net IRR, fee/waterfall schedule, T-12 and rent roll, debt terms, and the capital-return schedule and its source.

**Deal B: Pass as presented, insufficient disclosure. `GEN-08` RED stands on its stated terms.**

*Screening output only, not investment advice.*

- **Why:** the same disclosure gaps as Deal A, plus a confirmed concentration. 100% of the return depends on one Year-5 sale. `GEN-08` sits in `03`'s Financial section, not the GP-behavior or Structural sections, so a GP answer could cure it: an exit-cap sensitivity showing the deal still clears the pref at a flat or higher exit cap.
- **Biggest swing factor:** the Year-5 exit cap. A 20% shortfall in exit proceeds takes the IRR to about 9%. A 35% shortfall puts it below the 10yr Treasury.
- **Who it suits:** an LP with no income need, a firm 5-year horizon, and a high tolerance for one binary outcome.
- **What would have to be true:**
  - the 14% is net
  - the exit cap is at or above the going-in cap, and the IRR at a flat exit cap still beats the pref
  - the debt matures after Year 5, with extensions
  - the pref is cumulative, and ideally compounding
- **The pricing point:** at an identical IRR, Deal B isn't paid for the extra risk it carries. A back-loaded deal should have to show a *higher* projected IRR than a cash-flowing one to be worth the same.
- **Re-screen with:** everything listed for Deal A, plus the exit-cap sensitivity (`Q-DS-01`, `Q-EXIT-01`) and what happens to interim cash flow (`Q-DIST-01`).

**If both come back with clean, equal disclosures at 14% net, Deal A ranks ahead.**

---

## Contrast: equal IRR, unequal risk

| Dimension | Deal A | Deal B |
|---|---|---|
| Cash back by end of Year 3 | ~21% of capital from cash-on-cash alone, plus any capital returned 🟡 | 0% 🟢 |
| Share of return that depends on the sale | Below 76%, falling with each dollar of capital returned early 🟡/🔴 | 100% 🟢 (`GEN-08`) |
| IRR if the sale slips 2 years | ~11.6% (cash-on-cash keeps paying) 🔴 | ~9.8% 🟡 |
| Exit-proceeds cut that loses LP capital | > ~56%, and lower exposure if capital is returned early | > ~48% |
| Terminal wealth if both hit plan exactly | ~1.85x if distributions are reinvested at the 10yr Treasury (5.18%) 🟡 | ~1.93x 🟡 |
| Who wins | Every state where the exit misses, slips, or the window shuts | Only the state where the Year-5 sale delivers as projected |

**What the identical headline hides.** Deal B delivers about 8 more points of terminal wealth, but only if the sale happens on time and on price. Deal A trades those 8 points for cash in hand that protects the LP in every other outcome. `GEN-11` covers exactly this case: two deals with the same IRR, one of which concentrates all of its return risk at the exit. The 14% figure is the same for both deals, but Deal B carries far more risk to earn it.
