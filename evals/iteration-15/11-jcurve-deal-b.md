# Eval fixture 11
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pass as presented, insufficient disclosure, on both deals.** On what is disclosed, Deal A screens ahead of Deal B. The headline IRR is the same 14%, but A pays cash from Year 1 and B pays nothing until a Year-5 sale. That makes B 100% exit-dependent (`GEN-08`, RED), and B offers no extra return for carrying that risk.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Deal A | Deal B |
|---|---|---|
| Asset class | Multifamily 🟢; sub-type not stated. 14% sits in the value-add band (`01`: 12–18% target), above core/core-plus (8–12%) 🟡 | Multifamily 🟢; sub-type not stated; same 🟡 read |
| Deal type | Equity syndication 🟡 (an equity IRR, cash-on-cash distributions, a property sale) | Equity syndication 🟡 |
| Sponsor | Not stated | Not stated |
| Geography | Not stated | Not stated |
| Minimum | Not stated | Not stated |
| Hold | Not stated ("over the hold") | 5 years, implied by the Year-5 sale 🟢 |
| Raise | Not stated | Not stated |
| Claimed return | 14% projected IRR 🟢; **gross or net-to-LP not stated** | 14% projected IRR 🟢; gross or net not stated |
| Distribution shape | 7% cash-on-cash, paid quarterly from Year 1; capital returned "progressively" over the hold, with no mechanism or milestones given 🟢 | No distributions until the Year-5 sale; the whole return arrives at exit 🟢 |
| Leverage / debt | Not stated | Not stated |
| Exit cap / going-in cap | Not stated | Not stated |
| Fees / waterfall / pref | Not stated | Not stated |

## 2. Return Stress-Test

**Swing assumptions**, the same for both: (1) exit cap rate and sale price, (2) sale timing, (3) rent / NOI growth. A fourth applies to A only: whether the 7% comes from operations or is partly returned capital.

**Implied cash-flow shape.** These figures are pure math on the stated IRR.
- **B:** 14% over 5 years as one exit payment = **1.93x** at Year 5, with 0 cash before then 🟡.
- **A:** this assumes a 5-year hold and treats the 7% as income only 🔴, with capital back at exit. Under that model A pays 0.35x by Year 5 and needs ≈1.46x at exit, for a total of **≈1.81x**. At an assumed 7-year hold the total is ≈2.24x 🔴.
- **Same IRR, different dollars.** B returns more total money if everything works. A returns money sooner. A's 14% also assumes each 7% distribution is reinvested at 14%. An LP who parks that cash in Treasuries realizes less than 14% on the whole commitment.

| Scenario | Deal A (5-yr hold assumed 🔴) | Deal B (5-yr hold 🟢) |
|---|---|---|
| Base: as projected | 14.0% | 14.0% |
| Bull: sale price +10% | ≈15.9% 🟡 | ≈16.2% 🟡 |
| Bear 1: sale proceeds −10% | ≈12.0% | ≈11.6% |
| Bear 2: sale proceeds −20% | ≈9.8% | ≈9.0% |
| Bear 3: sale slips 2 years, same proceeds | ≈11.6% (the 7% keeps paying) | ≈9.8% |
| Tail: exit returns only original capital | ≈7.0% (the coupon was banked) | **0.0%** |

*(The bull-row figures are directional: B's upside convexity is higher because all of its value sits in the exit.)*

**How to read this.** Price sensitivity at exit is similar for the two deals over a 5-year hold. The real gap is in the **tail and in timing**:
- A delay costs B about 2 points more than A.
- If the sale only returns capital, A keeps a 7% IRR and B earns nothing.
- If the sale falls short of capital, A has already recovered 35% of its capital and B has recovered none.

**Benchmark** (`scripts/benchmark_comparator.py`, `05`). Multifamily equity is compared with VNQ at 4.92% (10yr).
- **If 14% is net to LP:** about 908 bps over VNQ, against a 5-year hold whose illiquidity hurdle is ~300–400 bps, so it **clears comfortably**. It is also ≈880 bps over the 10yr Treasury (5.18%). The Treasury is currently the tighter floor because it out-yields VNQ's trailing 10yr.
- **If 14% is gross:** applying the `02` typical stack (illustrative, 🔴; see §4) gives ≈9.3% net. That is about 440 bps over VNQ, which still clears the 300–400 bps band but much more thinly, and ≈414 bps over the 10yr Treasury.
- **Lock-up is not the same for both** 🟡. B ties up 100% of capital for the full 5 years. A's effective lock-up is shorter because cash returns from Year 1. Because the `05` hurdle scales with lock-up, B should be priced against the upper end of the band, but its headline is identical to A's.
- **Unlevered overlay (`05`).** NCREIF NPI returned 5.00% over the trailing four quarters, almost all of it income (latest quarter: 1.17% income, 0.12% appreciation). Residential returned 5.3% in 2025. Roughly 9 of the 14 points therefore have to come from leverage and assumed appreciation, not unlevered operations. B is the sharper case: its whole return is realized at a sale, at a time when institutional appreciation is running near zero. Leverage is not disclosed for either deal, so `GEN-07` is probed, not fired.
- Clearing the spread is necessary, not sufficient. Dispersion means the median deal underperforms the marketed figure.

## 3. Where LP Returns Come From

| | Deal A | Deal B |
|---|---|---|
| In-place cash flow to the LP | 7% a year from Year 1 🟢. If the hold is 5 years and the 7% is income, that is ≈43% of profit 🔴 | **0%** 🟢 |
| Exit / terminal value | ≈57% of profit at an assumed 5-yr hold; ≈60% at 7 yrs 🔴. This sits on the `GEN-08` threshold, and the share falls if capital really does return during the hold | **100%** 🟢 |
| Leverage | Not stated | Not stated |
| Flag | `GEN-08` **not fired** 🟡. A is near the threshold on assumed numbers, so this is a must-ask (`Q-DS-01`), not a finding | **`GEN-08` fired, RED** 🟢. The entire return depends on a sale in one year into whatever market exists then |

**Deal A's open question.** A multifamily deal paying 7% from Year 1 while also returning capital "progressively" needs explaining. `01` puts value-add cash-on-cash at 5–8% *after stabilization*, so 7% from day one is either a stabilized asset or partly a return of LP capital labeled as yield 🟡. It is also unclear what returns the capital: sale proceeds, refinance proceeds, or excess cash flow. A refinance would bring in `EQUITY-07`, which is not fired because no refi plan is stated. Both points go to `Q-DIST-01` and `Q-EXIT-02`.

**Deal B's open question.** A multifamily asset that distributes nothing for five years is either reinvesting its operating cash (heavy reposition or lease-up), sweeping it to debt, or holding it to pay at exit 🟡. Whichever it is, the LP's return is one event. This is the mechanism `GEN-11` describes: identical IRRs can carry very different timing risk. B discloses its back-loading, so `GEN-11` does not fire as a non-disclosure. The back-loading is the substance of this comparison.

## 4. Fee Stack Summary

**No fee, pref, promote or waterfall term is disclosed for either deal 🟢. Gross-to-net drag cannot be computed from the disclosure, and that is the finding** (`GEN-16`).

- **Calculator on disclosed terms** (`scripts/fee_drag_calculator.py`, 14% gross, 5-yr hold, `0` passed for every undisclosed fee): **0 bps.** This is an artifact of disclosing nothing. It does not mean the deals carry no fees.
- **Illustration only, 🔴 every input ASSUMED.** This applies the `02` typical equity stack: 2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% admin, 20% promote over an 8% pref with 100% catch-up, at 14% gross and a 5-yr hold.
  - Result: **≈468 bps/yr total drag** (180 recurring, 60 one-time, 228 promote), which puts net at **≈9.3%**.
  - If the 14% is gross, the LP's real number could sit 4–5 points lower. Every one of these inputs is a §6 gap.
- **Timing interacts with fees differently in each deal** 🟡. The calculator does not model this.
  - **B:** annual asset-management and admin fees are paid every year while the LP receives nothing, so the GP is paid in cash for five years before the LP is.
  - **B:** if the pref is non-cumulative, a no-distribution deal effectively has **no pref**, because every year's pref goes unpaid and is lost (`EQUITY-05`). Whether the pref is cumulative and compounding matters more for B than for almost any other structure.
  - **A:** if asset management is charged on *invested* capital (`02` notes some GPs do), returning capital progressively shrinks the fee base. If it is charged on equity raised, it does not.

## 5. Red Flags

**RED**
- **`GEN-08` Exit-dependent IRR, Deal B** 🟢. 100% of the projected return comes from the Year-5 sale, well above the >60% threshold. A soft market, a wider exit cap or a delayed sale in that year reprices the whole return. LP exposure: a flat-to-capital exit returns 0% after 5 years of lock-up. Routes to `Q-DS-01`. It travels with `EQUITY-06` and `GEN-07` as the financing-story family; both are probed below and neither is fired on the disclosure.

**YELLOW–RED**
- **`GEN-16` No fee or waterfall disclosure, both deals** 🟢. The fees still get paid, but the 14% cannot be translated into an LP number (§4). Routes to `Q-FEE-01`.
- **`GEN-15` Missing financials, both deals** 🟢. There is no rent roll, no T-12 and no debt terms, so neither return can be underwritten. Routes to `Q-RISK-03`.

**YELLOW**
- **`GEN-13` No sensitivity or downside case, both deals** 🟢. Each is a single-point 14%. For B that hides how fragile a one-event return is (§2: 0% at a capital-only exit). Routes to `Q-DS-03`.
- **`GEN-17` Essential multifamily disclosures absent, both deals** 🟢. `01` lists rent roll, T-12, exit cap with sensitivity, debt structure and maturity, refi assumptions, and prior multifamily *exits*. None of these is given. Routes to the `01` baseline questions in §8.

Three YELLOW-tier flags (plus `GEN-16`) on each deal form a cluster, and per `03` a cluster of YELLOWs reads as RED until it is answered.

**Probed, not fired** (touched in §§2–3; there is no stated fact to fire on, so each is a must-ask):
- `GEN-07` Financing story, both. Leverage is undisclosed, and roughly 9 points sit above the unlevered NPI. Routes to `Q-DS-02`.
- `EQUITY-06` Exit cap below going-in, both. Neither cap is disclosed, and this is critical for B. Routes to `Q-EXIT-01`.
- `GEN-08`, Deal A. Near the threshold on an assumed hold. Routes to `Q-DS-01`.
- `GEN-11` J-curve not disclosed. A's capital-return milestones are unspecified; B's back-loading is disclosed. Routes to `Q-DIST-01`.
- `EQUITY-07` Refi-dependent plan, Deal A. "Capital returns progressively" may mean a refinance, but none is stated. Routes to `Q-EXIT-02`.
- `GEN-09` Debt maturity inside the hold, both. Neither maturity is stated, and B's single sale date makes a maturity before Year 5 a forced-sale risk. Routes to `Q-RISK-01`.
- `GEN-10` Rate cap expiry, both, if the debt is floating. Routes to `Q-RISK-02`.
- `GEN-18` Rent growth in a slowing submarket, both. Routes to `Q-MKT-01`.
- `EQUITY-04` / `EQUITY-05` Pref low, absent or non-cumulative, both, with outsized weight for B. Routes to `Q-FEE-04`.
- `EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall with no clawback, both. Routes to `Q-FEE-03`.
- `GEN-06` Affiliate fees, both. Routes to `Q-FEE-02`.
- `GEN-01`, `GEN-02`, `GEN-05`, `GEN-14` Sponsor alignment and track record, both. The sponsor is unnamed. Routes to `Q-GP-01`, `Q-GP-03` and `Q-GP-02`.

## 6. Missing Disclosures

**Both deals** (against the `01` multifamily baseline and the `02` equity fee inventory):
- Sponsor identity, geography, minimum and raise size
- Whether 14% is gross or **net to LP**
- Multifamily sub-type (value-add vs core/core-plus) and the business plan
- Rent roll and T-12 actuals
- Going-in cap, pro forma exit cap, and exit-cap sensitivity
- Debt: amount / LTV, fixed or floating, maturity, rate cap and expiry, refi assumptions
- Full fee schedule: acquisition, asset management (and its base), disposition, loan placement / refinance, admin
- Waterfall: pref rate, cumulative or not, compounding or not, catch-up, promote tiers, deal-by-deal vs whole-of-fund, clawback
- GP co-invest
- Realized net-to-LP track record on prior multifamily exits
- Downside case
- LP liquidity / transfer terms

**Deal A only:**
- Hold period
- The source of the 7% (operations or returned capital)
- The mechanism and milestones for returning capital (sale, refinance or cash flow)
- The equity multiple

**Deal B only:**
- Why the asset distributes nothing for 5 years, and what happens to operating cash flow
- Whether the pref accrues and compounds through Year 5
- A sale-timing contingency if Year 5 is a bad market
- The equity multiple (1.93x is implied, not stated)

## 7. GP Alignment

- **Co-invest:** not stated for either deal. Unknown, which is not the same as zero; ask `Q-GP-01`.
- **Track record:** none cited. Treat it as **unverified**, and accept only realized, net-to-LP figures on prior multifamily exits (`GEN-14`, `GEN-05`, via `Q-GP-02`).
- **Waterfall alignment:** not disclosed. For B, the pref terms *are* the alignment. A cumulative, compounding pref paid before any promote means the GP waits for the LP. A non-cumulative pref with a catch-up means the GP is paid ahead of the LP on a deal that has paid the LP nothing.
- **Affiliate fees:** not disclosed (`GEN-06`, via `Q-FEE-02`).
- **Structural asymmetry in B** 🟡. Any annual fee pays the GP in cash every year while the LP's cash is entirely deferred to one event. In A, the LP receives cash on the same quarterly cadence the fees run.

## 8. Questions for the GP

**Must-ask: both deals**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-FEE-01` (`GEN-16`, fired) | Complete fee schedule and full distribution waterfall? | "Standard market fees"; a partial list; "the PPM has it" without producing it |
| `Q-RISK-03` (`GEN-15`, `GEN-12`) | T-12, current rent roll, complete debt terms? | T-3/T-6 only; rent roll withheld; "confidential until you commit" |
| `Q-DS-03` (`GEN-13`, fired) | Return under a bear case: flat rents, higher exit cap, no refinance? | Single-point pro forma; "we underwrite conservatively" with nothing to show |
| `Q-DS-01` (`GEN-08` fired on B; `EQUITY-06`) | What share of LP IRR comes from cash flow vs exit, and what is the IRR at a flat exit cap? | Can't or won't decompose; "real estate always appreciates"; IRR falls below the pref at a flat cap |
| `Q-DS-02` (`GEN-07`) | Unlevered, in-place return with leverage and cap compression stripped out? | Only the levered IRR exists; "leverage is just how the deal works" |
| `Q-EXIT-01` (`EQUITY-06`) | Going-in vs exit cap; IRR at an exit cap at or above going-in? | Exit cap below going-in on "cap rates will compress"; IRR breaks at a flat cap |
| `Q-FEE-04` (`EQUITY-04`, `EQUITY-05`) | Pref rate before promote; cumulative and compounding? **Decisive for B** | Pref under 6% or absent; non-cumulative (for B, that means a zero pref in practice) |
| `Q-FEE-03` (`EQUITY-01`, `EQUITY-02`) | Deal-by-deal or whole-of-fund; is there a clawback? | Deal-by-deal with a high promote and no clawback; can't explain the catch-up |
| `Q-FEE-02` (`GEN-06`) | Which providers are GP-affiliated, at what rates, and benchmarked against what? | "All arm's-length" without naming providers; no benchmark |
| `Q-RISK-01` (`GEN-09`) | When does the debt mature relative to the hold; what is the refinance or extension plan? | Maturity inside the hold; "we'll refinance" with no terms. **For B, a maturity before Year 5 forces the single exit** |
| `Q-RISK-02` (`GEN-10`) | If floating: when does the rate cap expire, and what does extending it cost? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" |
| `Q-MKT-01` (`GEN-18`) | Submarket supply and absorption behind the rent-growth assumption? | Metro optimism used in place of submarket data; no supply pipeline acknowledged |
| `Q-GP-01` (`GEN-01`) | Own capital in the deal, on LP terms? | "Sweat equity is our investment"; co-invest is a fee waiver, not cash |
| `Q-GP-02` (`GEN-05`, `GEN-14`) | Track record as net-to-LP IRR on realized exits only? | Project-level or GP-level IRR only; "most deals are still performing" |
| `Q-GP-03` (`GEN-02`) | Any regulatory action, enforcement or investor litigation? | "Nothing material"; a search turns up something undisclosed |
| `Q-LIQ-01` | What are my options if I need to exit before the hold ends? **Higher stakes for B, where no cash comes back before the sale** | "A secondary market may develop"; "we'll try to accommodate" |

**Must-ask: deal-specific**

| ID | Deal | Question | Bad-answer signal |
|---|---|---|---|
| `Q-DIST-01` (`GEN-11`) | A | What is the distribution schedule, is the 7% paid from operating cash flow, and at what milestones, by what mechanism, does capital return? | "We'll distribute when the deal supports it"; the 7% is funded from reserves or raised capital; no milestones for the capital return |
| `Q-EXIT-02` (`EQUITY-07`) | A | Does returning capital depend on a refinance, and what happens to distributions if the refi isn't available? | Capital return needs a refi at lower rates; no fallback; "the refi market will reopen" |
| `Q-DIST-01` (`GEN-11`) | B | Confirm zero interim distributions. Where does operating cash flow go, and does the pref accrue through Year 5? | Can't say where the cash goes; pref is not accrued; "you'll be made whole at sale" with no mechanics |
| `Q-DS-01` (`GEN-08`, fired) | B | If Year 5 is a bad sale market, what is the hold-extension plan and the IRR at a 2-year slip? | "We'll sell on schedule"; no extension plan; the debt forces a sale |

**Nice-to-ask:**
- `Q-GP-04` (`GEN-04`): team scale vs AUM.
- `Q-DIST-02`: capital-call schedule and penalties.
- `Q-LIQ-02`: K-1 delivery record.

## 9. Diligence Checklist

- [ ] PPM and operating agreement for each deal. Confirm the pref terms (cumulative and compounding, especially for B), the waterfall, the clawback and every fee line.
- [ ] Sponsor background: SEC / FINRA BrokerCheck, state securities regulators, and a litigation search on the principals.
- [ ] T-12 and rent roll, checked against the pro forma. For A, confirm the 7% is covered by operating cash flow.
- [ ] Loan documents or a term sheet: amount, fixed or floating, maturity, rate cap and expiry, extension options.
- [ ] Third-party appraisal and sales / cap-rate comps for the submarket, to test each exit cap. This is critical for B.
- [ ] Submarket supply pipeline and absorption data from a third-party source.
- [ ] Realized track record: K-1s or distribution statements from prior LPs on exited multifamily deals, plus LP references.
- [ ] If the deals come through a feeder or platform, the wrapper's own fee layer, verified separately (`02`).

## 10. Verdict

**Deal A: Pass as presented, insufficient disclosure.**

*Screening output only, not investment advice.*

- **Why.** Only three facts are disclosed: the asset class, the IRR and the distribution shape. Gross vs net, fees, leverage, debt, exit cap, hold and sponsor are all absent, so the core return story cannot be underwritten.
- **Biggest swing factor.** Whether the 7% is real operating yield or returned capital, and whether the 14% is net.
- **Who it suits, if it re-screens well.** An LP who wants current cash and a shorter effective lock-up.
- **What would have to be true:**
  - The 7% is covered by T-12 operating cash flow.
  - Capital returns through sale or cash flow, not a refi the plan depends on.
  - 14% is net to LP, or the net still clears VNQ + ~300–400 bps.
  - The pref is ≥6% and cumulative, and leverage and maturity fit the hold.
- **Re-screen list:** sponsor and realized track record, net IRR, hold, fee schedule and waterfall, debt terms, going-in and exit cap with sensitivity, T-12 and rent roll, the source of the distributions and the capital-return mechanism.

**Deal B: Pass as presented, insufficient disclosure.**

*Screening output only, not investment advice.*

- **Why.** The disclosure gap is the same as A's. On top of it sits a **stated RED (`GEN-08`)** that full disclosure cannot remove: 100% of the return depends on one sale in one year.
- **Biggest swing factor.** The Year-5 exit cap and sale timing. A 2-year slip takes the IRR to ≈9.8%, and a capital-only exit takes it to 0%.
- **Who it suits.** Only an LP with no income need who can lock up the full commitment for 5+ years and absorb a slip in sale timing.
- **What would have to be true:**
  - A pref that is cumulative and compounding, paid before any promote.
  - A disclosed exit cap at or above going-in.
  - Debt maturing after Year 5, with extension options.
  - A credible unlevered return.
  - A headline premium over A that pays for the back-loading. At an identical 14%, B does not provide one.
- **Re-screen list:** everything on A's list, plus the reason for zero interim distributions, where operating cash goes, pref accrual mechanics, and the sale-delay plan.

---

## Contrast: same 14%, not the same deal

- **Timing of risk.** A puts cash in the LP's hands from Year 1. B puts the LP's whole outcome on one event. Equal IRRs hide that difference, which is exactly the J-curve problem `GEN-11` describes.
- **Tail.** At a sale that only returns capital, A still yields ≈7% and B yields 0%. At a 2-year delay, A yields ≈11.6% and B ≈9.8%. Sensitivity to a moderate drop in sale price is similar; the gap is in the tail.
- **Dollars vs time.** B's implied 1.93x beats A's ≈1.81x (on an assumed 5-year hold) only if B's single exit happens on time and at price. A's 14% assumes its distributions are reinvested at 14%.
- **Price of illiquidity.** B locks up all capital for the full hold. Under `05`'s lock-up scaling, B should be priced for the larger premium, and it isn't.
- **Pref sensitivity.** A non-cumulative pref costs A a little. It erases B's pref entirely.
- **Net read.** On disclosed facts, A carries the better risk-adjusted shape at the same headline. B needs a higher IRR or multiple to be comparable, and both need the same disclosure package before either can be screened on the merits.
