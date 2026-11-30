# Eval fixture 08
*Iteration-14 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Deal Screen: Multifamily Syndication (single asset, sponsor unnamed)

**Verdict: Pass.** Six RED flags fire on terms you were told outright: no GP capital, a principal named in a prior SEC action, an American waterfall with a 50% promote and no clawback, a rate cap that expires before the loan matures, and an all-unrealized track record. More disclosure would not fix any of them.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated by you or taken from a reference file · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily 🟢. Value-add or core is **not stated**, so the `01` baseline is read as value-add (5–7 yr hold, 12–15% realized net IRR blended) 🟡 |
| Deal type | Equity syndication, single asset 🟢 |
| Sponsor | Not stated. GP co-invest is zero ("our expertise is our investment") 🟢. One principal was named in a prior SEC action 🟢 |
| Geography / submarket | Not stated |
| Minimum investment | Not stated |
| Hold period | Not stated |
| Raise size | Not stated |
| Claimed return | Not stated. Projections show only an upside case 🟢 |
| Waterfall | American (deal-by-deal), 50% promote, no clawback 🟢. Pref, catch-up and tiers are not stated |
| Debt | Floating rate. Rate cap expires in 12 months (≈Nov 2027 if counted from today 🟡). Loan matures in 2028 🟢 |
| Fees (acquisition, asset mgmt, disposition, financing, admin) | Not stated |
| Track record | All current, unrealized marks 🟢 |

---

## 2. Return Stress-Test

**No return figure was given**, so there is nothing to stress on the deal's own numbers. The ranges below come from `scripts/fee_drag_calculator.py` and `scripts/benchmark_comparator.py`. The only disclosed input is the **50% promote** 🟢. Gross IRR, hold, pref and catch-up are script demo defaults (15% / 7 yr / 8% / 100%) and are 🔴 ASSUMED. Treat these numbers as an illustration of the structure, not as a prediction for this deal.

**The swing assumptions** (named here, but none of them disclosed):
1. **Debt cost after the cap expires.** This is the swing factor specific to this deal. Once the cap rolls off in about 12 months, the floating rate is unhedged until the 2028 maturity.
2. **Refinance or sale at the 2028 maturity.** Whatever the market looks like then, the loan forces a refinance or a sale.
3. **Exit cap and rent growth.** `01` calls the exit cap "the single biggest swing in most pro formas."

| Case | What has to happen | Net-to-LP (illustrative) | vs VNQ (4.92% 10yr) + 7-yr illiquidity hurdle (~400–600 bps) |
|---|---|---|---|
| **Bull** (the sponsor's upside case) | Rents and exit cap land as the sponsor projects, and the cap expiry is refinanced cleanly. 15% gross 🔴, 50% promote, fees taken as 0 because none were disclosed | **9.02%** (promote drag 598 bps/yr) | +410 bps → **CLEARS (thin)**, in the lower half of the band |
| **Base** | Same 15% gross 🔴, but the undisclosed fees land at the `02` worked-example levels (2% acq, 1.5% AM, 1% disp, 0.3% admin) 🔴 | **6.79%** (total drag 821 bps/yr) | +187 bps → **THIN / FAILS** |
| **Bear** | The cap expires into elevated rates, debt service rises, and distributions shrink. 10% gross 🔴, 50% promote, fees taken as 0 | **6.56%** (promote drag 344 bps/yr) | +164 bps → **THIN / FAILS**. Only ≈138 bps over the 10yr Treasury (5.18%) |
| **Bear, not modelable** | The cap expires and the 2028 maturity arrives with no refinance on viable terms | Possible capital call or a forced sale. LP principal is at risk 🟡 | The scripts can't model capital loss. This is the 2022–24 failure pattern behind `GEN-10` |

**What this shows** 🟡: under the sponsor's own upside case, with zero fees, the deal barely clears the illiquidity hurdle. Once there is any realistic fee load or any shortfall in performance, it fails. That makes the 50% promote the main source of weakness on the return side. For comparison, a 20% promote with the same assumed inputs nets **12.83%** (217 bps drag). The extra 30 points of promote cost the LP about **381 bps a year**.

Amplifiers from `05` that raise the hurdle further: **single-asset concentration** (one asset vs VNQ's basket of hundreds) and **dispersion** (the median fund trails the marketed figure). A projection with only an upside case (`GEN-13`) hides exactly the scenario this table needs.

Flags touched here: `GEN-10`, `GEN-09`, `EQUITY-07`, `GEN-13`, `EQUITY-04`/`EQUITY-05` (pref not stated), `GEN-18`.

---

## 3. Where LP Returns Come From

**Can't tell from this** 🔴. There is no IRR breakdown, no going-in or exit cap, and no in-place cash flow figure. So the >60% test can't be run for exit dependence (`GEN-08`) or for leverage dependence (`GEN-07`).

The structure still points in one direction 🟡:
- **Unlevered overlay (`05`).** The NCREIF NPI returned **5.00%** over the trailing four quarters, almost all of it income (2025 residential: 5.3%). Any levered projection well above that comes from leverage plus assumed appreciation, not from operations.
- **Short-dated floating-rate debt.** The loan matures in 2028, the hold is unstated, and the projections are upside-only. Together these suggest the return depends on a refinance or sale event (exit or refi), not on in-place income. That is the profile of a financing story (`GEN-07` + `GEN-08` + `EQUITY-06`). It is **not fired**, because firing it would rest on 🔴 assumptions. It is a must-ask instead: Q-DS-01, Q-DS-02, Q-EXIT-01.

---

## 4. Fee Stack Summary

| Layer | Disclosed? | Note (`02`) |
|---|---|---|
| Promote | **50%** 🟢 | `02` aggressive threshold is >30%. This is 20 points above the top of the 15–30% market range |
| Waterfall | American, no clawback 🟢 | `02`: missing clawback in a deal-by-deal waterfall is "a major flag" |
| Preferred return | Not stated | Pref <6% or no pref is `EQUITY-04` |
| Catch-up | Not stated | A 100% catch-up (`EQUITY-03`) means the GP takes the full 50% of total profit. With no catch-up, the GP's share falls to about 33% (script, assumed inputs) |
| Acquisition fee | Not stated | Typically 1–2% of equity |
| Asset management fee | Not stated | Typically 1–2% of equity, annual |
| Disposition / loan placement / refinance | Not stated | A 2028 maturity makes a refi fee likely if the plan refinances 🟡 |
| Admin / IR | Not stated | — |
| Affiliate fees (PM, CM) | Not stated | `GEN-06` probe. With zero co-invest, fees are the GP's only economics ahead of the promote 🟡 |

**Total gross-to-net drag: not computable from disclosure.** That gap is itself the finding (`GEN-16`).
- Promote alone: **≈598 bps/yr** at 15% gross, 7 yr, 8% pref, 100% catch-up (all 🔴 assumed). Every other fee entered as 0 because none is disclosed. Each zero is a §6 gap.
- If the undisclosed fees match the `02` worked example: **≈821 bps/yr** total drag, and a 15% gross becomes a 6.79% net.

---

## 5. Red Flags

**RED**
- **`GEN-01` Zero GP co-investment** 🟢. "Our expertise is our investment" means the GP has nothing at risk. It collects fees and a 50% promote whatever happens to LP capital. The sponsor has already given the **bad-answer signal** for Q-GP-01 almost word for word ("Our sweat equity is our investment").
- **`GEN-02` Prior regulatory action** 🟢. A principal was named in a prior SEC action. `03` reads this as a possible pattern of investor harm or compliance failure. The outcome, role and date are unknown 🔴, so that context is a must-ask, not a reason to wave the flag off.
- **`EQUITY-01` American waterfall with high promote** 🟢. The 50% promote is well above the >30% threshold.
- **`EQUITY-02` No clawback in a deal-by-deal waterfall** 🟢. On a single asset, the risk shows up as interim promote: promote paid on a refi or on interim distributions before the sale result is known. If the sale or the 2028 maturity then impairs capital, there is nothing to recover 🟡. `03` treats `EQUITY-01` + `EQUITY-02` together as RED when paired with a high promote, and that is the case here.
- **`GEN-10` Rate cap expires before maturity** 🟢. The cap rolls off in about 12 months. The loan matures in 2028, so the debt runs unhedged for somewhere between ~1 and ~13 months depending on the maturity month 🟡. That window ends at a forced refinance or sale. Failure path per `03`: the cap expires, rates stay high, debt service jumps, distributions disappear, and the 2028 maturity hits a refi market that may be frozen.
- **`GEN-14` Unrealized-only track record** 🟢. All marks are current and unrealized, so the sponsor has never shown it can exit and return capital. Under the skepticism contract, an unrealized track record counts as no track record. (`GEN-05` is subsumed: it's unknown whether the marks are project-level or net-to-LP, and Q-GP-02 settles both.)

**YELLOW–RED**
- **`GEN-16` Fee schedule and pref not disclosed** 🟡. The waterfall type and promote were disclosed, but there is no fee inventory, pref or catch-up, so the drag in §4 can't be calculated. (It may be in a PPM you didn't paste.)

**YELLOW**
- **`GEN-13` Projections show only an upside case** 🟢. With no downside case, the LP can't see how fragile the return is to the cap expiry and the 2028 maturity, which are exactly the risks this deal carries. (`GEN-03`, marketing-heavy materials, is not fired: one-sided projections alone don't establish it.)

**Probed, not fired** (they need terms that weren't disclosed): `GEN-09` (2028 maturity vs an unstated hold; it almost certainly falls inside a 5–7 yr multifamily hold 🟡) · `EQUITY-07` (refi dependence; no refi plan is stated) · `GEN-07` / `GEN-08` / `EQUITY-06` (financing-story family; no cap rates or IRR breakdown) · `EQUITY-03` / `EQUITY-04` / `EQUITY-05` (catch-up and pref not stated) · `GEN-06` (affiliate fees) · `GEN-11` (no distribution schedule) · `GEN-12` / `GEN-15` (no T-12 or rent roll mentioned) · `GEN-18` (rent growth in an unknown submarket).

**Clusters**
- **No alignment, no proof.** `GEN-01` + `EQUITY-01`/`EQUITY-02` + `GEN-14` + `GEN-02`. The GP has no capital in, takes half the profit, owes nothing back, has never realized an exit, and has a regulatory history. Every protection an LP usually relies on is missing at once.
- **Debt timing.** `GEN-10` + (`GEN-09`, `EQUITY-07`). The single asset's cap expiry and maturity fall close together, with no second asset to spread the risk.

---

## 6. Missing Disclosures

Against the `01` multifamily essentials and the `02` equity fee inventory:
- **Return figures.** No target net IRR, equity multiple or cash-on-cash. Gross vs net is unknown.
- **Hold period.** None is stated, even though the debt matures in 2028.
- **Rent roll and T-12 actuals** (`GEN-15`, `GEN-12`).
- **Pro forma exit cap with sensitivity.** There is no downside case at all (`GEN-13`).
- **Full debt terms.** Spread, index, loan amount/LTV, extension options and conditions, cap strike, and the cost to replace the cap.
- **Refi assumptions** (`EQUITY-07`).
- **GP track record on prior multifamily exits.** There are none. Marks only (`GEN-14`).
- **Fee schedule.** Acquisition, asset management, disposition, loan placement, refinance, admin, and affiliate PM/CM (`GEN-16`, `GEN-06`).
- **Pref rate, cumulative or not, and catch-up** (`EQUITY-03`/`EQUITY-04`/`EQUITY-05`).
- **Distribution schedule** (`GEN-11`).
- **Sponsor identity, geography/submarket, minimum, raise size.**
- **Details of the SEC action.** Which principal, what was alleged, the outcome, and the date.
- **Script inputs assumed rather than disclosed:** gross IRR 15, hold 7, hurdle 8, catch-up 100, and the fee levels in the base case.

---

## 7. GP Alignment

- **Co-invest:** **$0** 🟢. There is no cash and no pari-passu position. "Expertise" is not capital at risk.
- **Realized net-to-LP track record:** **none** 🟢. All marks are unrealized, so the record is **unverified**. Whether the marks are net-to-LP or project-level is unknown (`GEN-05`).
- **Waterfall alignment:** **poor** 🟢. A 50% promote with no clawback and no GP capital means the GP's payoff is a free option on the upside. It shares in no losses and has nothing to return 🟡. A 100% catch-up would make this worse (not stated).
- **Affiliate fees:** unknown. Q-FEE-02 is a must-ask.
- **Conduct:** a principal was named in a prior SEC action 🟢. The context is unverified.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | Flag |
|---|---|---|---|
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material"; blames the LP or regulator; an independent search turns up something they didn't disclose | `GEN-02` |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | **Already given:** "our expertise is our investment." Any later offer that is a fee waiver rather than cash, or a token amount on better terms, confirms the flag | `GEN-01` |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized | `GEN-14`, `GEN-05` |
| Q-FEE-03 | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Deal-by-deal, high promote, no clawback (already confirmed); can't explain the catch-up; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02` |
| Q-FEE-04 | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref below 6% or none; non-cumulative | `EQUITY-04`, `EQUITY-05` (and `EQUITY-03`: ask the catch-up rate) |
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; a partial list; "the PPM has it" without producing it | `GEN-16` |
| Q-FEE-02 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; no benchmark | `GEN-06` |
| Q-RISK-02 | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity (confirmed); extension cost not modeled; "rates should be lower by then" | `GEN-10` |
| Q-RISK-01 | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut | `GEN-09` |
| Q-EXIT-02 | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return needs a refi at lower rates; no fallback; "the refi market will reopen" | `EQUITY-07` |
| Q-DS-03 | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain | `GEN-13` |
| Q-DS-01 | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't break down the IRR; "real estate always appreciates"; IRR falls below the pref at a flat exit cap | `GEN-08`, `EQUITY-06` |
| Q-DS-02 | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | Treats the levered IRR as the only figure; "leverage is just how the deal works" | `GEN-07` |
| Q-EXIT-01 | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; no sensitivity | `EQUITY-06` |
| Q-RISK-03 | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "confidential until you commit" | `GEN-12`, `GEN-15` |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones | `GEN-11` |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism instead of submarket data; no supply pipeline acknowledged | `GEN-18` |
| Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; vague promises of liquidity | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed"; punitive dilution buried in the docs. *(Close to must-ask here: the cap-expiry path is how capital calls usually happen.)* | — |
| Q-GP-04 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM grew while the team stayed flat; no named asset manager | `GEN-04` |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist

- [ ] **Regulatory and background check on every principal.** SEC enforcement records, FINRA, state securities regulators, and litigation search. Get the actual order or settlement, not the sponsor's summary.
- [ ] **PPM and operating agreement.** Confirm the waterfall, promote, pref, catch-up, clawback (stated as none), every fee, and any affiliate arrangements.
- [ ] **Loan documents.** Maturity date, extension options and their conditions, rate-cap strike and expiry, cap-replacement requirements, and spread and index.
- [ ] **Independent rate-cap quote** for coverage from cap expiry to maturity at current pricing.
- [ ] **Appraisal and sales comps** for exit-cap and value support.
- [ ] **Rent roll and T-12**, cross-checked against bank statements or the lender's reporting.
- [ ] **Submarket supply and absorption data** behind any rent-growth assumption.
- [ ] **Track record verification.** Check unrealized marks against third-party appraisals or lender valuations, and confirm whether any prior deals have exited at all.

---

## 10. Verdict

**Pass.**

*Screening output only, not investment advice.*

**Reasoning.** This is a **merits** Pass, not "as presented — insufficient disclosure." The return story can't be underwritten from what was shared (no return figure, financials, cap rates or fees). But the verdict doesn't depend on that gap. It rests on six RED flags, every one a 🟢 stated term:
1. The GP has no capital at risk (`GEN-01`).
2. The GP takes half the profit (`EQUITY-01`).
3. The GP keeps anything paid before a loss (`EQUITY-02`).
4. The GP has never realized an exit (`GEN-14`).
5. A principal carries an SEC history (`GEN-02`).
6. The debt goes unhedged before a 2028 maturity on a single asset (`GEN-10`).

None of these is a disclosure gap that a fuller document could close. Even in the sponsor's own upside case with zero fees, the assumed-input illustration only thinly clears the VNQ-plus-illiquidity hurdle (≈410 bps against ~400–600 bps). With any realistic fee load, it fails.

**Biggest swing factor:** the **rate-cap expiry heading into the 2028 maturity** (`GEN-10`, with `GEN-09` probed). That is the path from a thin return to a capital call or forced sale. The **50% promote** is the biggest drag on the upside.

**Who it suits:** realistically no passive LP as structured. At most, an investor with independent, verified knowledge of this sponsor and the SEC matter, who can afford to lose the whole position, and who treats it as a single-asset speculation rather than income.

**What would have to be true to re-screen**, all of it, not some:
- A clean, independently verified explanation of the SEC action. The principal is not in a control role, or the matter was minor and fully resolved.
- Meaningful GP cash co-invest on pari-passu terms.
- Promote brought back within the `02` range (≤30%) above a cumulative pref of ≥6%, with a secured clawback or no promote on interim or refi distributions.
- The rate cap extended or pre-funded through maturity, plus a stated hold and a refi or extension plan that works without lower rates.
- A downside case, T-12 and rent roll, a full fee schedule, and at least some realized, net-to-LP exits.
