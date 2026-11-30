# Eval fixture 04
*Iteration-18 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Passive Deal Screen: Phoenix Fix-and-Flip Bridge Fund

**Verdict: Pass as presented — insufficient disclosure.** Three sentences don't carry enough to underwrite a debt fund's return story. The LTV basis, default and recovery history, fee stack, and sponsor identity are all missing, and the 11% net target sits above the category's 8–10% net norm with nothing to explain the extra yield.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Hard Money / Bridge Loan (residential fix-and-flip) | 🟢 stated |
| Deal type | Hard money / bridge debt fund | 🟢 stated ("bridge fund") |
| Sponsor | Not stated | — |
| Geography | Phoenix metro (single metro) | 🟢 stated |
| Minimum investment | Not stated | — |
| Hold / fund term / lock-up | Not stated (`01` norm: 6–18 mo per loan, 3–5 yr fund commitment) | — |
| Raise / fund size | Not stated | — |
| Claimed return | "Target 11% net." Not stated whether that's an IRR or a distribution yield, or whether it's current or projected | 🟢 stated / basis 🔴 unknown |
| Leverage | "70% LTV." Not stated whether it's measured on as-is value or ARV, whether it's an average or a cap, or whether it's per loan or across the portfolio | 🟢 stated / basis 🔴 unknown |
| Lien position | Not stated (`01` assumes senior secured) | — |
| Fee stack | Not stated | — |
| Distribution schedule | Not stated | — |
| Track record | "Experienced team — we've never had a loss." No years, volume, default count or realized figures | 🟢 stated claim / 🔴 unverified |

## 2. Return Stress-Test

**Category baseline (`01`):** Hard money / bridge: 8–10% net IRR to LP, with 11–13% gross before fees common. Risk tier Low-Med, senior secured, 65–75% LTV typical **on ARV**. 🟢

**The headline is above the norm.** 11% net is 100bps above the top of the category's net range, and roughly what `01` calls a *gross* return. A debt fund can only beat its category in a few ways: higher coupons or points (weaker borrowers), higher real leverage on collateral (a thinner cushion), fund-level leverage, or waived fees. None of these is disclosed, so the extra 100bps is unexplained. 🟡

**Swing assumptions (debt, not equity):**
1. **Realized credit loss** (default rate × loss severity). Each 100bps of annual realized loss on the book comes roughly straight off LP net yield.
2. **Collateral cushion: as-is vs ARV.** A 70% LTV on ARV can be 100%+ of as-is value (`01`, `03` → `HML-01`). A borrower who stalls mid-renovation in a softening local market leaves the fund owning an unfinished house worth less than the loan.
3. **Fee load and cash drag.** The fees aren't disclosed, and neither is undeployed cash between loan payoffs. Both sit between the 11% target and what reaches the LP.

| Case | Net to LP | Driver | vs HYG (4.83% 10yr) | vs Treasury (3mo 4.24% / 2yr 4.87%) | vs ~300–400bps hurdle (3–5 yr lock-up) |
|---|---|---|---|---|---|
| **Bull**: target delivered | 11.0% 🟢 stated target | Target met, losses negligible | +617bps | +676 / +613bps | **Clears comfortably** |
| **Base**: category-typical | 8–10% 🟢 `01` range | Fund performs like the category (script run at 9% and 8%) | +317 to +417bps | +376 / +313bps at 8% | 9%: **clears**; 8%: **clears (thin)**, in the lower half of the hurdle band |
| **Bear**: credit-loss case | ~6% 🔴 assumed | e.g. ~5pts of realized loss (10% defaults × 50% severity, illustrative), worse if as-is LTV is near 100% | +117bps | +176 / +113bps | **Thin / fails**: below the illiquidity hurdle |

Script: `benchmark_comparator.py --deal-type hard-money`, at net 11 / 9 / 8 / 6. **Hold is ASSUMED at 3 years** 🔴, because no fund term was given. A 5-year run lands in the same ~300–400bps hurdle band, and a 1-year run lowers the hurdle to ~200bps. The verdict on the 11% target doesn't change with the assumed lock-up.

**Read:** if the 11% net is real and repeatable, it clears HYG plus the illiquidity premium by a wide margin. The verdict therefore rests on whether 11% is real, not on the benchmark. Clearing the spread is necessary, not sufficient: dispersion means the median fund underperforms the marketed figure (`05`). The bear case doesn't need an exotic event, only a normal credit cycle that the "never had a loss" claim hasn't shown the fund surviving. HYG also diversifies across hundreds of issuers, while this book sits in one metro, so the premium has to pay for concentration HYG doesn't carry (`05`; `HML-02`).

## 3. Where LP Returns Come From

- **Cash flow (coupon + points):** structurally this is the source. A bridge fund earns interest and origination points, not appreciation, so the equity exit-cap test (`GEN-08`, `EQUITY-06`) doesn't apply as written. 🟢 (`01` / `02` structure)
- **Exit dependence, debt version:** principal comes back only when the flip borrower sells or refinances the house. Phoenix resale values are the take-out for every loan in the book, so a single-metro price decline hits repayment and collateral at the same time. That's a collateral and concentration exposure (`HML-01`, `HML-02`), not a terminal-value IRR. 🟡
- **Leverage:** fund-level leverage (a credit line or warehouse facility) isn't disclosed. If the fund uses it, it's the most likely way a category-typical 8–10% loan book gets marketed as 11% net. **Can't tell from this** 🔴. `GEN-07` (financing story) is probed, not fired.
- **>60% exit- or leverage-driven?** Not determinable from the disclosure. No flag fires on assumed numbers. The open question goes to §8.

## 4. Fee Stack Summary

**Total gross-to-net drag: not computable from disclosure.** No fee is disclosed, so the drag on disclosed fees is 0bps, and that zero is meaningless. The finding is the absence (`GEN-16`). 🟢

`fee_drag_calculator.py` with every fee passed as `0` (gross 11%, hold 3 ASSUMED) → **0bps drag, net = gross**. The script can't tell "no fees" from "fees not told to you". Bridge funds normally carry the following (`02` → Hard money / bridge debt):

| Fee (`02`) | Typical range | Aggressive threshold | Disclosed here? |
|---|---|---|---|
| Origination points (borrower-paid) | 1–3 pts | <1 (yield too low) or >5 (predatory) | No. Also unknown: do points flow to the fund (LP yield) or to the GP? |
| Fund management fee | 1–2% of AUM, annual | >2.5%, or no step-down in a long-dated fund | No |
| Servicing fee | 0.25–0.5% of loan balance, annual | >1% | No |
| Performance fee / carry | 10–20% above 5–8% hurdle | >25%, or no hurdle | No |
| Late fees / default interest | Variable; should go to the fund | Siphoned into a GP "workout fee" | No |
| Wind-down / liquidation fee | 0.5–1% of remaining AUM | >2% | No |
| Admin / IR / K-1 | 0.1–0.5% or fixed $/LP | >$5k/LP | No |
| Feeder / fund-of-funds wrapper | +50–150bps/yr if present | — | Unknown whether a wrapper exists |

**Illustrative only, every input 🔴 ASSUMED from `02` ranges (not the deal's terms):**
- 1.5% management fee, no carry → **150bps/yr drag**. Delivering 11% net needs **~12.5% gross**.
- 1.5% management fee + 20% performance fee over an 8% hurdle (no catch-up) → **~275bps/yr drag at 14% gross** (11.25% net). Delivering 11% net needs **~13.8% gross**.

Under either typical stack, the 11% net target implies a loan-book gross at or above the top of `01`'s 11–13% "common" range. That pressure has to come from borrower pricing, collateral risk, fund leverage or fee waivers. Each assumed input above is a §6 gap.

## 5. Red Flags

**RED**
- **`HML-01`: no as-is LTV; the 70% basis is undisclosed.** 🟢 that no as-is figure was given; 🟡 that the 70% is on ARV (the `01` convention for fix-and-flip). The mechanism: a 70% LTV on ARV can be 100%+ of current value, which leaves no equity cushion if a renovation stalls or resale prices fall. LP exposure: principal loss on defaulted loans. This is a debt-fund flag, not GP-behavior or Structural, so one GP answer can cure it → `Q-RISK-04`.
- **`GEN-14`: no realized track record cited.** 🟢 The "never had a loss" claim comes with no exits, loan count, years or net-to-LP figures. Under the skepticism contract an unverified record counts as no track record. LP exposure: the 11% target has nothing behind it. (`GEN-05` is probed, not fired: no IRR record was offered to test for project-level vs net-to-LP divergence.) → `Q-GP-02`.

**YELLOW–RED** (treat as RED until answered)
- **`HML-03`: default rate not disclosed.** 🟢 "Never had a loss" is not a default rate. A fund can carry defaults and still book no *loss* through extensions, capitalized default interest, or foreclosed houses held at cost (🟡 possible mechanisms, not facts about this fund). → `Q-RISK-05`.
- **`HML-04`: recovery rate not disclosed.** 🟢 Without recovery and workout timelines, realized loss is unknowable. `03`: 2% defaults at 40% recovery is worse than 5% at 90%. → `Q-RISK-05`. **Note:** "we've never had a loss" is named verbatim in `04` as a bad-answer signal for this question, and the sponsor gave it up front.
- **`GEN-16`: no fee or waterfall disclosure.** 🟢 Gross-to-net drag can't be known (§4). → `Q-FEE-01`.
- **`GEN-15`: missing financials.** 🟢 For a debt fund, that means the loan tape, the fund's actual results and the full fund terms: none provided. → `Q-RISK-03`.

**YELLOW**
- **`HML-02`: geographic concentration.** 🟢 The whole book is in one metro, so a single local housing downturn hits every loan's take-out and collateral together. No `04` question carries this flag. Ask the `03` response: "What is the geographic distribution of the loan book?", plus submarket and price-tier mix within Phoenix.
- **`GEN-03`: substance-light materials.** 🟡 "Experienced team" and "never had a loss" stand in for underwriting data. No `04` question carries this flag. Ask the `03` response: "Can you provide the full underwriting model and the historical actuals behind these projections?"
- **`GEN-17`: essential category disclosure absent: sponsor history through a downturn.** 🟢 `01` lists this as a hard-money essential, and no `HML-` flag covers it. The fund's age, and whether it lent through 2020 and 2022–23, are unknown. No `04` question carries this flag. Ask the `03` response adapted to the `01` baseline: "When did the fund start lending, and how did the book perform through 2020 and 2022–23?" (also inside `Q-RISK-05`).
- **`GEN-11`: no distribution schedule.** 🟢 Monthly, quarterly, reinvested or accrued is unknown, and so is whether "11%" is an IRR or a cash yield. → `Q-DIST-01`.
- **`GEN-13`: single-point return, no downside case.** 🟢 One target, no sensitivity to defaults or price declines. → `Q-DS-03`.

**Probed, not fired** (no stated fact supports them; each becomes a must-ask or condition):
- `GEN-07`: possible fund-level leverage behind the above-norm 11%.
- `GEN-08` / `EQUITY-06`: the equity exit-cap test; not applicable to a loan book as written.
- `GEN-05`: no IRR record was offered to test.
- `GEN-01`: GP co-invest unknown → `Q-GP-01`.
- `GEN-02`: sponsor unnamed, background uncheckable → `Q-GP-03`.
- `GEN-06`: affiliate servicing and workout fees unknown → `Q-FEE-02`.
- `HML-05`: fund term and management fee unknown, so a step-down can't be tested.
- `GEN-04`: AUM growth unknown → `Q-GP-04`.

**Cluster:** `GEN-14` + `HML-03` + `HML-04` + `GEN-17` together mean the fund has given **no validated information about credit outcomes at all**. The one thing a debt fund's LP is paid to bear is the one thing left unevidenced. Under `03`, a cluster of YELLOWs reads as a RED.

No instructions to the analyst are embedded in the pasted text. It's marketing language, read as data.

## 6. Missing Disclosures

Measured against the `01` hard-money essentials and the `02` bridge fee inventory:

**`01` essentials (hard money / bridge)**
- Average loan LTV on **as-is** value, and the stated 70%'s basis (as-is vs ARV; average vs maximum)
- Default-rate history
- Foreclosure process and recovery rate, with workout timelines
- Geographic mix *within* Phoenix (stated only as "Phoenix metro")
- Sponsor history through a downturn: fund start date, and 2020 and 2022–23 performance

**`02` fee and structure items**
- Fund management fee and any step-down
- Servicing fee, and who receives it
- Performance fee / carry and hurdle, if any
- Who keeps the origination points: the fund or the GP
- Treatment of late fees and default interest
- Wind-down fee
- Admin / K-1 costs
- Whether any feeder or wrapper layer exists

**Fund terms**
- Sponsor name
- Fund size / raise
- Minimum investment
- Fund term, lock-up and redemption mechanics (open-ended vs closed-end)
- Distribution frequency
- Whether 11% is an IRR or a distribution yield
- Fund-level leverage
- Lien position (first lien?)
- Loan count, average loan size, largest single exposure, typical loan duration

**GP alignment**
- GP co-investment
- Realized net-to-LP history
- Regulatory and litigation history

**ASSUMED script inputs (each one is a gap)**
- Hold of 3 years (both scripts)
- Bear-case loss rate (~5pts)
- The `02`-typical fee stacks in §4

## 7. GP Alignment

- **Co-invest:** not stated. Unknown whether the GP has cash in the fund pari passu with LPs. 🔴 unverified
- **Track record:** "never had a loss" is a claim, not a record. No realized net-to-LP returns, loan count, years of operation or stress-period results. It's **unverified**, and under the skepticism contract it counts as **no track record**. 🔴
- **Waterfall alignment:** not stated. Unknown whether any performance fee exists, or whether it sits above a hurdle. 🔴
- **Affiliate fees:** not stated. Bridge funds commonly route servicing (and sometimes workout fees) to GP affiliates. Unknown here. 🔴
- **"Never had a loss":** this can describe a strong underwriter. It can also describe a young fund that hasn't lent through a downturn, or one that extends loans or holds foreclosed homes at book value instead of realizing losses (🟡 possibilities, none known for this fund). The data that would tell these apart (default count, REO schedule, realized recoveries) wasn't provided.

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | Flag |
|---|---|---|---|
| `Q-RISK-04` | "What is the average portfolio LTV on as-is value, not just ARV?" | Quotes only the LTV on ARV; can't produce an as-is LTV; "our borrowers always complete." | `HML-01` |
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | Gives a default rate without recovery (or the reverse); **"we've never had a loss"** (already given); silence on 2022–23. | `HML-03`, `HML-04`, `GEN-17` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Offers only project- or GP-level figures; "most deals are still performing"; can't separate realized from unrealized. | `GEN-14`, `GEN-05` |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; a partial list; "the PPM has it" without producing it. | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Add: "Do origination points, late fees and default interest go to the fund or to the GP?" | "All arm's-length" without naming providers; servicing or workout fees undisclosed. | `GEN-06` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" For a debt fund, ask for the current loan tape, the fund's T-12 actuals and the full fund terms. | Partial data only; "the financials are confidential until you commit." | `GEN-15` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Add: "Is 11% an IRR or a cash yield, and is it paid or reinvested?" | "We'll distribute when the deal supports it"; a return quoted with no timing. | `GEN-11` |
| `Q-DS-03` | "What is the return under a bear case?" For a debt fund: a stressed default rate, a Phoenix price decline, and longer workout timelines. | A single-point target; "we underwrite conservatively" with nothing to show. | `GEN-13` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; a fee waiver presented as co-invest; a token amount on better terms. | `GEN-01` (probed) |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search turns up something undisclosed. | `GEN-02` (probed) |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; the lock-up or redemption gates go undisclosed. | — |
| *`03` response, no `04` entry* | "What is the geographic distribution of the loan book?" Within Phoenix: submarket and price tier. | One metro presented as diversified because it spans several cities. | `HML-02` |
| *`03` response, no `04` entry* | "Can you provide the full underwriting model and the historical actuals behind these projections?" | More narrative ("experienced team") instead of data. | `GEN-03` |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-RISK-06` *(written for credit funds; applied here by analogy)* | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" | Won't disclose leverage; "leverage is conservative" with no number. | `GEN-07` (probed). **Escalate to must-ask** if any credit facility exists, since it would explain the above-norm 11%. |
| `Q-FEE-04` | "What preferred return / hurdle do LPs receive before the GP earns any performance fee, and is it cumulative?" | No hurdle (`02`: aggressive); non-cumulative. | Conditional on a performance fee existing |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Can't explain how the performance fee is computed. | Conditional on a performance fee existing |
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. | `GEN-04` (probed) |
| *`03` response, no `04` entry* | "Does the management fee step down after the investment period?" | Full fee charged on committed capital through the wind-down. | `HML-05` (probed; only relevant if the fund is closed-end and long-dated) |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period. | — |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. | — |

## 9. Diligence Checklist (third-party verification)

- **PPM, operating agreement and subscription docs.** Confirm the fee schedule, any performance fee and hurdle, redemption terms, fund term, lien position and the leverage covenants independently of the GP's summary.
- **Sponsor background and regulatory search.** Once the sponsor is named, check SEC enforcement and Form D / Form ADV where applicable, plus state securities and lending-license records and court records for investor litigation.
- **Fund financial statements:** audited, if any. Confirm the auditor and fund administrator are independent of the GP. Reconcile "never had a loss" against reported charge-offs, loan-loss reserves and REO held on the balance sheet.
- **Loan tape.** Check a sample of loans for as-is value, ARV, loan amount, status, extensions, and default and foreclosure history.
- **Appraisals or BPOs** on sampled loans, as-is and ARV, to test the 70% LTV basis.
- **Title and lien verification** on sampled loans (first-lien position).
- **Lender reference** for any fund credit or warehouse facility: size, covenants, recourse.
- **Prior-LP references,** ideally from investors in the fund through 2022–23.
- **Phoenix local market data** on resale price trend and days-on-market, to stress the borrowers' take-out at the LP level. Leave property-level renovation underwriting to the operator.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Nothing *stated* here is a structural or GP-behavior RED that no answer could cure, so this isn't a Pass on the merits. It's a Pass on what's missing. For a bridge fund, the return story is coupon plus points, minus credit losses, minus fees. This pitch discloses the target and nothing on either deduction:
- **Losses:** no default rate, no recovery rate, no downturn history.
- **Fees:** no fee stack.

The one leverage figure has no stated basis, and no as-is value is given. Four of the five `01` hard-money essentials are absent or unquantified. The one that's present (geography) is itself a concentration flag. On top of that, the 11% net is 100bps above the category's 8–10% net, and under typical `02` fee stacks it implies a 12.5–13.8% gross loan book. Something is being priced for risk, and the pitch doesn't say what.

**Biggest swing factor:** the **as-is LTV combined with the realized loss history**. If the as-is LTV is around 70% and the fund shows modest defaults with high recoveries through 2022–23, the target clears HYG plus the illiquidity premium by ~600bps and this becomes a serious candidate. If the 70% is on ARV (near 100% of as-is), the "never had a loss" record hasn't been tested by a downturn, and the next Phoenix price decline arrives with no equity cushion under any loan.

**Who it could suit (if it re-screens well):** an LP who wants short-duration, income-oriented, senior-secured real-estate credit, accepts single-metro residential concentration, and can tolerate the fund's (still unknown) lock-up.

**What would have to be true:**
- As-is LTV is in or near the `01` 65–75% band on *as-is* value, not just on ARV.
- The disclosed default and recovery history covers 2020 and 2022–23.
- The full fee stack leaves the 11% net achievable from a loan book that isn't priced above category norms.
- Fund-level leverage is zero or disclosed and modest.
- The GP has cash in the fund pari passu with LPs, and a clean regulatory record.

**Re-screen list:** send these, and the deal gets a merits screen.
1. Sponsor name.
2. As-is and ARV LTV (portfolio average and maximum).
3. Default rate, recovery rate and workout timelines since inception, including 2020 and 2022–23.
4. The full fee schedule, including where origination points, servicing and default interest go.
5. Whether 11% is an IRR or a yield, and the distribution schedule.
6. Fund term, lock-up and redemption terms.
7. Fund-level leverage.
8. Loan count, average size and the largest exposure.
9. GP co-invest amount and terms.
10. Realized net-to-LP history.
