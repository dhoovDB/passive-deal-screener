# Eval fixture 03
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pursue with conditions.** The credit numbers that debt funds usually leave out (as-is LTV, default rate, recovery through 2020 and 2022–23, geographic spread) are all here and look sound. What's still missing is the full fee stack, who the sponsor is, and a net-to-LP track record.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard Money / Bridge Loan (fund) 🟢 |
| Deal type | Hard money / bridge debt fund, senior secured 🟢 |
| Sponsor | Not stated |
| Geography | 12 states; no single metro over 15% of the book 🟢 |
| Collateral / property type | Not stated (residential fix-and-flip vs commercial bridge) |
| Leverage on loans | Average portfolio LTV 68% as-is / 72% ARV 🟢 |
| Credit history | Default rate 3.1%; realized recovery 92%; both include 2020 and 2022–23 🟢 |
| Loan grading | Graded A–D; the GP says the grade mix is disclosed, but the mix itself isn't in what you shared |
| Minimum investment | Not stated |
| Hold / fund term | Not stated. An "investment period" is mentioned, so it's likely closed-end, but neither its length nor the fund term is given. Typical: 6–18 mo per loan, 3–5 yr fund commitment (`01`) |
| Raise / fund size | Not stated |
| Fees | 1.5% management fee, stepping down to 1.0% after the investment period. Nothing else stated |
| Claimed return | **9% net target to LPs.** It's a target, not a realized figure, and the basis isn't stated (IRR or annual distribution yield) |
| Fund-level leverage | Not stated |
| Distribution schedule | Not stated |

---

## 2. Return Stress-Test

A debt fund's upside is capped by the coupon. Its downside is credit loss plus the months a defaulted loan earns nothing while it's worked out. So the scenarios below stress loss severity and timing. There's no exit cap or rent growth to stress.

**Historical loss rate (inferred).** 3.1% default × (1 − 92% recovery) comes to about **25 bps/yr** of principal lost. That's only true if the 3.1% is annual and weighted by dollars. If it's a lifetime or by-count figure, the annual rate is different. 🟡

| Scenario | Assumptions | Net to LP |
|---|---|---|
| Bull | Book stays fully deployed. Default interest and extension fees go to the fund, not the GP (`02`). Losses at or below history | ≈ 9.5–10% (top of `01`'s 8–10% net range; the coupon caps it) 🟡 |
| Base | The stated 9% target, read as net of all fees and historical losses | 9.0% 🟢 stated / 🟡 that it nets out losses |
| Bear | Defaults triple to ≈9% of the book, recovery falls to 75%, 12-month workouts with no interest accruing | ≈ **5.8–6.0%** 🔴 stress inputs |
| Tail | 15% defaults, 70% recovery, 18-month workouts | ≈ **2%**, below the 3-month T-bill 🔴 stress inputs |

Bear math: credit loss 9% × 25% = 2.25%. Non-accrual drag 9% × ~10.5% implied gross yield × 1 yr ≈ 0.95%. Together that's ≈320 bps off a 9% base, or ≈300 bps if the base already nets out the ~25 bps historical loss.

**Swing assumptions:**
1. **Loss severity in a regional housing downturn.** The 92% recovery reflects a period when prices mostly held. A 10–15% price drop in two or three of the 12 states, on loans at 68–72% LTV, eats through most of the equity cushion once foreclosure costs and carry are added.
2. **Workout duration and non-accrual.** No timeline is disclosed. A 92% recovery that takes 24 months yields far less than one that takes 6.
3. **Deployment and fee basis.** If the 1.5% is charged on committed capital during a slow ramp, the drag on capital actually invested is higher than 150 bps. Short bridge loans also reprice fast: if rates fall, coupons on new loans fall with them.

**Benchmark** (`benchmark_comparator.py`, hard-money → HYG; lock-up run at 3, 4 and 5 yr because the fund term isn't stated, and all three give the same hurdle band):

| Case | Net | vs HYG (4.83% 10yr) | Hurdle (3–5 yr lock-up) | vs 3-mo T-bill (4.24%) | Read |
|---|---|---|---|---|---|
| Base | 9.0% | **+417 bps** | ~300–400 bps | +476 bps | **Clears comfortably** 🟢 |
| Bear | 5.8% | +97 bps | ~300–400 bps | +156 bps | Thin / fails 🔴 |

- At 9% the deal sits mid-band in `05`'s hard-money range (≈315–575 bps over the 3-month to 2-year Treasury). Against the 2-year (4.87%), which better matches a 3–5 yr LP lock-up, the spread is ≈413 bps. That's real pay for credit risk and illiquidity together, not just a matched T-bill rate.
- **The cushion is about one bad cycle deep.** A stress costing roughly 300 bps erases the illiquidity premium. With no upside to offset losses, the loss statistics carry the whole case.
- HYG is an imperfect match. It's unsecured corporate debt priced daily (−34% worst drop, 2008). Senior secured real-estate bridge loans have a different loss shape, and their private marks are smoothed, so the fund's reported volatility will understate the real risk (`05`).
- Clearing the comparator is necessary, not sufficient. Private-fund dispersion is wide (`05`, Preqin note), so manager selection matters more than the category average.

---

## 3. Where LP Returns Come From

- **Contractual interest plus borrower-paid points: ≈100% of the return** 🟡. Nothing depends on a sale, terminal value or exit cap, so the exit-dependence flag (`GEN-08`) doesn't apply.
- **Leverage: unknown.** No fund-level leverage is disclosed. At 68% as-is LTV, a 9% net is consistent with an unlevered book (`01`: 8–10% net, 11–13% gross is common). But a warehouse or credit line would mean part of the 9% comes from leverage, and the fund would lose more in a downturn. That's the financing-story mechanism (`GEN-07`) at fund level, via `CREDIT-01` by analogy. It's probed, not fired: no 🟢/🟡 fact supports it.
- **Neither >60% rule fires.** The return is cash-yield driven, which is the right shape for this asset class.

---

## 4. Fee Stack Summary

| Fee (`02` → Hard money / bridge debt) | This deal | `02` norm / aggressive threshold | Read |
|---|---|---|---|
| Fund management fee | 1.5%, then 1.0% after the investment period 🟢 | 1–2% of AUM; aggressive >2.5%; no step-down is a flag | In range, and the step-down is LP-friendly. **Basis (committed vs invested) not stated** |
| Origination points (borrower-paid) | Not stated who keeps them | 1–3 pts, should flow into fund yield | If the GP keeps the points, it's a hidden fee layer |
| Servicing fee | Not stated | 0.25–0.5%/yr; aggressive >1% | Often flows to a GP affiliate |
| Performance fee / carry | Not stated | 10–20% above a 5–8% hurdle; aggressive >25% or no hurdle | Largest possible undisclosed line |
| Late fees / default interest | Not stated | Should go to the fund, not the GP | Check there's no GP "workout fee" |
| Wind-down / liquidation fee | Not stated | 0.5–1% of remaining AUM; aggressive >2% | — |
| Admin / IR / K-1 | Not stated | 0.1–0.5% or a fixed $/LP | — |
| Fund-level leverage costs | Not stated | Variable | See §3 |

**Gross-to-net drag: 150 bps/yr from disclosed fees during the investment period (100 bps/yr after).** 🟢 `fee_drag_calculator.py` was run with only the disclosed management fee and every undisclosed line set to 0. Hold and hurdle don't affect the result because no one-time fee or carry was entered. This implies a **10.5% gross** book yield for 9% net during the investment period.

**The full total can't be computed from what's disclosed, and that's the finding.** If the fund also charges a typical performance fee, for example 20% carry over an 8% hurdle with full catch-up (🔴 illustrative, not disclosed), the drag rises to **≈371 bps/yr**. The book would then need to gross **≈12.7%** to deliver 9% net. That's the top of `01`'s 11–13% gross range, which is hard to square with a conservative 68% as-is LTV book. Either there's no carry, or the 9% target is stretched. One question settles it (Q-FEE-01).

---

## 5. Red Flags

**RED: none fired.** No fact disclosed so far supports a RED.

**YELLOW**
- **`GEN-16` No full fee or waterfall disclosure** (YELLOW here, partial). Only the management fee is disclosed. Carry and hurdle, servicing, who keeps origination points, default interest and admin are all missing, so the LP's true drag is unknown and 9% net can't be reconciled to the book's gross yield. → Q-FEE-01.
- **`GEN-11` No distribution schedule.** A 9% target with no stated payout frequency or reinvestment (DRIP) policy. You can't tell whether income is paid monthly or quarterly, or held back and returned later. → Q-DIST-01.

**Probed, unresolved (not fired; must-asks, not reasons to pass)**
- `GEN-01` GP co-investment: not stated. → Q-GP-01.
- `GEN-02` Regulatory or litigation history: sponsor not named, so it can't be checked. → Q-GP-03.
- `GEN-05` / `GEN-14` Net-to-LP realized track record: the loss history is cited, but no realized net returns from prior funds. If the GP produces neither, that's a RED cluster. → Q-GP-02.
- `GEN-06` Affiliate fees: servicing and origination often run through GP affiliates; none named. → Q-FEE-02.
- `GEN-04` AUM growth vs team: no data. → Q-GP-04.
- `CREDIT-01` (by analogy) Fund-level leverage: not disclosed. → Q-RISK-06.
- `GEN-17` Essential category disclosure: the foreclosure process and workout timeline, which `01` lists as essential for hard money, are absent. This is a residual gap, not a disqualifier. → Q-RISK-05.

**Checked and cleared**
- `HML-01` LTV on ARV without as-is: **cleared**, because as-is LTV (68%) is given. One definition point to confirm: LTV on ARV (72%) is *higher* than on as-is. For a renovation loan, ARV is normally above as-is value, which would make the ARV-based LTV the *lower* number. The two figures likely use different numerators: the full commitment including the rehab holdback over ARV, versus the initial funded amount over as-is 🟡. If so, as-is exposure rises as rehab money is drawn. A project that stalls halfway can leave close to 72% of ARV lent against a property worth much less than ARV. → Q-RISK-04 follow-up.
- `HML-02` Geographic concentration: cleared (12 states, no metro over 15%).
- `HML-03` / `HML-04` Default and recovery: cleared on disclosure, through both stress periods. Their basis is still open. → Q-RISK-05.
- `HML-05` No fee step-down: cleared (1.5% → 1.0%).
- `GEN-07` / `GEN-08` Financing story and exit dependence: not applicable to a cash-yield debt book (see §3), apart from the `CREDIT-01` probe.

**Clusters:** none. The financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`) is absent.

---

## 6. Missing Disclosures

Against `01` (Hard Money essential disclosures) and `02` (hard-money fee inventory):

| Missing | Why it matters | Routed to |
|---|---|---|
| Sponsor identity | No background or regulatory check is possible | Q-GP-03 |
| Fund term, investment-period length, redemption or lock-up terms | Sets the illiquidity hurdle and the blended fee drag; §2 had to bracket it at 3–5 yr | Q-LIQ-01 |
| Minimum investment, fund size, loan count, average and largest loan | Concentration by borrower, which HYG diversifies away (`05`) | Q-RISK-05 follow-up |
| Performance fee and hurdle, servicing, point allocation, default-interest allocation, admin, wind-down | Total drag can't be computed (`GEN-16`) | Q-FEE-01, Q-FEE-02 |
| Management-fee basis (committed vs invested) | 1.5% on undeployed committed capital raises the effective drag | Q-FEE-01 |
| Basis of the 9% (IRR vs distribution yield; net of losses?) | Decides whether the base case already includes credit losses | Q-DIST-01, Q-GP-02 |
| Distribution frequency, DRIP policy, capital-call schedule | `GEN-11`; an investment period implies capital calls | Q-DIST-01, Q-DIST-02 |
| Fund-level leverage or credit facility | Whether 9% is a levered figure | Q-RISK-06 |
| Default definition and basis (by count vs $, annual vs cumulative, whether extensions or modifications count) | A loan extended at maturity rather than marked as a default can flatter a 3.1% rate 🟡 | Q-RISK-05 |
| Recovery basis (principal only vs principal plus accrued interest; net of legal and foreclosure costs) and workout timeline | `01` essential; drives the bear case | Q-RISK-05 |
| LTV numerator and denominator definitions; valuation method (appraisal vs BPO vs internal) | Reconciles 68% as-is vs 72% ARV | Q-RISK-04 |
| Actual A–D grade mix, plus default rate by grade | Said to be disclosed, but not in what was shared | Request with the deck |
| Collateral and property-type mix | Correlated sector risk | — |
| Net-to-LP realized returns of prior funds | The only validated track record (`GEN-05`, `GEN-14`) | Q-GP-02 |
| GP co-investment | Alignment | Q-GP-01 |

All the assumed inputs in §2 and §4 (the hold, the illustrative carry, the bear-case loss rates) come from gaps on this list.

---

## 7. GP Alignment

- **Co-investment:** Not stated. Unverified 🔴.
- **Track record:** The loss history (3.1% default, 92% recovery, through 2020 and 2022–23) is a realized-style statistic and is the most useful thing disclosed 🟢 stated. It's still **unverified**: unaudited, undefined basis, and no named sponsor 🔴. **Realized net-to-LP returns from prior funds: not stated, so unverified** (`GEN-05`, `GEN-14`).
- **Waterfall alignment:** Not disclosed. If there's a performance fee, check for a real hurdle and a high-water mark, so there's no carry on losses being recovered (`02`).
- **Affiliate fees:** Unknown. Who keeps origination points, servicing and default interest decides whether the GP gets paid on volume regardless of how the loans perform.
- **Positive signals 🟢:** a fee step-down, and voluntary disclosure of as-is LTV, default *and* recovery through two stress periods. These are exactly the disclosures `03` says debt funds tend to withhold.

---

## 8. Questions for the GP

**Must-ask**

| ID (`03` flag) | Question | Bad-answer signal |
|---|---|---|
| **Q-FEE-01** (`GEN-16`) | "Can you provide the complete fee schedule, including any performance fee and hurdle, servicing, admin and wind-down fees, and the basis the management fee is charged on (committed vs invested)?" | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees that only come out after you commit. |
| **Q-FEE-02** (`GEN-06`) | "Which service providers are GP-affiliated (origination, servicing, workouts), what do they charge, and do borrower points, default interest and late fees go to the fund or to the GP?" | "All arm's-length" without naming the providers; affiliate fees undisclosed; no benchmark offered. |
| **Q-RISK-05** (`HML-03`, `HML-04`) | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Follow-up: "Is the 3.1% by dollars or by loan count, annual or cumulative? Do extended or modified loans count? Is the 92% net of legal and foreclosure costs, and what's the average workout timeline?" | Default rate given without recovery, or the reverse; "we've never had a loss"; silence on 2022–23. Here specifically: by-count figures only, or extensions not counted as defaults. |
| **Q-RISK-04** (`HML-01`) | "What is the average portfolio LTV on as-is value, not just ARV?" Follow-up: "Why is LTV on ARV (72%) higher than on as-is (68%)? What numerator and denominator does each use, and who sets the values?" | Quotes only LTV on ARV; can't produce as-is LTV; "our borrowers always complete." |
| **Q-GP-02** (`GEN-05`, `GEN-14`) | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals (prior funds) only?" | Offers only project-level or GP-level IRR (here: gross book yield); "most deals are still performing"; can't separate realized from unrealized. |
| **Q-GP-01** (`GEN-01`) | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver rather than cash; a token amount on better terms than LPs. |
| **Q-GP-03** (`GEN-02`) | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material"; blames the LP or the regulator; a search turns up something they didn't disclose. |
| **Q-DIST-01** (`GEN-11`) | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Also: "Is the 9% an IRR or a cash yield, and is it net of credit losses?" | "We'll distribute when the deal supports it" with no milestones; an IRR quoted with no distribution timing; silence. |
| **Q-RISK-06** (`CREDIT-01`, *if applicable*) | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" (Asked because fund-level leverage isn't disclosed.) | Won't disclose leverage; presents a levered IRR as if unlevered; "leverage is conservative" with no number. |
| **Q-LIQ-01** | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence, meaning it's illiquid and the lock-up isn't disclosed. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" (An investment period implies calls.) | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| Q-GP-04 (`GEN-04`) | "How have your headcount and deal-monitoring capacity grown alongside AUM?" Workouts are a skilled job (`01`). | AUM multiplied while the team stayed flat; no named asset manager or workout lead. |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

`HML-02` and `HML-05` are cleared and have no `04` question. `GEN-09`, `GEN-10` and the equity exit questions don't apply to a lender's LP position.

---

## 9. Diligence Checklist

- **PPM / LPA / subscription docs:** full fee definitions (management-fee basis, carry, hurdle, high-water mark), investment-period length and fund term, redemption gates, key-person clause, leverage limits.
- **Regulatory and background:** SEC Form ADV Part 2 if the manager is an RIA (fee schedule, `02` provenance), Form D filing, SEC/FINRA/state enforcement search, court and litigation search on principals, state lending-license status where required.
- **Audited financials:** the fund's and prior funds' audited statements, auditor name, and an independent fund administrator.
- **Loan tape sample:** loan-level LTV (as-is and ARV), grade, state and metro, status, extension and modification history. Recompute the 68% / 72%, 3.1% and 92% yourself.
- **Valuation and lien checks:** how as-is and ARV values are set (third-party appraisal vs BPO vs internal), and title or lien confirmation that a sample of loans are first-lien.
- **Workout evidence:** two or three realized foreclosures or REO sales from 2022–23, with timelines and net recoveries.
- **LP references:** existing LPs, especially from a fund that has fully wound down, on actual distributions vs target.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Why.** The core credit story can be underwritten from what's disclosed, and it reads well. 68% LTV on *as-is* value is more conservative than `01`'s typical 65–75% on *ARV*. The book is diversified (12 states, no metro over 15%). The default and recovery history (3.1% / 92%, about 25 bps/yr of implied loss 🟡) covers both recent stress periods. The fee stack that is disclosed is in range and steps down. A 9% net target clears HYG by ≈417 bps and the 3-month T-bill by ≈476 bps, against a ~300–400 bps illiquidity hurdle 🟢. The gaps don't hide the return story, so they become conditions rather than a pass. No RED fired.

**Biggest swing factor: loss severity and workout time in a regional housing downturn.** A debt fund's upside is capped. In the bear case (defaults about 3×, 75% recovery, 12-month workouts) net falls to ≈5.8%, and the illiquidity premium is gone 🔴. Everything depends on whether the 3.1% / 92% history holds up once it's measured by dollars, counts extended loans, and nets out workout costs.

**Conditions (all must clear):**
1. A full fee schedule shows 9% net is reachable from a credible gross. In particular, any performance fee doesn't need a ≈12.7% gross book, and points and default interest go to the fund (Q-FEE-01, Q-FEE-02).
2. The default and recovery basis is defined and backed by audited statements or a loan tape, with workout timelines (Q-RISK-05).
3. The 68% vs 72% LTV definitions reconcile (Q-RISK-04).
4. Realized net-to-LP returns from prior funds are provided (Q-GP-02).
5. Fund-level leverage is none or modest and disclosed (Q-RISK-06), and the sponsor's background check is clean (Q-GP-03).
6. Fund term, lock-up and distribution policy are confirmed (Q-DIST-01, Q-LIQ-01).

**Who it suits:** an income-focused LP who can lock up capital for the fund term (likely 3–5 yr, still unconfirmed), wants senior-secured real-estate credit rather than equity, and accepts that the upside is the coupon. **Not for** an LP who needs liquidity or equity-like upside.

**What would have to be true:** 9% is net of *all* fees and expected losses, the loss history holds on a dollar-weighted basis that counts extended loans, and the yield isn't coming from undisclosed fund-level leverage.
