# Eval fixture 04
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pass as presented — insufficient disclosure.** A single-metro fix-and-flip bridge fund pitching an above-category 11% net, with no as-is LTV, no default or recovery history, no fees and no track record. The only credit claim is "we've never had a loss," and that claim is itself a bad-answer signal.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard Money / Bridge Loan 🟢 |
| Deal type | Hard money / bridge debt fund (fix-and-flip lending) 🟢 |
| Sponsor | Not stated (unnamed; "experienced team") |
| Geography | Phoenix metro only 🟢 |
| Minimum investment | Not stated |
| Hold / fund term | Not stated (loan duration also not stated; category norm is 6–18 months per loan inside a 3–5 year fund, per `01`) |
| Raise / fund size | Not stated |
| Claimed return | 11% net target 🟢 (a target, not a realized figure) |
| Leverage claim | "70% LTV." Basis (as-is vs ARV), and whether it's a maximum or a portfolio average, not stated |
| Lien position | Not stated (the category is senior secured, per `01`; this fund doesn't say) |
| Distribution frequency / reinvestment | Not stated |
| Fees / performance fee | Not stated |
| Fund-level leverage | Not stated |
| Loan count / average loan size | Not stated |
| Track record | "We've never had a loss." No figures, no period, no loan count 🟢 |

Eleven of fourteen fields are Not stated. These gaps feed §6.

---

## 2. Return Stress-Test

**Category baseline (`01`):** hard money / bridge nets the LP **8–10%**, with 11–13% gross before fees common. The 11% net target is **above the top of the category's net range** 🟢. In a debt fund, an above-norm yield means higher-risk loans, thinner fees, fund leverage or a generous definition of "net." It isn't free alpha 🟡.

**Comparator (`05`, via `scripts/benchmark_comparator.py`, hard-money → HYG):** HYG 4.83% 10yr trailing; Treasury 3mo 4.24% / 2yr 4.87%. The lock-up isn't disclosed, so the runs use 1, 3 and 5 years 🔴 (the 3–5 year band is the category fund term from `01`).

| Scenario | Swing assumptions | LP net | Premium over HYG | Illiquidity hurdle (3–5 yr lock-up) | Read |
|---|---|---|---|---|---|
| **Bull: as pitched** | The 11% is truly net of all fees; zero credit losses continue | 11.0% 🟢 (claimed) | ≈617 bps | ~300–400 bps | **Clears comfortably.** 676 bps over the 3mo bill and ≈613 bps over the 2yr. Same result at a 1-yr lock-up (~200 bps hurdle) |
| **Base: loss-adjusted** | ~6% of the book defaults per year at ~60% recovery (low end of the 60–80% senior-secured recovery range in `01`), so ≈240 bps/yr realized loss | ≈8.6% 🔴 | ≈377 bps | ~300–400 bps | **Clears (thin).** Lower half of the hurdle band |
| **Bear: Phoenix resale market stalls** | Flips don't sell, borrowers can't repay at maturity, defaults cluster: ~9%/yr at ~60% recovery, so ≈360 bps/yr loss; extensions slow capital return | ≈7.4% 🔴 | ≈257 bps | ~300–400 bps | **Thin / fails.** Below the illiquidity hurdle; only ≈253 bps over the 2yr Treasury |
| **Severe: single-metro correction with ARV-based collateral** | ~20% of the book defaults; as-is value was already near the loan amount (see HML-01), so ≈800 bps loss | ≈3.0% 🔴 | ≈−183 bps | ~300–400 bps | **Fails outright.** Trails both HYG and the 3mo Treasury |

**The three swing assumptions** are (1) the realized **default rate**, (2) **loss severity**, which depends on the **as-is LTV**, and (3) whether the 11% is truly **net of every fee layer**. The deal discloses none of the three.

**Break-even read** 🟡: if the 11% is genuinely net, the fund can absorb about **217–317 bps/yr of realized credit loss** before it drops below the 3–5 year hurdle band (net ≈7.8–8.8%). Whether it stays inside that cushion depends on default history × recovery. That is exactly the data "we've never had a loss" stands in for.

The scenario loss rates are assumed 🔴 and illustrate sensitivity only. The verdict doesn't rest on them.

---

## 3. Where LP Returns Come From

- **Source of return** 🟢 (category structure, `02`): borrower interest, plus borrower-paid origination points (1–3 points typical), plus late fees and default interest. All of it is contractual income. There's no exit cap and no terminal value at the fund level, so `GEN-08` (exit-dependent IRR) and `EQUITY-06` don't apply as written.
- **Where the exit risk actually sits** 🟡: one level down. A fix-and-flip loan is repaid out of the **borrower's resale** of the renovated house. The fund's principal recovery depends on the Phoenix-metro resale market and on the after-repair value being realized. If ARV isn't achieved, repayment comes from foreclosure on an as-is (or half-renovated) house. That's why the as-is LTV (`HML-01`) is the load-bearing number.
- **Leverage** 🔴: fund-level leverage isn't disclosed. If a credit line sits under the LP equity, part of the above-norm 11% is a leverage return on a levered loan book. That would make it a financing story, not a lending story (`GEN-07` family). Not fired: the leverage is unknown, not shown. Routed to a question in §8.
- **Why 11% when the category nets 8–10%** 🟡: the illustrative fee runs in §4 show that with category-typical fees, an 11% net needs ≈13% gross, the very top of `01`'s 11–13% gross range, and more if there's a performance fee. One of four things has to be true: riskier loans or higher real LTVs, below-market fees, fund leverage, or a non-standard "net." Each one changes the risk profile.

**Rule 3/4 test:** no >60% exit-driven return is shown at the fund level (`GEN-08` not fired). Leverage dependence can't be assessed (`GEN-07` not fired; probe in §8).

---

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from disclosure. Zero fee lines are disclosed** 🟢. That gap is the finding (`GEN-16`).

`scripts/fee_drag_calculator.py`, run with every undisclosed fee passed as `0` (gross 11%, 3-yr ASSUMED hold): **0 bps drag**. That isn't a result. It's what a blank fee schedule computes to.

What `02` says a hard money / bridge fund normally carries, all absent here:

| Fee (per `02`) | Typical range | Disclosed? |
|---|---|---|
| Origination points (borrower-paid, flows to fund yield) | 1–3 points | No. Also unknown whether points go to the fund or to the GP |
| Fund management fee | 1–2% of AUM, annual | No |
| Servicing fee | 0.25–0.5% of loan balance, annual | No |
| Performance fee / carry | 10–20% above a 5–8% hurdle | No. A no-hurdle promote would be aggressive |
| Late fees / default interest | Should accrue to the fund, not the GP | No. Verify it isn't siphoned into a GP "workout fee" |
| Wind-down / liquidation fee | 0.5–1% of remaining AUM | No |
| Admin / IR / K-1 | 0.1–0.5% or a fixed $/LP | No |

**Illustrative drag at category-typical fees** 🔴 (ASSUMED inputs, for sizing only):
- 13% gross, 1.5% fund management fee, 0.375% servicing, no performance fee, 3-yr hold → **≈188 bps/yr drag**, 11.12% net.
- Same, plus a 15% performance fee over a 6.5% hurdle → **≈285 bps/yr drag**, 10.15% net.

So a typical HML fee load costs roughly **190–285 bps/yr**. "11% net" either already reflects that (implying ~13–14% gross lending) or it doesn't. The deal has to say which.

---

## 5. Red Flags

**RED**

- **HML-01 — LTV quoted without an as-is value** (RED) 🟢/🟡. The 70% has no stated basis, and no as-is LTV is given 🟢. At 70%, it sits squarely in `01`'s *ARV-based* typical band (65–75% on ARV) for fix-and-flip 🟡. On ARV, 70% can be 100%+ of the house's current value, which leaves no equity cushion if the renovation stalls or the resale comes in light. LP exposure: loss severity on every default. Clears if the GP confirms 70% is an as-is portfolio average. → `Q-RISK-04`.
- **HML-03 — Default rate not disclosed** (YELLOW–RED, treat as RED until answered) 🟢. "Never had a loss" isn't a default rate. It doesn't say how many loans went late, were extended, modified or foreclosed. LP exposure: the fund's real credit performance through 2020 and 2022–23 is invisible. → `Q-RISK-05`.
- **HML-04 — Recovery rate not disclosed** (YELLOW–RED, treat as RED until answered) 🟢. "No loss" may mean full recovery, or it may mean defaulted loans sit as foreclosed property carried at book value, or were extended rather than written down 🟡. A lender can avoid booking a loss without having recovered the capital. LP exposure: realized loss is unknowable without recovery plus workout timeline. → `Q-RISK-05`.
- **GEN-14 — No realized track record cited** (RED) 🟢. There are no exited-loan figures, no net-to-LP returns, no loan count and no time period. "Experienced team" is asserted, not evidenced. Per the skepticism contract, no realized record means no track record. (`GEN-05` isn't fired: no IRR of any kind was cited to diverge. It's probed through the same question.) → `Q-GP-02`.

**YELLOW–RED**

- **GEN-16 — No fee or waterfall disclosure** (YELLOW–RED) 🟢. There's no fee line, no performance fee and no hurdle, so gross-to-net drag is unknowable (§4) and the "net" in "11% net" can't be checked. (`HML-05`, management-fee step-down, can't be assessed and is subsumed here; the fund term isn't stated either.) → `Q-FEE-01`.

**YELLOW**

- **HML-02 — Geographic concentration** (YELLOW) 🟢. The whole book is in one metro. Every borrower's repayment depends on the same local resale market, so defaults will be correlated, not independent: a Phoenix-specific slowdown hits the whole book at once, with no diversification offset. → `03` response (no `04` question carries this ID).
- **GEN-17 — Essential category disclosures absent** (YELLOW) 🟢. Of `01`'s five essential HML disclosures (as-is and ARV LTV, default history, foreclosure process and recovery, geographic mix, sponsor history through a downturn), only geographic mix is given, and it's concentrated. (The loan tape is the debt-fund analog of `GEN-15` missing financials, subsumed here.) → `Q-RISK-04`, `Q-RISK-05`, `Q-RISK-03`.
- **GEN-11 — No distribution schedule** (YELLOW) 🟢. An 11% target with no statement of whether it's paid monthly or quarterly, or accrued and reinvested. A reinvested "11%" isn't cash in hand, and capital-return mechanics at fund wind-down are unknown. → `Q-DIST-01`.
- **GEN-13 — No sensitivity or downside case** (YELLOW) 🟢. A single-point target with no stress scenario. Paired with HML-02, a single-metro book with a single-point pro forma is the sharper version of both flags. → `Q-DS-03`.
- **GEN-03 — Marketing-substance gap** (YELLOW) 🟡. The pitch is four claims and no data. "Never had a loss" is a testimonial-style absolute standing in for default and recovery data. → `Q-GP-02`, `Q-RISK-05`.

**Cluster:** HML-01 + HML-03 + HML-04 is the debt-fund credit cluster. As-is cushion, default frequency and recovery are the three inputs to realized loss, and all three are missing. Together with HML-02, this is a fund whose entire risk case is "trust us," concentrated in one market. Per `03`, a cluster of YELLOWs is a RED; here the cluster already contains REDs.

**Not fired, probed instead:** `GEN-01` (co-invest unknown, not shown to be zero) → `Q-GP-01`; `GEN-02` → `Q-GP-03`; `GEN-06` (affiliate servicing or workout fees unknown) → `Q-FEE-02`; `GEN-07` (fund leverage unknown) → `Q-RISK-06`. The equity-only flags (`EQUITY-01`–`07`, `GEN-08`–`GEN-10`) don't apply to a lending fund at the LP level.

---

## 6. Missing Disclosures

Measured against `01` (Hard Money essential disclosures) and `02` (Hard money / bridge fee inventory):

**Essential HML disclosures (`01`):**
1. Average portfolio LTV on **as-is** value, plus ARV LTV, and whether 70% is a cap or an average.
2. Historical **default rate**, including through 2020 and 2022–23.
3. **Foreclosure process and recovery rate**, with average workout timeline.
4. **Sponsor history through a downturn.** How long the team has lent, and through which cycles.
5. Geographic mix beyond "Phoenix metro": submarket split, and how concentrated the book is in one borrower or one builder.

**Fee and structure (`02`):**
6. Fund management fee, servicing fee, performance fee and hurdle, admin fee, wind-down fee.
7. Who keeps origination points, late fees and default interest: fund or GP.
8. Whether "11% net" is net of all of the above, and whether it's levered.

**Fund terms (`01` hold baseline):**
9. Fund term, lock-up, redemption or withdrawal rights, and loan duration.
10. Minimum investment and fund size.
11. Distribution frequency, and whether distributions are cash or reinvested.
12. Fund-level leverage (credit line) and its terms.
13. Lien position: first lien only, or any seconds.
14. Loan count, average loan size, largest single-borrower exposure.
15. Sponsor identity and principals (needed for background checks).

---

## 7. GP Alignment

- **Co-investment:** Not stated. Unverified. Whether the GP has cash in the fund, pari passu with LPs, is unknown 🔴.
- **Realized track record:** none provided 🟢. "Experienced team — we've never had a loss" is **unverified** on every axis: no loan count, no period, no net-to-LP return, no default or recovery figures. Note that `04` lists "we've never had a loss" verbatim as a **bad-answer signal** to `Q-RISK-05`. The sponsor has offered the dodge before the question was asked 🟢.
- **Ways a "no loss" record can be technically true and still misleading** 🟡: (a) a short record that only spans a rising Phoenix price market; (b) troubled loans extended or modified instead of written down; (c) foreclosed houses held as REO at book value with no realized sale; (d) losses absorbed by GP capital or fees and not reported as fund losses. Each one is resolvable with a loan tape and REO schedule.
- **Waterfall alignment:** not disclosed. Whether there's a performance fee, and above what hurdle, is unknown (`GEN-16`).
- **Affiliate fees:** not disclosed. Fix-and-flip lenders can route servicing, extension fees or workout fees to affiliates. Whether default interest goes to the fund or the GP is unknown (`02` → late fees / default interest) 🔴.

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal (the specific dodge) | Fired flag |
|---|---|---|---|
| `Q-RISK-04` | "What is the average portfolio LTV on as-is value, not just ARV? Is 70% a maximum or an average?" | Quotes only LTV-on-ARV; can't produce an as-is LTV; "our borrowers always complete." | HML-01 |
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | Default rate without recovery, or the reverse; **"we've never had a loss"** (already given); silence on 2022–23. | HML-03, HML-04 |
| `Q-GP-02` | "Can you restate your track record as net-to-LP returns on fully realized loans only, with loan count and years covered?" | Only marks or project-level figures; "most loans are still performing"; can't separate realized from unrealized. | GEN-14 (GEN-05) |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall, and confirm the 11% is net of all of it?" | "Standard market fees"; a partial list; "the PPM has it" without producing it. | GEN-16 |
| `Q-RISK-03` | "Can you provide the loan tape: every loan, as-is and ARV value, status, extensions, and current REO?" (debt-fund adaptation of the T-12 / debt-terms request) | "Confidential until you commit"; summary stats only; no REO schedule. | GEN-17 (GEN-15) |
| `Q-DIST-01` | "What is the distribution schedule? Are distributions paid in cash or reinvested, and how does capital come back at wind-down?" | "We distribute when the book supports it" with no milestones; the 11% is accrued, not paid. | GEN-11 |
| `Q-DS-03` | "What is the fund's net return under a bear case: Phoenix resale volumes fall, extensions rise, default rate doubles?" | A single-point target with no downside; "we underwrite conservatively" with nothing to show; the bear case is still 11%. | GEN-13 |
| `Q-GP-01` | "How much of your own capital is in the fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest via fee waiver; a token amount on better terms. | (GEN-01 probe) |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed. | (GEN-02 probe) |
| `Q-FEE-02` | "Which service providers are GP-affiliated (servicing, extensions, workouts), what do they charge, and does default interest go to the fund?" | "All arm's-length" without naming providers; default interest routed to a GP "workout fee." | (GEN-06 probe) |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund term ends? Are there redemption windows or gates?" | "We'll try to accommodate"; vague liquidity that doesn't exist; lock-up undisclosed. | — |
| `03` HML-02 response | "What is the geographic distribution of the loan book, by submarket, and what is your largest single-borrower exposure?" | "It's all Phoenix, which is a strong market"; can't break out submarkets; a few repeat flippers make up most of the book. | HML-02 (no `04` question carries this ID) |

**Nice-to-ask**

| # | Question | Bad-answer signal | Note |
|---|---|---|---|
| `Q-RISK-06` | "Does the fund use a credit line or other leverage, and is the 11% levered or unlevered?" | Won't disclose leverage; a levered figure presented as unlevered; "leverage is conservative" with no number. | A credit-fund question, borrowed because 11% sits above the 8–10% HML norm (§3). **Escalate to must-ask** if any fund leverage exists. |
| `03` HML-05 response | "Does the management fee step down after the investment period?" | No step-down on a long-dated fund. | Only relevant once fees and term are disclosed. |
| `Q-GP-04` | "How have headcount and loan-monitoring capacity grown alongside AUM?" | AUM multiplied with the team flat; no named asset or draw manager. | Fix-and-flip draws need active inspection. |
| `Q-DIST-02` | "Are capital calls possible, and what's the consequence of a missed call?" | "Calls as needed"; punitive dilution buried in the docs. | — |
| `Q-LIQ-02` | "When will K-1s be delivered each year?" | "As soon as we can"; a history of extensions. | — |

---

## 9. Diligence Checklist

Third-party verification still needed, independent of the GP's answers:

- [ ] **PPM / operating agreement / subscription docs.** Confirm fees, waterfall, term, redemption gates, leverage authority, lien-position limits and the definition of "net."
- [ ] **Audited fund financials** (multiple years) from a named independent auditor. Check loan-loss reserves, REO carrying values and impairments.
- [ ] **Loan tape sample → public records.** Pull a sample of recorded deeds of trust at the county recorder to confirm first-lien position and loan amounts; check for notices of trustee's sale on the same properties.
- [ ] **Independent valuation on sampled collateral.** A BPO or appraisal for both as-is value and ARV, to test the 70% claim.
- [ ] **Background and regulatory checks on principals.** SEC / state securities records, Form D filing, FINRA BrokerCheck if any are registered, litigation and lien searches, and any state lending or licensing status (confirm the requirement with counsel).
- [ ] **Fund administrator and custody.** Confirm a third-party administrator and bank-account control, and that LP cash and loan payoffs don't run through GP operating accounts.
- [ ] **LP references.** Ideally LPs who were invested during 2022–23. Ask about distribution consistency and any delayed redemptions.
- [ ] **Credit-line lender, if any.** Confirm facility size, advance rate, covenants and whether the lender is senior to LPs.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The core return story of a debt fund is credit performance: how often loans default, and how much comes back when they do. That depends on the as-is equity cushion. All three inputs (as-is LTV, default rate, recovery rate) are missing, and four of `01`'s five essential HML disclosures are absent. What *is* disclosed points the wrong way. The book is concentrated in one metro (HML-02). The 70% LTV sits in the ARV-typical band with no as-is figure (HML-01). The claimed 11% net is above the 8–10% category range with no fee schedule to show how (GEN-16). And the only performance evidence is "we've never had a loss," which `04` names as a bad-answer signal to the default and recovery question. The headline 11% clears HYG plus the illiquidity hurdle by a wide margin (≈617 bps vs a ~300–400 bps hurdle). But clearing is necessary, not sufficient, and here it rests entirely on undisclosed credit history.

**Biggest swing factor:** realized credit loss (default rate × loss severity), driven by the as-is LTV. If the 11% is truly net, the fund can absorb only about **217–317 bps/yr** of realized loss before it falls below the 3–5 year illiquidity hurdle. A single-metro resale stall could plausibly exceed that (§2, 🔴 illustrative).

**Who it could suit, if re-screened clean:** an LP who wants short-duration, contractual real-estate income, accepts single-metro concentration as a deliberate bet, and can tolerate limited liquidity.

**What would have to be true to move to Pursue with conditions:**
- As-is portfolio LTV confirmed, leaving a real equity cushion below 100% of current value.
- A realized loan-level record (loan count, years, through 2020 and 2022–23) showing default and recovery consistent with losses well inside the 217–317 bps/yr cushion, with REO and extensions disclosed.
- A full fee schedule showing the 11% is net of every layer, and that fund leverage is either absent or disclosed and modest.
- First-lien position, cash distributions and redemption terms confirmed in the PPM.

**Re-screen list (send these, then re-run the screen):** as-is and ARV LTV (average and maximum); default and recovery history with workout timelines; loan tape plus REO schedule; full fee schedule and waterfall; fund term, lock-up and redemption terms; distribution policy; fund leverage; lien position; sponsor identity, years lending and principals; GP co-investment.
