# Eval fixture 04
*Iteration-15 run 3, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Deal Screen: Phoenix Fix-and-Flip Bridge Fund

**Verdict: Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

Three sentences give a return target, an LTV with no stated basis, a single market, and a zero-loss claim with nothing behind it. None of the five essential disclosures for a hard money / bridge fund (`01`) is backed by data, and no fees are disclosed at all. That leaves too little to underwrite how the 11% gets earned or how it fails. The re-screen list is in §10.

Confidence tags: 🟢 stated / from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard Money / Bridge Loan (residential fix-and-flip) 🟢 |
| Deal type | Hard money / bridge debt fund (LP is a lender, not an equity owner) 🟢 |
| Sponsor | Not stated (described only as an "experienced team") |
| Geography | Phoenix metro only: a single-metro loan book 🟢 |
| Minimum investment | Not stated |
| Hold / fund term / lock-up | Not stated (category norm: 6–18 mo per loan, 3–5 yr fund commitment, `01`) |
| Raise / fund size | Not stated |
| Claimed return | "Target 11% net" 🟢. A target, not a realized figure. Not stated whether it is an annual distribution yield or an IRR, or net of which fees |
| Leverage on loans | "70% LTV" 🟢. Basis (as-is vs ARV) not stated |
| Lien position | Not stated (category norm is senior secured, `01`) 🟡 |
| Loan count / average loan size | Not stated |
| Fund-level leverage | Not stated |
| Distribution frequency | Not stated |
| Track record | "Never had a loss." No period, loan count, volume, default rate or recovery figures 🔴 unverifiable |

---

## 2. Return Stress-Test

**What drives a bridge-fund return.** The LP earns loan coupon plus origination points, minus fund fees and credit losses. Upside is capped by the coupon. The return can swing in three places:

1. **Credit losses = default rate × (1 − recovery).** The as-is equity cushion sets recovery: if 70% is on ARV, a stalled renovation can leave the loan at or above current value (`01`, `HML-01`).
2. **Phoenix resale prices.** Borrowers repay by selling the flipped house at ARV. A single-metro book has no offset if Phoenix resale values soften (`HML-02`).
3. **Fee stack and fund leverage.** Neither is disclosed, so the gap between loan yield and the 11% net is unexplained (§4).

| Case | Net to LP | Basis |
|---|---|---|
| Bull | ≈11%, little above | 🟡 Debt has capped upside. Default interest and late fees should accrue to the fund, not the GP (`02`), but they don't move a performing book materially. |
| Base | 11% target | 🟢 stated, 🔴 unverified. No loan pricing, fees or loss history to build it from. |
| Bear (illustrative) | ~8% → ~6% | 🔴 assumed. 8% is the bottom of the category's 8–10% net range (`01`). 6% stands for a credit event: e.g. ~10% of the book defaulting at ~50% loss severity in one year removes ~500 bps. That severity is plausible only if `HML-01` holds (thin as-is cushion). Cash drag between loan payoffs and redeployment also pulls toward the low end. |

**Against the category.** The 11% net target sits 100–300 bps above the hard money / bridge norm of 8–10% net (`01`) 🟢. A higher-than-normal net figure for this type has to come from somewhere: higher-risk loans, top-of-range points, an unusually lean fee stack, or fund-level leverage (`CREDIT-01`, not fired, probed below). Above-norm is a question to answer, not a point in the fund's favor.

**Against the public comparator** (`benchmark_comparator.py`, deal type `hard-money`; lock-up not disclosed, so I ran it at assumed 1-, 3- and 5-year lock-ups 🔴):

| Scenario | Net to LP | Premium over HYG (4.83% 10yr) | Illiquidity hurdle | Read |
|---|---|---|---|---|
| Target, ≤1 yr lock-up | 11.00% | 617 bps | ~200 bps | Clears comfortably |
| Target, 3–5 yr lock-up | 11.00% | 617 bps | ~300–400 bps | Clears comfortably |
| Bear, 3 yr | 8.00% | 317 bps | ~300–400 bps | Clears (thin): lower half of the hurdle band |
| Bear, 3 yr | 6.00% | 117 bps | ~300–400 bps | Thin / fails: below the illiquidity hurdle |

- **Duration-matched Treasury floor** (`05`): at 11% net, the spread over the 3mo–2yr bill (4.24–4.87%) is ≈613–676 bps. That is above the category band of ≈315–575 bps, which again shows the target is above norm 🟢.
- **At the target, the lock-up is paid for, but the target is unverified.** The comparison only holds if the 11% is real, net of every fee, and not produced by fund leverage. A modest credit event pushes it below the hurdle.
- Beating the spread is necessary, not sufficient. Dispersion means the median fund falls short of the marketed figure (`05`, Preqin note).

---

## 3. Where LP Returns Come From

- **Contractual income, not appreciation.** A bridge fund's return is coupon plus points 🟢 (`01`). The equity-deal family of flags doesn't apply in its equity form, so they are cited as not fired: no exit cap (`EQUITY-06`), no terminal-value share of IRR (`GEN-08`), no cap-rate-compression story (`GEN-07`).
- **The hidden exit dependence sits one level down.** Each loan is repaid by the borrower's sale of the flipped house at ARV. LP principal therefore depends on Phoenix resale prices and on renovations finishing 🟡. A performing book looks like steady income until a resale downturn turns many payoffs into workouts at once. That is the specific way this fund fails, and it compounds with single-metro concentration (`HML-02`).
- **Possible leverage-driven return.** If the fund borrows (a credit line or loan sales), part of the above-norm 11% could be fund leverage on an ordinary loan book (`CREDIT-01`, the debt-fund version of the financing story). The fund hasn't said whether it borrows. This is a must-ask, not a fired flag 🔴.
- **Share of return from exit or leverage:** can't tell from this. No loan pricing, fee or leverage data.

---

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from disclosure. That is the finding (`GEN-16`).**

`fee_drag_calculator.py` with every undisclosed fee passed as `0` and gross set equal to the stated 11% returns **0 bps** of drag. The figure is meaningless: it only shows that the disclosed stack is empty, not that the fund is free. The script also defaulted hold to an assumed 7 years 🔴, which is irrelevant at zero fees.

**The `02` hard money / bridge inventory, all undisclosed:**

| Fee | `02` typical | Aggressive | Disclosed? |
|---|---|---|---|
| Origination points (borrower-paid) | 1–3 pts | <1 or >5 pts | No. Also need to know whether points go to the fund or the GP |
| Fund management fee | 1–2% of AUM, annual | >2.5% | No |
| Management-fee step-down | Expected in long-dated funds | Absent = flag (`HML-05`) | No |
| Servicing fee | 0.25–0.5% of balance, annual | >1% | No |
| Performance fee / carry | 10–20% over 5–8% hurdle | >25%, or no hurdle | No |
| Late fees / default interest | Should go to the fund | Siphoned into a GP "workout fee" | No |
| Wind-down / liquidation fee | 0.5–1% of remaining AUM | >2% | No |
| Admin / IR / K-1 | 0.1–0.5% or fixed $/LP | >$5k/LP | No |
| Feeder / fund-of-funds wrapper | +50–150 bps if present | — | No |

**Illustrative reconciliation (all fee inputs 🔴 assumed from `02` ranges; 3-year term assumed):**

| Assumed stack | Gross needed | Net | Drag |
|---|---|---|---|
| Lean: 1.0% mgmt + 0.25% servicing, no carry | 12% | 10.75% | 125 bps |
| Mid-range: 1.5% mgmt + 0.25% servicing + 20% carry over 8% hurdle, no catch-up | 13% | 10.18% | 282 bps |
| Same mid-range stack | 14% | 11.00% | 300 bps |

Read 🟡: with a mid-range `02` fee stack, an 11% net needs about 14% gross. That is above the 11–13% gross the category usually earns (`01`). For the 11% to hold, the fund must have a lean fee stack, top-of-range loan pricing (riskier borrowers or higher points), or fund leverage. Each of these is a different risk, and the fund hasn't disclosed which applies.

---

## 5. Red Flags

**RED**

- **`HML-01` — LTV with no as-is figure.** The fund quotes "70% LTV" with no basis. Fix-and-flip lending is typically sized on ARV (`01`) 🟡. A 70% LTV on ARV can be 100%+ of current value. LP exposure: if a renovation stalls, the fund may hold a loan worth more than the house, with no equity cushion. Resolves if the fund discloses as-is LTV. → `Q-RISK-04`.
- **`GEN-14` — No realized track record cited.** "Never had a loss" is a claim, not a record: no period, loan count, volume, or repaid-vs-outstanding split 🟢 (absence). Foreclosed homes still held at cost would not yet show as a realized loss, so a zero-loss claim can coexist with impaired assets 🟡. LP exposure: no validated evidence of credit performance. (`GEN-05` cited parenthetically: no IRR of any kind is offered, so there is no GP-vs-LP gap to test yet; the question below forces net-to-LP realized figures either way.) → `Q-GP-02`.

**YELLOW–RED** (treat as RED until answered)

- **`HML-03` — Default rate not disclosed.** "Never had a loss" is not a default rate: a fund can have many defaults and still claim no loss through full recoveries, extensions or REO held at cost 🟢 (absence). LP exposure: the fund's real credit history, and whether the team lent through 2020 and 2022–23, is unknown. → `Q-RISK-05`.
- **`HML-04` — Recovery rate not disclosed.** No workout timelines or realized recoveries 🟢. Workout skill determines the LP's realized loss. The zero-loss claim is the specific bad-answer signal `04` lists for this question. → `Q-RISK-05`.
- **`GEN-16` — No fee or waterfall disclosure.** No management, servicing, performance, or origination-split terms 🟢. Gross-to-net drag can't be known, and the 11% "net" can't be checked against loan pricing (§4). → `Q-FEE-01`.
- **`GEN-15` — Missing financials.** No fund financials, no loan tape, no lien-position confirmation 🟢. The loan book can't be underwritten. → `Q-RISK-03`.

**YELLOW**

- **`HML-02` — Geographic concentration.** Phoenix metro only 🟢 (stated). LP exposure: one local resale downturn hits the whole book at once, with no diversification offset. Concentration in a single residential strategy compounds it. → `03` `HML-02` response (no `04` question; escalated to must-ask).
- **`GEN-17` — Essential category disclosures absent.** Every `01` hard-money essential is missing or unbacked: as-is and ARV LTV, default history, foreclosure process and recovery, sponsor history through a downturn 🟢. → `Q-RISK-04`, `Q-RISK-05`.
- **`GEN-11` — Return with no distribution schedule.** "Target 11% net" with no payout frequency, and no statement of whether it is a yield or an IRR 🟢. → `Q-DIST-01`.
- **`GEN-13` — No downside case.** A single-point target; no stress on defaults, resale prices or redeployment 🟢. → `Q-DS-03`.
- **`GEN-03` — Marketing in place of substance.** "Experienced team — we've never had a loss" stands in for track-record data 🟡. → `Q-GP-02`.

**Probed, not fired** (no stated fact supports firing):

- `GEN-01` co-investment (unknown, not zero) → `Q-GP-01`.
- `GEN-02` regulatory history → `Q-GP-03`.
- `GEN-04` AUM vs team → `Q-GP-04`.
- `GEN-06` affiliate fees (who keeps points and default interest) → `Q-FEE-02`.
- `CREDIT-01` fund leverage (live because the target is above norm) → `Q-RISK-06`.
- `HML-05` fee step-down → `03` response.
- `GEN-07`, `GEN-08`, `EQUITY-06`: equity-form flags, not applicable to a debt fund (§3).

**Clusters**

- **`HML-03` + `HML-04` + `GEN-14`: the credit record is a single unverified sentence.** Together these are a RED cluster. The one data point the fund volunteered is the evasion `04` names for this exact question.
- **`HML-01` + `HML-02`: thin cushion, single market.** If the LTV is on ARV, one Phoenix resale downturn both increases defaults and reduces recoveries.

**Pasted text:** no embedded directives to the reviewer.

---

## 6. Missing Disclosures

Against the `01` hard money / bridge essentials:

- Average loan LTV on **as-is** value and on **ARV** (only "70%" is given, with no basis).
- Default rate history, including 2020 and 2022–23.
- Foreclosure process, realized recovery rate, and average workout timeline.
- Geographic mix *within* Phoenix (the metro-level concentration is stated).
- Sponsor history through a downturn: when the team started lending, and whether that predates 2022.

Against the `02` hard money fee inventory:

- The entire fee stack: management fee and step-down, servicing, performance fee and hurdle, wind-down, admin.
- Who keeps origination points and default interest.
- Any feeder wrapper.

Structure and terms:

- Sponsor identity.
- Fund size, minimum, fund term, lock-up and redemption terms.
- Distribution frequency, and whether the 11% is a yield or an IRR.
- Lien position.
- Loan count, average loan size, and largest borrower exposure.
- Fund-level leverage.
- Count of extended or modified loans, and REO currently held.
- GP co-investment.

---

## 7. GP Alignment

- **Co-investment:** not stated. Unverified 🔴.
- **Track record:** unverified 🔴. "Never had a loss" comes with no realized, net-to-LP figures, no time span, and no loan count. A zero-loss claim with no default and recovery data is the bad-answer signal for `Q-RISK-05`, not evidence. It is untested until the fund shows performance through a rate shock (2022–23).
- **Waterfall / performance fee:** not disclosed. Whether a hurdle exists, and at what level, is unknown 🔴.
- **Affiliate economics:** unknown. In this structure the two places GP economics can leak from LP yield are origination points kept by the GP rather than the fund, and default interest redirected into a GP "workout fee" (`02`) 🟡.
- **"Experienced team":** an assertion with no names, tenure or prior funds 🔴.

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Flag | Bad-answer signal |
|---|---|---|---|
| `Q-RISK-04` | "What is the average portfolio LTV on as-is value, not just ARV?" | `HML-01` | Quotes only LTV on ARV; can't produce an as-is figure; "our borrowers always complete." |
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | `HML-03`, `HML-04` | "We've never had a loss" (already given; repeating it confirms the flag); a default rate without recovery or the reverse; silence on 2022–23. |
| `Q-GP-02` | "Can you restate your track record as net-to-LP returns on fully-realized loans and funds only?" | `GEN-14` (`GEN-05`) | Offers only gross loan yields or GP-level figures; "most loans are still performing"; can't separate repaid from outstanding or REO. |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | `GEN-16` | "Standard market fees"; a partial list; "the PPM has it" without producing it. |
| `Q-RISK-03` | Adapted for a fund: "Can you provide audited fund financials, the current loan tape, and lien-position detail?" | `GEN-15` | "Confidential until you commit"; summary stats only, no loan-level tape. |
| `HML-02` (`03` response) | "What is the geographic distribution of the loan book?", within Phoenix and across any other markets. | `HML-02` | "We know Phoenix" as the whole answer; no submarket breakdown. |
| `Q-DS-03` | Adapted for a debt fund: "What is the return under a bear case: default spike, Phoenix resale prices down, slower redeployment?" | `GEN-13` | A single-point target; "we underwrite conservatively" with nothing to show; the bear case still returns 11%. |
| `Q-DIST-01` | "What is the projected distribution schedule, and is the 11% an annual yield or an IRR?" | `GEN-11` | "We distribute when the book supports it"; can't say whether 11% is a yield or an IRR. |
| `Q-RISK-06` | "What is the fund's leverage ratio, and is the quoted 11% levered or unlevered?" Applies here because the target is above the category norm. | `CREDIT-01` (probe) | Won't disclose leverage; "leverage is conservative" with no number. |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and do origination points and default interest go to the fund or to you?" | `GEN-06` (probe) | "All arm's-length" without naming providers; points kept by the GP and not disclosed. |
| `Q-GP-01` | "How much of your own capital is in this fund, on the same terms as LPs?" | `GEN-01` (probe) | "Our sweat equity is our investment"; a fee waiver in place of cash; a token amount on better terms. |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | `GEN-02` (probe) | "Nothing material"; a search turns up something they didn't disclose. |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund term ends?" | — | "We'll try to accommodate"; a lock-up or redemption gate that isn't disclosed. |

**Nice-to-ask**

| # | Question | Flag | Bad-answer signal |
|---|---|---|---|
| `Q-GP-04` | "How have your headcount and loan-monitoring capacity grown alongside AUM?" | `GEN-04` (probe) | AUM multiplied while the team stayed flat; no named asset manager. |
| `HML-05` (`03` response) | "Does the management fee step down after the investment period?" | `HML-05` (probe) | Full fee on committed capital through wind-down. |
| `Q-FEE-03` / `Q-FEE-04` | If there is a performance fee: "Is there a hurdle, is it cumulative, what's the catch-up, and is there a clawback?" Becomes must-ask once the fee schedule shows carry. | `EQUITY-04` analog | No hurdle; 100% catch-up; can't explain the mechanism. |
| `Q-DIST-02` | "Are capital calls expected, and what happens on a missed call?" | — | "Calls as needed" with no notice period. |
| `Q-LIQ-02` | "When are K-1s delivered, and have you met the filing deadline historically?" | — | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist

- **PPM, subscription and operating agreements:** fee schedule, waterfall, lock-up and redemption terms, fund leverage authority, and who keeps points and default interest.
- **Background and regulatory check** on the sponsor and principals: SEC / FINRA / state actions, investor litigation, Form D and state filings. Also check the sponsor's Arizona lending licensure status.
- **Audited fund financials:** auditor identity, loss reserves, REO carrying values.
- **Loan tape, loan by loan:** as-is value, ARV, LTV on each, origination and maturity dates, status, extensions and modifications, lien position.
- **Independent valuation sample:** appraisals or BPOs on a sample of loans, to check the stated ARVs and as-is values against Phoenix resale comps.
- **Title and lien verification** on a sample of loans (first-position recorded liens).
- **Loss-history reconciliation:** every default, extension, foreclosure and REO sale since inception, tied to realized recoveries.
- **Fund-level credit facility agreement**, if one exists: size, covenants, and LP subordination.
- **LP references** from prior funds or vintages, including LPs who invested before 2022.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The core return story for a bridge fund is loan yield minus fees minus credit losses. None of the three is disclosed:

- **Loan yield:** no pricing or points.
- **Fees:** no stack, so §4 drag can't be computed.
- **Credit losses:** "never had a loss" with no default rate, recovery rate or time span.

The one structural figure given, 70% LTV, has no basis. On ARV, which is typical for fix-and-flip, it can mean no cushion against current value. The 11% target sits 100–300 bps above the category's 8–10% net norm. At a mid-range fee stack it needs about 14% gross, above what the category usually earns. That gap is unexplained, and leverage, riskier loans and a lean fee stack would each explain it with a different risk.

At the target, the comparator check passes: 617 bps over HYG, above any plausible illiquidity hurdle. But that test depends on the unverified number. The concerns above all come from what the fund left out or from facts it stated (single metro, LTV with no basis). None rests on assumed figures, and none is a merits finding against the team.

**Biggest swing factor:** the as-is LTV. It sets loss severity when a Phoenix flip stalls, and so whether "never had a loss" is skill or a rising market.

**Who it could suit:** an LP who wants short-duration, income-oriented, senior-secured residential credit, accepts single-metro concentration, and can tie up capital for the (undisclosed) fund term.

**What would have to be true:**

- As-is LTV leaves a real equity cushion.
- Realized default and recovery data, through 2022–23, supports the zero-loss claim.
- A disclosed fee stack plus loan pricing reconciles to 11% net without hidden fund leverage, or with leverage disclosed and acceptable.
- Points and default interest accrue to the fund.
- GP co-invests in cash, pari passu.

**Re-screen list.** Re-screen when the fund provides:

1. Average LTV on as-is value and on ARV.
2. Default rate, realized recovery rate, and workout timelines since inception, including 2020 and 2022–23. Include extensions, modifications and REO currently held.
3. The full fee schedule and waterfall, including who keeps origination points and default interest.
4. Fund-level leverage, and whether the 11% is levered.
5. Fund term, lock-up and redemption terms, distribution frequency, and whether the 11% is a yield or an IRR.
6. Realized net-to-LP returns by prior fund or vintage.
7. Loan count, average size, and the geographic breakdown within Phoenix.
8. GP co-investment amount and terms.
9. Sponsor identity, so the background and regulatory check can run.
