# Eval fixture 03
*Iteration-18 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal Screen: Senior-Secured Bridge Loan Fund

**Verdict: Pursue with conditions.** The credit disclosures are better than most bridge funds offer: as-is LTV, default and realized recovery through 2020 and 2022–23, real diversification, and a fee step-down. A 9% net target clears HYG plus the illiquidity hurdle, but only by a narrow margin. What's missing is the rest of the fee stack, the basis for the 9%, and everything about the sponsor.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Hard Money / Bridge Loan | 🟢 |
| Deal type | Hard money / bridge debt fund (senior secured) | 🟢 |
| Sponsor | Not stated | — |
| Geography | 12 states; no single metro over 15% | 🟢 |
| Minimum investment | Not stated | — |
| Hold / lock-up (fund term) | Not stated. The fee step-down implies a closed-end fund with an investment period, length not stated. `01` norm: 3–5 yr fund commitment | 🟡 |
| Loan duration | Not stated (`01` norm: 6–18 months per loan) | — |
| Raise / fund size | Not stated | — |
| Claimed return | 9% net target to LPs. Not stated whether that is a current-pay yield or an IRR, or whether it is after credit losses | 🟢 / basis 🔴 |
| Portfolio LTV | 68% on as-is value; 72% on ARV | 🟢 |
| Credit history | 3.1% historical default rate; 92% realized recovery, including 2020 and 2022–23 | 🟢 (basis not stated) |
| Loan grading | A–D grades. The sponsor discloses the grade mix, but you didn't include it here | 🟢 / mix not seen |
| Fees | 1.5% management fee, stepping down to 1.0% after the investment period. Nothing else stated | 🟢 |
| Fund-level leverage | Not stated | — |
| GP co-invest | Not stated | — |

---

## 2. Return Stress-Test

The deal states a net-to-LP target, so this compares net against net. No gross figure was given.

| Case | Net to LP | Swing assumptions | Over HYG (4.83% 10yr) | Clears ~300–400bps hurdle (3–5 yr lock-up)? |
|---|---|---|---|---|
| Bull | ≈9.5% 🟡 | Default interest and late fees go to the fund; fast loan turnover re-earns points; full deployment | ≈467bps | Yes |
| Base | 9.0% 🟢 (target) | Credit performance in line with history (3.1% default, 92% recovery) | ≈417bps | Yes, just above the top of the band |
| Bear | ≈7.75% 🟡 | Default rate doubles to ~6.2%, recovery falls to ~80%, workouts tie up non-accruing capital | ≈292bps | **No.** Thin or fails: the lock-up is not compensated |

**The three swing assumptions:**
1. **Default rate and how "default" is defined.** A bridge book can hold its default rate low by extending or modifying loans that can't repay at maturity. A loan that gets extended doesn't count as a default even though the borrower's takeout (sale or refi) failed. Not stated whether 3.1% is annual or cumulative, by loan count or by principal, or whether it includes extensions. 🔴
2. **Loss severity and workout time.** At the stated figures, expected annual loss ≈ 3.1% × (1 − 0.92) ≈ **25bps** 🟡, if 3.1% is an annual rate. If it's cumulative, the annual drag is lower. In the bear case it's 6.2% × 20% ≈ 124bps, about 100bps more. Recovery time matters too: a 100% principal recovery that takes 18 months still costs the LP that capital's coupon for the whole period.
3. **Deployment and fee basis.** If the 1.5% fee is charged on committed capital while the book is only partly deployed, the effective drag on invested capital is higher (e.g. 1.5% ÷ 80% deployed ≈ 1.9%). 🟡

**Benchmark** (`scripts/benchmark_comparator.py`, deal type `hard-money`; comparator data as of 2026-06-30, Treasuries as of 2026-09-24):
- **vs HYG:** the claimed 9.0% net exceeds HYG's 4.83% 10yr by ≈417bps. Lock-up isn't disclosed, so I used `01`'s 3–5 yr fund norm (🔴 assumed). For that lock-up the illiquidity hurdle is ~300–400bps, so the deal **clears, but only just above the top of the band**. If the fund turns out to be open-ended with short redemption windows (≤1 yr), the hurdle drops to ~200bps and it clears comfortably.
- **vs duration-matched Treasury:** 9.0% is ≈476bps over the 3-month bill (4.24%) and ≈413bps over the 2yr (4.87%). That sits inside `05`'s 315–575bps hard-money credit-plus-illiquidity band. You are being paid for credit risk and for illiquidity on top, not just one of them.
- **Margin of safety is thin.** About 100–125bps of extra credit loss or fee drag turns "clears" into "fails." The spread is necessary, not sufficient: dispersion (`05`, Preqin note) means a median outcome sits below the marketed figure.

---

## 3. Where LP Returns Come From

| Source | Share | Tag |
|---|---|---|
| Loan coupon interest (current income) | Dominant | 🟡 (standard for the type; coupon not disclosed) |
| Origination points | Unknown. Depends on whether the fund or the GP keeps them | 🔴 |
| Default interest / late fees | Small; should go to the fund (`02`) | 🔴 |
| Exit / terminal value | None. Debt has no terminal-value upside | 🟢 |
| Fund-level leverage | Unknown. Not disclosed | 🔴 |

- **Not exit-dependent in the equity sense.** There's no exit cap or terminal value, so `GEN-08` and `EQUITY-06` don't apply. In a bridge fund, the "exit risk" sits with the borrower: each loan is repaid only if the borrower can sell or refinance at maturity. That is the specific failure mode. When the refi market froze in 2022–23, bridge books saw extensions and defaults rise. This fund says its history covers that period, which is the strongest point in the pitch. Confirm it on a principal-weighted basis that counts extensions (Q-RISK-05).
- **Leverage share can't be determined.** If the fund borrows on a credit facility, part of the 9% is leverage on the loan book rather than loan yield. The rule 4 financing-story test (`GEN-07`) can't be run without that number. It goes to a must-ask (Q-DS-02), not a flag. 🔴
- **Read on the stated facts:** this is an income story, not an exit or leverage story. There is no >60% exit- or leverage-driven finding.

---

## 4. Fee Stack Summary

| Fee (`02` hard money / bridge inventory) | This deal | `02` typical | Status |
|---|---|---|---|
| Fund management fee | 1.5% → 1.0% after investment period | 1–2% of AUM, annual; aggressive >2.5% | 🟢 In range; step-down present |
| Basis of management fee (committed / invested / AUM) | Not stated | — | 🔴 Gap |
| Performance fee / carry | Not stated | 10–20% above 5–8% hurdle; aggressive >25% or no hurdle | 🔴 Gap |
| Servicing fee | Not stated | 0.25–0.5% of loan balance, annual | 🔴 Gap |
| Origination points (borrower-paid) | Not stated, including who keeps them | 1–3 points | 🔴 Gap |
| Late fees / default interest | Not stated | Should go to the fund, not a GP "workout fee" | 🔴 Gap |
| Wind-down / liquidation fee | Not stated | 0.5–1% of remaining AUM | 🔴 Gap |
| Admin / IR / K-1 | Not stated | 0.1–0.5% or fixed $/LP | 🔴 Gap |

**Gross-to-net drag from disclosed fees: 150bps/yr during the investment period, falling to 100bps/yr after the step-down.** The blended figure lands between those two depending on how long the investment period is, which wasn't stated. (`scripts/fee_drag_calculator.py`: fund management fee only, every undisclosed fee passed as `0`, no carry. Gross back-solved to 10.5% and 10.0% respectively to land on the 9% target. The hold input of 4 yrs is ASSUMED but doesn't change recurring-only drag.)

**Key finding: the full drag can't be computed from what was disclosed.** On the disclosed fees alone, a 9% net implies a gross of only ~10.5% (plus ~25bps of expected credit loss, so ~10.75%). `01` says gross of 11–13% is common for the type. That leaves roughly **25–225bps of the typical gross-to-net gap unexplained** by anything disclosed. 🟡 Either the fund runs at the low end of gross yield, or there are fee layers you haven't been shown.

*Illustration only (🔴 assumed inputs, not used for the verdict):* a full `02`-typical stack (1.5% management, 0.35% servicing, 15% carry over a 7% hurdle) on a 12% gross gives **264bps/yr total drag and ≈9.36% net**. The 9% target fits a lean fund on ~10.5% gross just as well as a fully-stacked fund on ~12% gross. In the second case the GP takes a larger share of every point of yield above the hurdle. Only the full fee schedule tells you which one this is.

---

## 5. Red Flags

**RED:** None fired on the stated terms.

**YELLOW**
- **`GEN-16`: Fee disclosure incomplete** (partial, so YELLOW rather than RED). 🟢 Only the management fee is disclosed. `02`'s hard-money inventory also lists performance fee, servicing, origination points, default interest and wind-down, and none of them are addressed. Your exposure: undisclosed fees are still paid, and up to ~225bps of the gross-to-net gap is unaccounted for (§4). Who keeps the origination points and the servicing fee is also the affiliate question (`GEN-06`, not fired: affiliation not stated). → Q-FEE-01, Q-FEE-02.
- **`GEN-11`: Distribution timing not disclosed.** 🟢 A 9% net target with no distribution schedule, and no statement of whether it's a current-pay yield or an IRR that includes reinvestment. A debt fund's J-curve is shallow, so the weight here is low. The question is whether you're paid monthly or quarterly in cash, or whether the 9% depends on compounding. → Q-DIST-01.

**Can't assess yet: disclosure absent, so these are must-asks, not flags** (none fired on assumed facts):
- `GEN-01` co-investment → Q-GP-01. `GEN-02` regulatory / litigation history → Q-GP-03. `GEN-05` / `GEN-14`: no realized net-to-LP track record from prior funds was cited, and the 9% is a target → Q-GP-02. `GEN-07`: fund-level leverage is undisclosed. `CREDIT-01` describes this mechanism for credit funds; under this deal type's `GEN-` prefixes it's a `GEN-07` question → Q-DS-02. `GEN-13`: no downside case shown → Q-DS-03. `GEN-04` team scale vs AUM → Q-GP-04.

**Hard-money flags cleared on stated terms** (cited so the clearance is visible):
- **`HML-01` not fired.** As-is LTV is disclosed (68%). One reconciliation item: LTV on ARV (72%) is *higher* than LTV on as-is (68%). With the same loan amount in the numerator, that would mean ARV is below as-is value, which contradicts the renovation thesis. The likely explanation is that ARV-LTV uses the total commitment including the unfunded rehab holdback, while as-is LTV uses the funded balance. 🟡 Confirm which denominators and numerators are used. → Q-RISK-04.
- **`HML-02` not fired.** 12 states, no metro over 15%. 🟢
- **`HML-03` / `HML-04` not fired.** Both default and realized recovery are disclosed, including through 2020 and 2022–23. 🟢 The basis is unknown (annual vs cumulative, count vs principal, extensions included or not), and the workout timeline is missing. That is a residual `01` essential-disclosure gap (foreclosure process), so `GEN-17` stays unfired and the gap routes to a condition. → Q-RISK-05.
- **`HML-05` not fired.** A management-fee step-down is present. 🟢 → basis confirmed via Q-FEE-01.

**Cluster note:** no financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`). The two YELLOWs are both disclosure gaps about the economics, not a defect in the credit.

---

## 6. Missing Disclosures

Measured against the `01` Hard Money essentials and the `02` hard-money fee inventory:

**`01` essentials.** Most are present: as-is and ARV LTV, default history, recovery rate, geographic mix, and through-cycle performance. Missing:
- Foreclosure process and average workout timeline
- Sponsor identity and history through a downturn. The credit statistics cover 2020 and 2022–23, but who the sponsor is, years lending and AUM aren't stated

**`02` fee items not stated:**
- Performance fee / carry and hurdle
- Servicing fee
- Origination-point retention
- Default-interest / late-fee treatment
- Wind-down fee
- Admin / IR
- Management fee basis (committed vs invested vs AUM)
- Investment period length, which sets the blended fee

**Return basis:**
- Whether the 9% net is after all fees and after credit losses
- Current-pay yield vs IRR; whether distributions are cash or reinvested
- Gross portfolio yield / weighted-average coupon

**Structure:**
- Fund-level leverage / credit facility
- Lien position (first lien implied by "senior secured," not confirmed)
- Loan count and average loan size
- The A–D grade mix itself (the sponsor discloses it; it isn't in this summary) and default rate by grade

**LP terms:**
- Minimum investment
- Fund size
- Lock-up, fund term, redemption terms and gates
- Capital-call schedule

**GP alignment:**
- Co-investment
- Realized net-to-LP returns of prior funds
- Regulatory history

**ASSUMED inputs in this screen:**
- Lock-up 3–5 yrs (benchmark hurdle)
- Hold of 4 yrs (fee calculator; no effect on drag)
- Back-solved gross of 10.0–10.5%
- Bear-case default and recovery figures

---

## 7. GP Alignment

- **Co-investment:** not stated. Unverified. 🔴
- **Track record:** the credit statistics (3.1% default, 92% *realized* recovery through 2020 and 2022–23) are realized-loss data. That's meaningful and better than marks. 🟢 But no **realized net-to-LP return** of any prior fund is cited, and the 9% is a target. Under rule 5, the return track record is **unverified**. 🔴
- **Waterfall alignment:** unknown. The performance fee and hurdle aren't disclosed, so you can't tell whether the GP earns more only after LPs get a hurdle return. 🔴
- **Affiliate fees:** unknown. If the GP or an affiliate originates and services the loans and keeps the points and servicing fee, the GP earns on volume whatever happens to LP returns (`GEN-06`, not fired). 🔴
- **Structural positive:** the management-fee step-down after the investment period is LP-favorable and standard practice (`02`). 🟢

---

## 8. Questions for the GP

**Must-ask**

| # | ID (flag) | Question | Bad-answer signal |
|---|---|---|---|
| 1 | **Q-FEE-01** (`GEN-16`, fired) | "Can you provide the complete fee schedule and the full distribution waterfall?" Specifically: performance fee and hurdle, servicing fee, who keeps origination points and default interest, management-fee basis, and investment-period length. | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees that only surface after you commit. |
| 2 | **Q-FEE-02** (`GEN-06`, escalated by `GEN-16`) | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Include the originator and the servicer. | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark offered. |
| 3 | **Q-DIST-01** (`GEN-11`, fired) | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Is the 9% a current cash yield or an IRR that includes reinvestment? | "We'll distribute when the deal supports it" with no milestones; a return quoted with no distribution timing; silence. |
| 4 | **Q-RISK-05** (`HML-03`, `HML-04`) | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Also ask: annual or cumulative; by count or by principal; do extended or modified loans count as defaults; is recovery net of foreclosure costs and accrued interest; what is the average workout timeline; what is the default rate by grade A–D. | Default rate without recovery (or the reverse); "we've never had a loss"; silence on 2022–23. Here, also: extensions treated as "performing" with no extension rate disclosed. |
| 5 | **Q-RISK-04** (`HML-01`) | "What is the average portfolio LTV on as-is value, not just ARV?" Plus: reconcile 68% as-is against 72% ARV. What numerator and denominator does each figure use? | Quotes only LTV-on-ARV; can't produce as-is LTV; "our borrowers always complete." |
| 6 | **Q-GP-02** (`GEN-05`, `GEN-14`) | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Ask for prior funds' realized net returns. | Offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. |
| 7 | **Q-GP-01** (`GEN-01`) | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms than LPs. |
| 8 | **Q-GP-03** (`GEN-02`) | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material"; blames the LP or the regulator; a search surfaces something they didn't disclose. |
| 9 | **Q-DS-02** (`GEN-07`) | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" Here that means: does the fund use a credit facility, and what is the 9% without it? | Treats the levered return as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." |
| 10 | **Q-DS-03** (`GEN-13`) | "What is the return under a bear case?" For this fund, the stresses are a doubled default rate, lower recovery, and longer workouts. | A single-point pro forma with no downside; "we underwrite conservatively" with nothing to show; a bear case that's still a gain. |
| 11 | **Q-LIQ-01** | "What are my options if I need to exit before the hold period ends?" Plus: what are the fund term, redemption windows and gates? | "A secondary market may develop"; "we'll try to accommodate"; silence, meaning illiquid with the lock-up undisclosed. |

**Nice-to-ask**

| ID (flag) | Question | Bad-answer signal |
|---|---|---|
| Q-GP-04 (`GEN-04`) | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; "we're lean and efficient" as the whole answer; no named asset manager. |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" This is relevant because the fund has an investment period. | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist

- [ ] **PPM, LPA and subscription documents.** Confirm the full fee schedule, waterfall or performance fee, management-fee basis, investment period, term, redemption gates, and how default interest and points are treated.
- [ ] **Servicing and origination agreements.** Identify affiliated parties and what they charge.
- [ ] **Loan tape (loan-level).** As-is and ARV LTV per loan, grade, state or metro, maturity, status, and extension or modification history. Recompute the 68% / 72% figures, the metro concentration, and the grade mix yourself.
- [ ] **Audited financial statements** (auditor named, unqualified opinion) for the periods covering 2020 and 2022–23. Tie the 3.1% default and 92% recovery to audited realized losses.
- [ ] **Independent fund administrator.** Confirm one exists and handles NAV, distributions and investor reporting.
- [ ] **As-is valuation sample.** Third-party appraisals or BPOs on a sample of loans to test the as-is values behind the 68%.
- [ ] **Lien verification.** Title and recorded-lien check on a sample to confirm first-lien senior position.
- [ ] **Credit facility agreement**, if any: advance rate, covenants, maturity, recourse.
- [ ] **Background and regulatory check.** SEC Form ADV (if an RIA), Form D filing, FINRA BrokerCheck, state securities regulator, and court and litigation search on the principals.
- [ ] **Existing-LP references.** Especially LPs who held through 2020 and 2022–23: were distributions paid in full and on time, and were redemptions gated?

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Why not Pass.** No RED fired, and nothing in the GP-behavior or Structural sections fires on stated terms. The fund also discloses most of `01`'s hard-money essentials: as-is LTV (so `HML-01` is cleared), default and realized recovery through both recent stress periods (`HML-03` and `HML-04` cleared), real diversification (`HML-02` cleared), and a fee step-down (`HML-05` cleared). That isn't "insufficient disclosure." The core credit story can be underwritten, and the gaps are conditions.

**Why not a clean Pursue.**
- About half the economics are unseen. Only the management fee is disclosed (`GEN-16`), and up to ~225bps of the typical gross-to-net gap is unexplained (🟡).
- The 9% target clears the HYG-plus-illiquidity hurdle by only ~17bps over the top of the 300–400bps band, at an assumed 3–5 yr lock-up.
- The sponsor, co-invest, realized fund returns and regulatory record are all unstated.

**Biggest swing factor: what sits between gross yield and your 9%.** That means the undisclosed fee layers (performance fee, servicing, who keeps the points) and whether the 9% is struck after credit losses. Second is how "default" is defined. If extensions are excluded, the 3.1% may understate stress. In the bear case (≈7.75% net, 🟡) the premium falls to ≈292bps over HYG and the lock-up is no longer compensated.

**Conditions (all must clear before committing):**
1. The full fee schedule (Q-FEE-01, Q-FEE-02) shows any performance fee within `02` norms (≤20% above a 5–8% hurdle, with a hurdle). Origination points, servicing and default interest are either retained by the fund or disclosed and benchmarked.
2. The 9% is confirmed as net of all fees *and* realized credit losses, with a stated cash distribution cadence (Q-DIST-01).
3. Default and recovery statistics are principal-weighted, audited, include extended or modified loans, and come with workout timelines and grade-level detail (Q-RISK-05). The 68% / 72% LTV figures reconcile (Q-RISK-04).
4. Fund-level leverage is either none, or disclosed with the unlevered return shown (Q-DS-02).
5. A realized net-to-LP record from prior funds, meaningful cash co-invest, and a clean regulatory search (Q-GP-02, Q-GP-01, Q-GP-03).
6. Lock-up and redemption terms fit your liquidity needs (Q-LIQ-01).

**Who it suits.** An income-oriented LP who wants senior-secured, real-estate-backed credit exposure with capped upside. They should be comfortable with a multi-year lock-up (to be confirmed), and value monthly or quarterly cash yield over equity upside. It does not suit an LP who needs liquidity, or one who expects equity-like returns: this is a ~9% instrument whose upside is the coupon.

**What would have to be true:** the fee stack is lean or market-standard and fully disclosed; the 9% is a true after-loss net; the through-cycle credit record survives an audit on a principal-weighted, extensions-included basis; and the sponsor's realized fund history and alignment check out.
