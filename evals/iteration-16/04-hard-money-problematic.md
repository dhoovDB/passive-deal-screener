# Eval fixture 04
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Deal Screen: Phoenix fix-and-flip bridge fund (sponsor unnamed)

**Verdict: Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

The pitch is three sentences: a return target, a loan-to-value (LTV) figure with no stated basis, a single metro, and a loss claim with no data behind it. No item on the hard-money essential-disclosure list is complete. That isn't a judgment that the fund is bad. It means the 11% net figure cannot be underwritten yet. The biggest swing factor is whether "70% LTV" is measured on as-is value or after-repair value (ARV). The re-screen list is in §10.

Confidence tags: 🟢 stated in the pitch or taken from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard money / bridge loan: residential fix-and-flip 🟢 |
| Deal type | Hard money / bridge debt fund 🟢 ("bridge fund", "we lend") |
| Sponsor | Not stated (unnamed; "experienced team") |
| Geography | Phoenix metro, single metro 🟢 |
| Minimum investment | Not stated |
| Hold / lock-up | Not stated. Category norm is 6–18 months per loan and a 3–5 year fund commitment (`01`) 🟢 |
| Raise / fund size | Not stated |
| Claimed return | "Target 11% net" 🟢. It's a target, not realized, and the basis isn't stated: IRR or cash yield, net of which fees, levered or unlevered |
| LTV | "70% LTV" 🟢. Basis (as-is or ARV), average or maximum, and lien position not stated |
| Fees | Not stated (none disclosed) |
| Distribution schedule | Not stated |
| Track record | "Never had a loss" 🟢 as a claim; 🔴 unverified, with no figures, years, loan count or volume |
| Fund-level leverage | Not stated |

---

## 2. Return Stress-Test

**Swing assumptions.** (1) Realized credit loss, meaning default rate × loss severity. (2) Collateral value against the loan, which comes down to the LTV basis and the Phoenix resale price at the time of the flip. (3) What sits between loan yield and LP net: the fee stack and any fund leverage.

| Case | Net to LP | What has to happen |
|---|---|---|
| Bull | ≈11%, a little more at most 🟡 | Senior debt has capped upside. The only upside above target is default interest and late fees, which go to the fund, not the GP (`02`), if they are not diverted into a GP "workout fee." |
| Base | 11% (stated target) 🟢 / 🔴 unverified | Loans repay on schedule, losses near zero, fees as yet unknown. |
| Bear (moderate) | ≈8% 🔴 assumed | Illustration only: 10% of the book defaults at 30% loss severity, about 300 bps of annual credit loss. |
| Bear (severe) | ≈3% 🔴 assumed | Illustration only: a Phoenix resale decline turns an ARV-basis 70% LTV into roughly 100% of as-is value (`03` → `HML-01` mechanism). Then 20% defaults at 40% severity, about 800 bps of loss. |

The bear-case default and severity inputs are assumptions. The fund disclosed no default or recovery history, so the real distribution cannot be estimated. The bear rows show the range the missing data would settle. They are not a forecast.

**Against the benchmark** (`scripts/benchmark_comparator.py`, deal type `hard-money`, comparator HYG, 4.83% 10yr; 3-month Treasury 4.24%, 2-year 4.87%):

| Net-to-LP input | Premium over HYG | Over 3mo Treasury | Read |
|---|---|---|---|
| 11% stated target, lock-up 1 yr 🔴 assumed | 617 bps | 676 bps | Clears comfortably (hurdle ~200 bps) |
| 11% stated target, lock-up 4–5 yr 🔴 assumed | 617 bps | 676 bps | Clears comfortably (hurdle ~300–400 bps) |
| 8% moderate bear, 4 yr 🔴 | 317 bps | 376 bps | Clears thin, in the lower half of the hurdle band |
| 3% severe bear, 4 yr 🔴 | −183 bps | −124 bps | Fails: trails both the liquid comparator and the T-bill outright |

Over the 2-year Treasury, the 11% target is about 613 bps. The spread table's hard-money band is 315–575 bps over the duration-matched bill (`05`), so 11% sits at or above the top of it.

**What stands out (🟢 from `01`).** The category norm for hard money / bridge is 8–10% net to LP, with 11–13% gross common. A target of 11% net is above the top of the net range. It lands at the bottom of the typical gross range, so it implies nearly zero fee drag or loans priced above category norm. The fund has to explain the extra 100+ bps. The usual explanations are riskier borrowers or collateral, unusually low fees, or fund-level leverage. Each of those changes the risk profile. A target that clears the hurdle is necessary, not sufficient. Private-fund dispersion means the median manager delivers well under the marketed figure (`05`, Preqin note).

---

## 3. Where LP Returns Come From

- **Cash flow.** In a performing loan fund, the return is borrower interest plus origination points 🟡. There is no equity exit or terminal-value assumption, so the >60% exit-dependence test in `GEN-08` does not apply in its equity form.
- **The exit dependence that does exist.** Each loan is repaid by the borrower's exit: selling the flipped house at or near ARV, or refinancing it. LP principal therefore depends on Phoenix resale prices staying near the underwritten ARV across the whole book at once 🟡. That dependence is real but not quantifiable here. The ARV assumptions, loan terms and extension history are all undisclosed.
- **Leverage.** Fund-level leverage is not stated. An 11% net target above the 8–10% category norm is the kind of gap fund leverage is often used to close (`03` → `CREDIT-01` notes), but the pitch gives no fact to fire on 🟡. `GEN-07` (financing story) cannot be assessed and is not fired. Whether the 11% is a levered figure is a must-ask (§8).
- **Unlevered overlay.** The NCREIF NPI unlevered baseline (`05`) is an equity-RE overlay and does not map onto a senior loan book. For a debt fund, the leverage-vs-alpha test is the net yield over the duration-matched Treasury (above) plus the fund-leverage question.

---

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from disclosure (0 bps disclosed). That gap is the finding.** No fee of any kind is disclosed 🟢.

`scripts/fee_drag_calculator.py` with every undisclosed fee set to 0 returns 0 bps of drag (gross 11% = net 11%). That doesn't mean the fund is fee-free. It means nothing was disclosed. Hold years were not supplied, so the script assumed them, which is another §6 gap.

To show the stakes, the `02` hard-money ranges were run at both ends with an assumed 4-year hold 🔴. These are illustrations, not this fund's terms:

| Illustrative stack (`02` ranges) | Annual drag | Gross loan-book return needed for 11% net |
|---|---|---|
| Low end: 1% fund mgmt + 0.25% servicing, no carry | 125 bps/yr | ≈12.25%, inside the 11–13% common gross range |
| High end: 2% fund mgmt + 0.5% servicing + 20% performance fee over a 5% hurdle, no catch-up | ≈443 bps/yr | ≈15.5%, well above the 11–13% common gross range |

**Read 🟡.** With a low-end stack, 11% net is plausible on normally priced loans. With a high-end stack, it requires loan yields above the category's usual gross range. That implies riskier borrowers, lower-quality collateral, or fund leverage. The disclosure that settles this is the fee schedule.

Fee items `02` says to check for this deal type, all undisclosed:

- Fund management fee (1–2% typical; >2.5% aggressive), and whether it steps down (`HML-05` cannot be assessed: the fund term is unknown).
- Servicing fee (0.25–0.5% typical; >1% aggressive). It flows to GP economics.
- Performance fee / carry and hurdle (10–20% above 5–8% typical). A no-hurdle promote is aggressive.
- Origination points: who keeps them. `02` says borrower-paid points normally flow to fund yield. If the GP keeps them, the LP's yield is lower than loan pricing suggests. Points below 1 are a yield flag.
- Late fees / default interest: these should go to the fund, not to a GP "workout fee."
- Wind-down / liquidation fee (0.5–1% typical; >2% aggressive).
- Any feeder or fund-of-funds wrapper (adds 50–150 bps, `02`).

---

## 5. Red Flags

No embedded instructions in the seller's text 🟢; it is treated as data only.

### RED

- **`HML-01`: LTV quoted with no as-is value** 🟡. The pitch says "70% LTV" and gives no basis. On fix-and-flip loans, the category convention is LTV on ARV (`01`). At 70% of ARV, the loan can be 100%+ of the house's current value, so there may be no equity cushion if the renovation or the resale fails. *LP exposure:* principal on every loan whose flip stalls. The fact that fires this is the missing basis 🟢. The ARV reading is inferred from the category norm 🟡. An as-is LTV figure cures it. It is a must-ask, not a Pass reason on its own.
- **`GEN-14`: no realized track record cited** 🟢. "We've never had a loss" and "experienced team" come with no repaid-loan count, volume, years, net-to-LP returns or vintage data. Under the skepticism contract, an unverified record counts as no record. *LP exposure:* nothing in the pitch shows the GP has run a book through a downturn and returned capital. (`GEN-05` is not fired: no IRR record of any kind was cited, project-level or otherwise. It is probed with the same question.)

### YELLOW–RED (treat as RED until answered)

- **`HML-03`: default rate not disclosed** 🟢. "Never had a loss" is not a default rate. A fund can have defaults and still report no loss: extended or modified loans, foreclosed homes held at cost and not yet sold, or the GP covering shortfalls itself 🟡. The claim as worded cannot tell these apart from a clean book. "We've never had a loss" is the bad-answer signal `04` lists, word for word, for this question (`Q-RISK-05`).
- **`HML-04`: recovery rate not disclosed** 🟢. Workout competence decides the LP's realized loss. By `03`'s own example, a 2% default rate with 40% recovery is worse than 5% default with 90% recovery. Nothing in the pitch distinguishes them.
- **`GEN-16`: no fee or waterfall disclosure** 🟢. See §4. Undisclosed fees are still paid, so gross-to-net drag is unknown.

### YELLOW

- **`HML-02`: geographic concentration** 🟢. The whole book is in Phoenix metro. One local housing downturn hits every loan's collateral at the same time, and nothing offsets it.
- **`GEN-17`: essential category-specific disclosure absent** 🟢. Of `01`'s hard-money essentials (average LTV as-is and ARV, default history, foreclosure process and recovery rate, geographic mix, sponsor history through a downturn), only the metro is given. (`GEN-15`, missing financials, is subsumed here. For a debt fund the missing financials are the loan tape and portfolio statistics.)
- **`GEN-11`: distribution timing not disclosed** 🟢. A return target with no schedule. It isn't stated whether the 11% is paid monthly or quarterly as current income or accrues, or when principal can come back.
- **`GEN-13`: no sensitivity or downside case** 🟢. A single-point target. The bear rows in §2 are this screen's assumptions, not the GP's.
- **`GEN-03`: marketing-heavy, substance-light** 🟡. "Experienced team" and "never had a loss" stand in for underwriting detail and actuals.

**Clusters.**
- *Loss-history cluster:* `HML-03` + `HML-04` + `GEN-14`. The single most important performance fact for a lender, realized loss through a cycle, is asserted and not shown. Per `03`, a cluster of YELLOWs reads as RED.
- *Collateral cluster:* `HML-01` + `HML-02`. A possibly ARV-based LTV in a single metro means one Phoenix resale decline can shrink the cushion on the whole book at once. This is the specific failure mode: flips stall, borrowers can't sell at ARV, defaults rise together, and recoveries are bid into the same falling local market.

**Checked, not fired** (no stated fact to fire on, routed to questions where relevant):
- `GEN-07` / `GEN-08`: no equity exit, and fund leverage is unstated. See §3.
- `GEN-05`: no IRR record cited.
- `GEN-01`: co-invest not stated. Must-ask.
- `GEN-02`: regulatory history not stated. Must-ask.
- `GEN-04`: AUM history not stated.
- `GEN-06`: affiliate arrangements not stated. Must-ask.
- `GEN-09` / `GEN-10`: no fund-level borrowing stated.
- `GEN-18`: no growth assumption stated.
- `HML-05`: fund term unknown.
- `CREDIT-01`: credit-fund prefix, outside hard-money routing, and leverage unstated. Asked anyway because the 11% net is above the category norm.
- `EQUITY-*` / `PREF-*`: not applicable to a debt fund.

---

## 6. Missing Disclosures

Against `01` (hard-money essentials):
- Average portfolio LTV on **as-is** value and on ARV. Also maximum LTV and whether 70% is an average or a cap.
- Default rate history, including 2020 and 2022–23.
- Foreclosure process, realized recovery rate, and average workout timeline.
- Geographic mix inside Phoenix metro (submarket concentration). The metro itself is stated.
- Sponsor history through a downturn: years lending, loan count, total originated and repaid.

Against `02` (hard-money fee inventory):
- Fund management fee and step-down.
- Servicing fee.
- Performance fee or carry and its hurdle.
- Who keeps origination points.
- Where late fees and default interest go.
- Wind-down fee.
- Any feeder layer.

Structure and terms:
- Sponsor identity.
- Minimum investment.
- Fund term, lock-up, and redemption or withdrawal rights.
- Fund size and loan count / average loan size.
- Lien position (first-lien senior secured is the category norm, but it isn't stated).
- Whether the 11% is IRR or cash yield, levered or unlevered, and net of what.
- Distribution frequency and schedule.
- Fund-level leverage or credit facility.
- GP co-investment.
- Audited financials and fund administrator.

---

## 7. GP Alignment

- **Co-investment.** Not stated. Unverified 🔴.
- **Realized net-to-LP track record.** None provided. "We've never had a loss" is an assertion with no supporting figures. It is unverified and, under the skepticism contract, counts as no track record 🔴. It also leaves open whether "no loss" means no LP loss after the GP absorbed shortfalls. That would show GP commitment, but it would hide the book's real credit performance 🟡.
- **Waterfall alignment.** Unknown. It isn't stated whether a performance fee exists, whether there is a hurdle, or whether there is a catch-up.
- **Affiliate fees.** Unknown. In a lending fund the points are the main ones to check: if they go to a GP affiliate rather than the fund, the GP is paid on origination volume regardless of credit outcome 🟡.

---

## 8. Questions for the GP

### Must-ask

| ID | Question | Bad-answer signal (the specific dodge) | Fired flag |
|---|---|---|---|
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | "We've never had a loss." That is the answer already given. Also: a default rate without recovery or vice versa, or silence on 2022–23. | `HML-03`, `HML-04` |
| `Q-RISK-04` | "What is the average portfolio LTV on as-is value, not just ARV?" | Quotes only LTV on ARV, can't produce an as-is figure, or says "our borrowers always complete." | `HML-01` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP returns on fully-realized (repaid) loans only?" | Offers project-level or loan-coupon figures, says "most loans are still performing," or can't separate repaid from outstanding. | `GEN-14` (`GEN-05`) |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees," a partial list, or "the PPM has it" without producing it. | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Here that includes who keeps the origination points and where default interest goes. | "All arm's-length" without naming providers, points kept by a GP entity and not disclosed, or no benchmark. | `GEN-06` (not fired; probed) |
| `Q-GP-01` | "How much of your own capital is in this fund, on the same terms as LPs?" | "Our sweat equity is our investment," a fee waiver counted as co-invest, or a token amount on better terms. | `GEN-01` (not fired; probed) |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material," blaming the regulator, or a search that turns up something undisclosed. | `GEN-02` (not fired; probed) |
| `Q-DIST-01` | "What is the projected distribution schedule, and when can LP capital be returned?" | "We'll distribute when the book supports it," no frequency, or no principal-return mechanics. | `GEN-11` |
| `Q-DS-03` | "What is the return under a bear case?" Adapted for a lender: a Phoenix resale decline, a higher default rate, longer workouts. | "We underwrite conservatively" with nothing to show, or a bear case that still comes out at the target. | `GEN-13` |
| `Q-RISK-03` | "Can you provide the complete loan tape and portfolio statistics?" (adapted from rent roll / T-12 for a debt fund) | "Confidential until you commit," or summary statistics only. | `GEN-17` (`GEN-15`) |
| `Q-RISK-06` | "What is the fund's leverage ratio, and is the quoted 11% levered or unlevered?" Asked because 11% net is above the 8–10% category norm. | Won't disclose leverage, says "leverage is conservative" with no number, or presents a levered figure as unlevered. | `CREDIT-01` (not fired; probed) |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund term ends?" | "We'll try to accommodate," or redemption rights not described. | — |
| (`03` response) | "What is the geographic distribution of the loan book?" Within Phoenix metro: submarket and price-tier mix. `04` has no question citing `HML-02`, so this is the `03` response question. | One-line "all Phoenix" with no submarket breakdown. | `HML-02` |
| (`03` response) | "Can you provide the full underwriting model and the historical actuals behind the 11% target?" `04` has no question citing `GEN-03`, so this is the `03` response question. | Testimonials or "experienced team" in place of actuals. | `GEN-03` |

### Nice-to-ask

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | "How have your headcount and loan-monitoring capacity grown alongside AUM?" | AUM grew while the team stayed flat, or no named asset or construction-draw manager. |
| `Q-DIST-02` | "Are there capital calls, and what happens if one is missed?" | "Calls as needed," or punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When are K-1s delivered, and have they historically arrived before the filing deadline?" | "As soon as we can," or a history of extensions. |

---

## 9. Diligence Checklist (third-party verification)

- [ ] PPM, subscription agreement and operating agreement. Confirm the fees, carry, hurdle, term, redemption rights and leverage limits match whatever the GP states verbally.
- [ ] Audited fund financials and the auditor's identity. A third-party fund administrator, and whether investor cash is held by a third party.
- [ ] Background and regulatory search on the principals: SEC/IAPD and Form D filings, state securities and lending regulator records, civil litigation, liens, bankruptcies.
- [ ] Third-party review of the full loan tape: LTV on as-is and ARV, loan age, extensions and modifications, delinquencies, REO held and its carrying value.
- [ ] A sample of loan files: as-is and ARV appraisals from independent appraisers, title policies confirming first-lien position, hazard insurance, and rehab-draw and holdback controls.
- [ ] Independent Phoenix resale comps on sampled loans, to test whether the ARVs being lent against are realistic.
- [ ] If the fund borrows: the credit-facility agreement, lender identity, advance rate and covenants.
- [ ] References from LPs who were invested through 2022–23, asked specifically about distributions paid versus target and any delayed redemptions.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.**
- No GP-behavior or structural RED exists on stated terms that no answer could cure. The two REDs (`HML-01`, `GEN-14`) are both disclosure failures that a direct answer could resolve. So this is not a Pass on the merits.
- The core return story is unscreenable. Every `01` hard-money essential except the metro is missing. No fee is disclosed. The LTV basis is ambiguous. The only performance evidence is a claim, "never had a loss," that `04` names as the bad answer to the loss-history question. This is a deal that is substantially un-underwritable as presented, not one with a few residual gaps.
- At face value, an 11% net target clears the HYG comparator and the Treasury floor by about 600+ bps, comfortably above any plausible lock-up hurdle. But it sits above the 8–10% category norm for net returns, which means something in the structure (pricing, fees or leverage) is different from a typical bridge fund. In the severe bear case (an ARV-basis LTV meeting a Phoenix resale decline), the illustrative net falls below the T-bill.

**Biggest swing factor.** The LTV basis together with realized loss history: whether 70% is on as-is or ARV, and what defaults and recoveries actually looked like through 2020 and 2022–23.

**Re-screen list.** Re-run this screen when the GP provides:
1. Average and maximum portfolio LTV on as-is value and on ARV, plus lien position.
2. Default rate, realized recovery rate and workout timelines, including 2020 and 2022–23, with how "no loss" is defined (no LP loss, or no loan loss?).
3. A realized net-to-LP record on repaid loans: years lending, loan count, volume.
4. The complete fee schedule, including who keeps the origination points and where default interest goes.
5. Fund-level leverage, and whether the 11% is levered, an IRR or a cash yield.
6. Fund term, lock-up, redemption rights and distribution schedule.
7. GP co-investment, and the sponsor's identity for the background check.

**Who it could suit, if it re-screens well.** An LP who wants short-duration, senior-secured income and is knowingly willing to take single-metro housing concentration in exchange for a premium over liquid high yield.

**What would have to be true for "Pursue":**
- As-is LTV leaves a real equity cushion if a flip fails.
- Disclosed default and recovery data across 2022–23 support the "no loss" claim without GP backstopping or extend-and-hold accounting.
- The fee stack plus loan pricing reconciles to 11% net without fund leverage, or with disclosed leverage the LP accepts.
- Phoenix concentration is spread across submarkets and price tiers.
