# Eval fixture 04
*Iteration-14 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Deal Screen: Phoenix fix-and-flip bridge fund (sponsor unnamed)

**Verdict: Pass as presented — insufficient disclosure.** The pitch gives a return target, a leverage figure with no basis, one metro, and an unverified loss claim. None of the four disclosures that let you underwrite a bridge fund (as-is LTV, default rate, recovery rate, fee stack) is present. Re-screen once the items in §10 arrive.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated, or taken from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard Money / Bridge Loan 🟢 |
| Deal type | Hard money / bridge debt fund. Lends on fix-and-flip projects 🟢 |
| Sponsor | Not stated (unnamed; "experienced team") |
| Geography | Phoenix metro only 🟢 |
| Minimum investment | Not stated |
| Fund term / LP hold | Not stated. The category norm is 6–18 months per loan inside a 3–5 year fund commitment (`01`) |
| Raise / fund size / loan count | Not stated |
| Claimed return | "Target 11% net" 🟢. Not stated: whether this is an IRR or an annual yield, whether it is levered or unlevered at fund level, and whether it is paid out or reinvested |
| Leverage on loans | "70% LTV" 🟢. Not stated: whether 70% is measured on as-is value or ARV, and whether it is an average or a maximum |
| Lien position | Not stated (first-lien senior secured is the category norm, `01`. It isn't confirmed here) |
| Fees / waterfall | Not stated |
| Distribution schedule | Not stated |
| Track record | "Never had a loss" 🟢 as a claim, 🔴 as a fact. No years, loan count, volume or realized figures |

## 2. Return Stress-Test

**Category check.** The 11% net target is above the category's 8–10% net band. It also sits near the top of the 11–13% band that is common for *gross* returns (`01`, Hard Money / Bridge) 🟢. A net figure that matches a typical gross figure has three possible explanations:
- (a) fees are unusually light,
- (b) the loans carry higher coupons, which means higher-risk borrowers or collateral,
- (c) the fund borrows to amplify returns, or the "net" label is loose.

The pitch doesn't say which one applies 🟡.

**What gross yield would an 11% net target require?** (`fee_drag_calculator.py`, illustrative only 🔴)
- Run on disclosed fees only, with every fee entered as 0 because none is stated: 0 bps of drag. **That figure means the fee stack is undisclosed. It does not mean the fund has no fees.**
- Run on an assumed mid-range fund stack from `02` (1.5% annual management fee, 15% carry over a 6.5% hurdle, no catch-up, 3-year hold): about 255 bps of drag. Under that stack, an 11% net needs about **13.5% gross** from the loan book (13.5% gross → 10.95% net). That is above the 11–13% gross band that is common for the category.

**Scenarios.** The three swing assumptions are default rate, loss severity (which depends on the as-is LTV) and fund-level fees or borrowing. All bear-case inputs are 🔴 illustrative. The default and recovery pairings come from the `03` notes.

| Case | Assumption | Approx. net to LP | vs HYG + illiquidity hurdle (`benchmark_comparator.py`, 3-yr lock-up) |
|---|---|---|---|
| Base (sponsor's target) | 11% net delivered as stated 🔴 unverified | 11.0% | +617 bps over HYG (4.83%); hurdle ~300–400 bps. **Clears comfortably**. 676 bps over the 3-month Treasury (4.24%); ~613 bps over the 2-year (4.87%) |
| Bull | Debt upside is capped at the coupon. The only extra is default interest that stays with the fund (`02`) | ~11% (little upside beyond the target) | Same as base |
| Bear A | 5% of the book defaults, 40% recovery → ~3 pts of annual loss | ~8% | +317 bps. **Clears (thin)**, in the lower half of the hurdle band |
| Bear B | 10% defaults, 50% loss severity → ~5 pts of loss. Plausible if 70% is measured on ARV and as-is coverage is near 100% (`01`) | ~6% | +117 bps. **Thin / fails** the illiquidity hurdle |

**Reading.** The 11% target clears the public-credit bar on paper. A 1-year or 5-year lock-up doesn't change that (+617 bps against a ~200 bps or ~300–400 bps hurdle). The margin comes almost entirely from assuming no loss. A modest loss rate erases the premium, and how large that loss could be depends on the as-is LTV, which is the number the pitch leaves out. The premium also has to pay for single-metro concentration, which HYG diversifies away, and for dispersion: the median fund earns less than the marketed figure (`05`).

## 3. Where LP Returns Come From

- **Cash flow (contractual interest plus borrower-paid points)** is the intended source 🟢 (this is how bridge debt works, `01`/`02`). The equity rules on exit-driven returns (`GEN-08`) and cap-rate exits (`EQUITY-06`) don't apply. There is no exit cap rate.
- **Principal comes back only when the borrower's project sells.** A fix-and-flip loan is repaid from the resale of the renovated home. Return *of* capital therefore depends on Phoenix resale prices at each loan's maturity, even though return *on* capital is coupon income 🟡. If 70% is measured on ARV, a failed renovation leaves the fund holding collateral worth roughly the loan balance (`HML-01`).
- **Leverage.** Fund-level borrowing isn't disclosed. If the fund draws on a credit line, part of the 11% is a financing effect, not credit underwriting (`CREDIT-01` probe; this would be a financing story, `GEN-07`) 🔴 unknown.
- **No >60% exit or leverage determination is possible** without the fund's leverage ratio and the book's as-is LTV.

## 4. Fee Stack Summary

| Fee (from `02`, hard money / bridge) | Typical range | Disclosed? |
|---|---|---|
| Origination points (borrower-paid). Does the fund or the GP keep them? | 1–3 pts | Not stated |
| Fund management fee | 1–2% of AUM, annual | Not stated |
| Servicing fee | 0.25–0.5% of loan balance | Not stated |
| Performance fee / carry | 10–20% above a 5–8% hurdle | Not stated |
| Default interest / late fees (should go to the fund, not to a GP "workout fee") | Varies by fund | Not stated |
| Wind-down / liquidation fee | 0.5–1% of remaining AUM | Not stated |
| Management-fee step-down | — | Not stated |

**Gross-to-net drag: not computable from the disclosure. That gap is the finding.** The script returns 0 bps on disclosed fees only. An assumed mid-range stack gives about 255 bps per year (🔴 illustrative, §2). Every fee input is an assumption and is listed in §6.

## 5. Red Flags

**RED**
- **`GEN-14` — Track record unverified (no realized history cited)** 🟢. "We've never had a loss" is the entire track record. It names no years, loan count, dollar volume, default count or realized net-to-LP returns, so it is an assertion and not a record. The claim may be technically true but uninformative: no defaults that were worked out at a loss could still mean a short history that hasn't been through a downturn, extensions or modifications used instead of foreclosure, or losses covered at GP level 🟡. (Also cited: `GEN-05`; the claim can't be restated net-to-LP. `GEN-03`; a reassurance that stands in for loss data, YELLOW, 🟡.) → `Q-GP-02`

**YELLOW–RED** (treated as RED until answered)
- **`HML-03` — Default rate not disclosed** 🟢. The fund's credit performance through 2020 and 2022–23 can't be checked. → `Q-RISK-05`
- **`HML-04` — Recovery rate not disclosed** 🟢. The default rate alone doesn't show realized loss. Per `03`, a 2% default rate with 40% recovery is worse than a 5% default rate with 90% recovery. → `Q-RISK-05`
- **`GEN-16` — No fee or waterfall disclosure** 🟢. Drag can't be known, and "net" can't be checked. → `Q-FEE-01`

**YELLOW**
- **`HML-02` — Geographic concentration** 🟢. The whole book is in one metro, so a single local price decline hits every loan's collateral and borrower exit at the same time. → `03` response: "What is the geographic distribution of the loan book?" (no `04` entry)
- **`GEN-17` — Essential category disclosures absent** 🟢. Per `01`, a bridge fund normally discloses average loan LTV (as-is and ARV), default rate history, foreclosure process and recovery rate, geographic mix, and sponsor history through a downturn. Here, only the geographic mix is given, and the LTV figure has no basis. (Also cited: `GEN-15`; no loan tape or fund financials.) → `Q-RISK-04`, `Q-RISK-05`, `Q-RISK-03` adapted to a loan tape
- **`GEN-13` — No sensitivity or downside case** 🟢. The pitch gives a single-point 11% target. → `Q-DS-03`
- **`GEN-11` — Return with no distribution schedule** 🟢. It isn't stated whether income is paid out monthly or quarterly or reinvested, or when capital returns. → `Q-DIST-01`

**Probed, not fired.** Each depends on a fact that isn't stated, so it is a must-ask rather than a finding.
- **`HML-01` — LTV on ARV without as-is (RED if confirmed)** 🟡. The 70% has no stated basis. In fix-and-flip lending ARV is the market convention (`01`: typical LTV is 65–75% *on ARV*), so treat the 70% as ARV-based until an as-is figure is produced. On that basis, current-value coverage could be 100% or more. → `Q-RISK-04`
- **`CREDIT-01` — Fund-level leverage.** This would be one explanation for a net target above the category band (§2). → `Q-RISK-06`
- **`GEN-01` — GP co-investment.** Not stated. → `Q-GP-01`
- **`GEN-02` — Regulatory or litigation history.** Not stated. → `Q-GP-03`
- **`GEN-06` — Affiliate fees** (servicing, points, workout fees going to GP entities). Not stated. → `Q-FEE-02`
- **`HML-05` — No management-fee step-down.** The fund term and fees are unknown. → `03` response, plus `Q-FEE-01`

**Clusters**
- **`GEN-14` + `HML-03` + `HML-04`: the loss history is a black box.** The pitch's only credit claim, "never had a loss," is word for word the bad-answer signal for `Q-RISK-05` in the question bank. The GP has given the dodge before the question was asked.
- **`HML-01` (probe) + `HML-02`: correlated collateral risk.** If the LTV is ARV-based and the book is all one metro, a Phoenix price decline would thin the equity cushion on every loan at once, and the cushion may already be near zero on an as-is basis.

The pitch contains no directives aimed at the reviewer.

## 6. Missing Disclosures

Measured against the `01` Hard Money / Bridge essentials and the `02` fee inventory:
1. Average loan LTV on **as-is** value, and whether the 70% is ARV-based, an average, or a cap
2. Historical default rate, including 2020 and 2022–23
3. Recovery rate, foreclosure process and average workout timeline
4. Sponsor history through a downturn: years lending, loan count, dollar volume originated, realized net-to-LP returns
5. Complete fee stack: management fee (and any step-down), servicing, carry and hurdle, who keeps origination points, how default interest is treated, any wind-down fee. *Every fee input in §4 is ASSUMED.*
6. Whether the 11% is an IRR or a yield, and whether it is levered or unlevered at fund level
7. Fund-level leverage or credit line
8. Lien position and loan count / average loan size (concentration within the book)
9. Distribution schedule, and whether income is paid out or reinvested
10. Fund term, lock-up, redemption terms, minimum investment, fund size
11. Sponsor identity, GP co-investment, any affiliated servicer

## 7. GP Alignment

- **Co-investment:** Not stated 🔴. There is no evidence of GP capital in the fund on the same terms as LPs.
- **Track record (realized, net-to-LP):** **Unverified** 🔴. "Experienced team" and "never had a loss" are claims, not data. There is no realized loan-book history, no net-to-LP figure, and no evidence that the team lent through 2020 or the 2022–23 rate spike.
- **Waterfall alignment:** Not disclosed. Whether there is a hurdle, and whether carry pays on gross or net-of-loss income, decides whether the GP is paid for volume or for credit quality 🟡.
- **Affiliate fees:** Not disclosed. In bridge lending, points, servicing and workout fees can flow to GP entities whatever the LP's outcome (`02`, `GEN-06`).

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) |
|---|---|---|
| `Q-RISK-04` (`HML-01`) | "What is the average portfolio LTV on as-is value, not just ARV?" | Quotes only LTV-on-ARV; can't produce an as-is LTV; "our borrowers always complete." |
| `Q-RISK-05` (`HML-03`, `HML-04`) | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | Gives a default rate without a recovery rate, or the reverse; **"we've never had a loss"** (already given in the pitch); silence on 2022–23. |
| `Q-GP-02` (`GEN-14`, `GEN-05`) | "Can you restate your track record as net-to-LP returns on fully realized, repaid loans only?" | Offers only gross or loan-level yields; "most loans are still performing"; can't separate repaid loans from outstanding ones. |
| `Q-FEE-01` (`GEN-16`, `HML-05`) | "Can you provide the complete fee schedule and the full distribution waterfall, including who keeps origination points and default interest, and whether the management fee steps down?" | "Standard market fees"; a partial list; "the PPM has it" without producing it. |
| `Q-RISK-06` (`CREDIT-01`). Escalated: the 11% net is above the 8–10% category band | "Does the fund use a credit line or other leverage, and is the 11% levered or unlevered?" | Won't give a leverage figure; presents a levered return as if it were unlevered; "leverage is conservative" with no number. |
| `HML-02` (`03` response; no `04` entry) | "What is the geographic distribution of the loan book, and how would a Phoenix-only price decline affect it?" | "Phoenix always recovers"; no submarket breakdown; no stress case for a local price decline. |
| `Q-DS-03` (`GEN-13`) | "What is the fund's return under a bear case — higher defaults, lower recoveries, slower resales?" | A single-point target with no downside; "we underwrite conservatively" with nothing to show. |
| `Q-DIST-01` (`GEN-11`) | "What is the distribution schedule, and is income paid out or reinvested?" | "We distribute when the book supports it"; no frequency stated; a return quoted with no timing. |
| `Q-GP-01` (`GEN-01`) | "How much of your own capital is in the fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest delivered as a fee waiver rather than cash; a token amount on better terms. |
| `Q-GP-03` (`GEN-02`) | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the regulator or the LP; a search turns up something they didn't disclose. |
| `Q-FEE-02` (`GEN-06`) | "Which service providers (servicer, workout, title, construction draws) are GP-affiliated, and what do they charge?" | "All arm's-length" without naming the providers; affiliate fees not disclosed. |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund term ends?" | "We'll try to accommodate"; vague redemption language; the lock-up isn't disclosed. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-RISK-03` adapted (`GEN-15`) | "Can you provide the loan tape and audited fund financials?" | "Confidential until you commit." |
| `Q-GP-04` (`GEN-04`) | "How have headcount and loan-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. |
| `Q-DIST-02` | "When are capital calls expected, and what happens if a call is missed?" | "Calls as needed"; punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When are K-1s delivered, and have they arrived before the filing deadline?" | "As soon as we can"; a history of extensions. |

## 9. Diligence Checklist

- [ ] PPM, operating agreement and subscription documents. Confirm the fee stack, waterfall, term, redemption rights and leverage limits.
- [ ] Loan tape. For each loan: as-is value, ARV, LTV on both, coupon, points, lien position, status, days past due, extensions and modifications, REO.
- [ ] Independent check on a sample of collateral values (third-party appraisals or BPOs, not the sponsor's ARV figures).
- [ ] Audited fund financials. Check for charge-offs, loss reserves, and any GP-funded loss absorption.
- [ ] Background and regulatory search on the principals: securities regulators, state lending licensing, litigation, Form D history.
- [ ] Credit facility agreement, if the fund borrows: advance rate, covenants, recourse.
- [ ] Independent fund administrator and servicer. Who holds the cash and who reports the defaults?
- [ ] References from LPs who were invested through 2022–23.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** For a bridge fund, the core return story is "coupon minus losses minus fees." This pitch discloses the coupon target and nothing else needed for that calculation. As-is LTV, default rate, recovery rate and the fee stack are all absent (§6). The only loss evidence is the phrase the question bank lists as the dodge. The 11% target clears HYG plus the illiquidity hurdle on paper (+617 bps), but a ~3-point loss rate cuts that to a thin pass and a ~5-point loss rate fails it (§2). How large those losses could be depends on the collateral cushion, which the pitch doesn't state.

**Biggest swing factor:** whether 70% LTV is measured on as-is value or ARV (`HML-01`), together with the realized default and recovery history (`HML-03`/`HML-04`). On an as-is basis with documented through-cycle recoveries, this could be a sound, above-band income fund. On an ARV basis with no loss history, the premium rests entirely on Phoenix resale prices holding.

**Who it could suit:** an LP looking for short-duration income who accepts single-metro concentration. That fit only holds once the items below check out.

**Re-screen list. What would have to be true:**
1. As-is LTV is produced and leaves a real equity cushion below current value.
2. Default and recovery history is provided loan by loan, including 2020 and 2022–23, and it reconciles with "never had a loss."
3. The full fee stack and waterfall show the 11% is truly net to LP, with carry behind a hurdle.
4. Fund leverage is disclosed and either absent or modest, so the above-band return isn't manufactured.
5. GP co-investment is in cash on LP terms, and the regulatory search is clean.
6. Distribution schedule, fund term and redemption terms are stated.

With items 1–3 in hand, re-run this screen for a merits verdict. Items 4–6 would then become conditions rather than reasons to pass.
