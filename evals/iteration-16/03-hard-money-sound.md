# Eval fixture 03
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

**Verdict: Pursue with conditions.** The credit story is unusually well disclosed for a hard-money pitch: as-is LTV, default and recovery through 2020 and 2022-23, geography and a fee step-down. Whether to commit turns on two things you can't see from this summary: what the rest of the fee stack is, and whether the 3.1% / 92% figures still hold up when you rebuild them from loan-level data.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Hard Money / Bridge Loan | 🟢 stated |
| Deal type | Debt fund, senior-secured bridge loans | 🟢 stated |
| Sponsor | Not stated | — |
| Geography | 12 states; no single metro over 15% | 🟢 stated |
| Minimum investment | Not stated | — |
| Hold / fund term | Not stated. An "investment period" implies a closed-end fund; the category norm is 3–5 yr at the fund level, 6–18 mo per loan (`01`) | 🟡 inferred |
| Raise / fund size | Not stated | — |
| Claimed return | 9% net target to LPs. Not stated whether that is an IRR or an annual distribution yield | 🟢 stated / basis not stated |
| Portfolio LTV | 68% as-is, 72% ARV | 🟢 stated |
| Credit history | 3.1% default rate, 92% realized recovery, including 2020 and 2022-23 | 🟢 stated, 🔴 unverified |
| Loan grading | A–D, grade mix disclosed in the materials but not included in this summary | 🟢 stated |
| Fees | 1.5% management fee, stepping down to 1.0% after the investment period. Nothing else stated | 🟢 stated |
| Distribution frequency / reinvestment | Not stated | — |
| Fund-level leverage | Not stated | — |

---

## 2. Return Stress-Test

**Benchmark (`scripts/benchmark_comparator.py`, deal type `hard-money`, 9% net, 4-yr lock-up 🟡 assumed from the 3–5 yr norm):**

- The 9% net target sits inside the category's 8–10% net range (`01`). 🟢
- **vs HYG (4.83% 10yr): ≈417 bps premium.** The illiquidity hurdle for a 3–5 yr lock-up is ~300–400 bps, so the target **clears comfortably**. A 3-yr or 5-yr term lands in the same hurdle band, so the result doesn't change.
- **vs duration-matched Treasury:** ≈476 bps over the 3-mo bill (4.24%) and ≈413 bps over the 2-yr (4.87%). That is the credit-plus-illiquidity spread you are paid. Today the Treasury is the tighter floor: the 2-yr out-yields HYG's trailing decade (`05`).
- Clearing the hurdle is necessary, not sufficient. The 9% is a **target**, and no realized net-to-LP history was given (see §7).

**Scenarios.** For a bridge fund the swing assumptions aren't exit caps or rent growth. They are (1) **default frequency**, (2) **loss severity plus workout time**, meaning recovery % and how long a defaulted loan earns nothing, and (3) **redeployment coupon**: 6–18 mo loans reprice fast, so falling short rates feed into new-loan yields within a year.

| Case | Assumptions | Est. net to LP | vs HYG / 2-yr UST | Clears 300–400 bp hurdle? |
|---|---|---|---|---|
| **Base** | Sponsor's target. Historical loss ≈ 3.1% × (1 − 0.92) ≈ **0.25% of book** is already priced in | **9.0%** 🟢 target | +417 / +413 bps | Yes |
| **Bull** | Defaults at history, rates stay elevated, fee steps to 1.0% after the investment period (≈+50 bps in those years) | **≈9.0–9.5%** 🟡 | +420–470 / +415–465 bps | Yes |
| **Bear** | Takeout market freezes again (borrowers can't sell or refi at maturity). Defaults ~3× history (≈9%), recovery 85%, ~12-mo non-accrual at ~10% coupon. Loss ≈ 9% × 15% = 1.35 pts, plus carry drag ≈ 9% × 10% = 0.9 pts | **≈6.75%** 🔴 assumed stress | ≈+190 / ≈+190 bps | **No**: the lock-up goes uncompensated |
| *Tail* | 15% defaults, 75% recovery, 18-mo workouts. Loss ≈ 3.75 pts plus carry drag ≈ 2.25 pts | *≈3%* 🔴 | Below the 3-mo bill | No; principal is likely intact but you'd have been paid less than T-bills |

**Read:** the base case is sound. LP capital survives the bear case; at 68% as-is LTV there is ~32% equity below the fund. But the *premium* doesn't survive it. The fund's value proposition rests on the credit history repeating, which is why §8 asks to verify it before anything else.

**One basis caveat, 🟡.** The loss arithmetic depends on what "3.1% default" measures: per year or cumulative, and by loan count or dollar-weighted. A per-year, dollar-weighted 3.1% is ~25 bps of annual loss. A cumulative figure is far smaller. A count-based figure could hide larger defaulted loans.

---

## 3. Where LP Returns Come From

- **Cash flow:** close to 100%. Return comes from loan coupons, plus origination points *if* those flow to the fund rather than the GP (`02`: points should flow into fund yield, and that isn't stated). 🟡
- **Exit / terminal value:** none in the equity sense. `GEN-08` (exit-dependent IRR) doesn't apply. The debt-fund analog is **borrower takeout risk**: each loan is repaid by the borrower's sale or refinance, and that is the mechanism behind the bear case above.
- **Leverage:** **unknown.** The summary doesn't say whether the fund uses a credit line or other fund-level borrowing. Fund leverage is the only way a bridge fund turns into a financing story (`GEN-07`): it would mean a ~10% gross loan book is being levered into the 9% net. At an implied gross of ≈10.0–10.5% (see §4), the 9% net looks reachable **without** leverage. That points away from a financing story, but it is unconfirmed. 🟡
- **Verdict on rules 3–4:** no exit dependence; leverage dependence can't be ruled out but there is no sign of it. No flag on stated facts.

---

## 4. Fee Stack Summary

**Gross-to-net drag from disclosed fees: ≈125 bps/yr** (range 100–150 bps). That is the 1.5% fee during the investment period and 1.0% after it, blended on an assumed even split of the fund term. The total covers **disclosed fees only**; the full stack can't be computed from this disclosure, and that gap is the finding.

`scripts/fee_drag_calculator.py`. Inputs: gross 11% 🔴 assumed (the low end of the `01` 11–13% common gross range), 4-yr hold 🔴 assumed, fund management fee 1.5 / 1.25 / 1.0. Every undisclosed fee was passed as `0`: carry, servicing, admin, one-time fees.

| Fee (`02` hard money inventory) | Typical | This fund | Drag |
|---|---|---|---|
| Fund management fee | 1–2% of AUM, annual | 1.5% → 1.0% after the investment period 🟢 | 100–150 bps/yr (≈125 blended) |
| Management-fee basis | — | **Not stated** (committed, invested or AUM, and whether it includes leverage-funded assets) | Unknown |
| Origination points (borrower-paid) | 1–3 pts per loan; should flow into fund yield | **Not stated, including who keeps them** | Unknown, possibly a negative drag (it adds yield) if the fund keeps them |
| Servicing fee | 0.25–0.5% of loan balance, annual | **Not stated** | 0 entered; 25–50 bps/yr if charged |
| Performance fee / carry | 10–20% above a 5–8% hurdle | **Not stated** | 0 entered; material if present |
| Late fees / default interest | Should go to the fund | **Not stated** | Should be 0 or positive |
| Wind-down / liquidation fee | 0.5–1% of remaining AUM | **Not stated** | 0 entered |
| Admin / IR / K-1 | 0.1–0.5% or $/LP | **Not stated** | 0 entered |

**The gap the numbers point to, 🟡 inferred.** A 9% net plus ≈125 bps of disclosed drag implies a **gross of only ≈10.25%**. That is below the 11–13% gross that `01` calls common. There are two readings, and they lead to opposite conclusions:

1. **Benign.** A conservative 68% as-is book earns lower coupons than the category average. That is consistent with the LTV, and the fee stack really is just the management fee.
2. **Adverse.** Gross is actually at the category norm (11–13%), and **≈50–250 bps of drag sits in layers nobody named**: servicing, carry, GP-retained points, admin.

The step-down **clears `HML-05`** and is a good sign. It doesn't settle which reading is right.

---

## 5. Red Flags

**RED: none fired on the stated facts.** I didn't manufacture one; the core debt-fund REDs were checked and cleared below.

**YELLOW–RED**
- **`GEN-16`, partial fee and waterfall disclosure.** Only the management fee is stated; servicing, carry or hurdle, points allocation and wind-down are silent. **LP exposure:** an estimated ≈50–250 bps/yr of unexplained gross-to-net gap (§4), with no way to tell which reading is true. It can be cured by producing the PPM fee schedule. Per `03`, it is treated as RED until answered, so it is a hard condition, not a pass. → `Q-FEE-01`. (Subsumes a probe of `GEN-06`, affiliate fee stacking: the servicer and the recipient of origination points are typically GP affiliates in this structure. → `Q-FEE-02`.)

**YELLOW**
- **LTV-definition inconsistency (unnumbered; `HML-01` family).** The 72% LTV on **ARV** is *higher* than the 68% on **as-is**. Since ARV is normally above as-is value, that can only be true if the two ratios use different numerators or populations: for example, total commitment including rehab holdback over ARV versus funded balance over as-is, or ARV computed only on the more levered rehab loans. **LP exposure:** if the 68% is funded-balance-only, the as-is cushion shrinks as holdbacks are drawn, so the real cushion at full draw is unknown. 🟡 → `Q-RISK-04`.
- **`GEN-11`, distribution timing / metric basis not disclosed.** "9% net target" with no distribution frequency, no reinvestment or DRIP terms, and no statement of whether it is an IRR or a cash yield. **LP exposure:** a 9% IRR with accrued, reinvested income isn't the same as 9% paid monthly in cash. → `Q-DIST-01`.
- **`GEN-17`, essential category disclosure partly absent.** `01` lists the foreclosure process and recovery rate as essential. Recovery is given; workout timeline and process aren't. **LP exposure:** 92% recovered after 6 months and 92% recovered after 24 months differ by roughly a year or more of zero coupon on defaulted dollars. → `Q-RISK-05`.

**Checked and cleared (stated facts answer the flag)**
- `HML-01` (LTV on ARV with no as-is): cleared, since as-is (68%) is given and sits inside the 65–75% norm. The definition question above still stands.
- `HML-02` (geographic concentration): cleared at 12 states with no metro over 15%.
- `HML-03` / `HML-04` (default and recovery not disclosed): cleared, since both are disclosed through 2020 and 2022-23. The basis and verification are open (§2, §8).
- `HML-05` (no management-fee step-down): cleared, since the fee steps down to 1.0%.

**Probed, not fired (absent, so they become must-asks rather than flags)**
- `GEN-01` co-invest: not stated → `Q-GP-01`.
- `GEN-02` regulatory or litigation history: not stated → `Q-GP-03`.
- `GEN-05` / `GEN-14` realized net-to-LP track record: the credit metrics are realized, but realized *net-to-LP returns* aren't given → `Q-GP-02`.
- `GEN-07` financing story via fund leverage: unknown → `Q-RISK-06` (asked by analogy; `CREDIT-01` sits outside this deal type's flag set).
- `GEN-13` no downside case: the sponsor gave no stress scenario; §2 supplies one → `Q-DS-03` (recast for credit).

**Not applicable:** `GEN-08`, `GEN-09`, `GEN-10`, and all `EQUITY-` / `PREF-` flags. The fund is the lender; the borrower carries the refi and maturity risk, which shows up here as default risk (§2).

**Clusters:** none. Debt funds usually fail through hidden losses plus a hidden fee drag; here losses are disclosed and fees are partly disclosed, so the open risk is the fee side, not a cluster of credit flags.

---

## 6. Missing Disclosures

Against the `01` hard-money essentials and the `02` fee inventory:

1. **Full fee stack:** servicing, performance fee or carry and its hurdle, points allocation, wind-down, admin (`02`).
2. **Management-fee basis:** committed, invested or AUM, and whether it includes leverage.
3. **Workout timeline and foreclosure process** (`01` essential).
4. **Basis of the default rate:** per year or cumulative, count or dollar-weighted, and whether extended or modified loans count as defaults.
5. **Basis of the recovery rate:** principal only or principal plus interest, and gross or net of legal and REO costs.
6. **Definitions of both LTV figures:** numerator (funded or committed) and population.
7. **The grade mix itself and the grading criteria**, especially the share and definition of **D-grade** loans in a "senior-secured" book.
8. **Realized net-to-LP return history** for prior funds or vintages.
9. **Fund term, investment-period length, liquidity and redemption terms.**
10. **Distribution frequency, reinvestment option, and whether the 9% is an IRR or a yield.**
11. **Fund-level leverage.**
12. **Sponsor identity, co-invest, minimum, fund size.**
13. **Valuation method** for as-is and ARV (appraisal, BPO or internal).

Most of these are residual gaps in an otherwise underwritable credit story. Essential disclosures aren't *substantially* absent, so this doesn't qualify as "Pass as presented, insufficient disclosure."

---

## 7. GP Alignment

- **Co-invest:** not stated, so unverified. 🔴 Whether it is cash, pari-passu and at the same fee load is unknown.
- **Track record:** the default and recovery data are **realized** credit outcomes, a real positive, but **self-reported and unverified** 🔴. No realized **net-to-LP** return history was given. Hitting a 9% target in past vintages is undemonstrated.
- **Waterfall and carry:** not stated. If there is a performance fee, the hurdle, catch-up and high-water mark decide alignment (`02`).
- **Affiliate fees:** not stated. The servicer's identity and who keeps the borrower origination points are the two places a bridge-fund GP earns regardless of LP outcome (`GEN-06`).
- **Structural positive, 🟢:** the management-fee step-down is LP-favorable and fairly uncommon in retail hard-money funds.

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 1 | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Ask specifically for: the 3.1% per year or cumulative, count or dollar-weighted; whether extended or modified loans count; recovery on principal or principal plus interest, net of workout costs; average workout timeline | Default rate without recovery basis; "we've never had a loss"; extensions and modifications treated as performing; no timeline; silence on 2022-23 cohorts | `Q-RISK-05` (`HML-03`, `HML-04`, `GEN-17`) |
| 2 | "What is the average portfolio LTV on as-is value, not just ARV?" Ask specifically why 72%-on-ARV exceeds 68%-on-as-is, what numerator each uses, and what the as-is LTV is at full holdback draw | Can't reconcile the two figures; as-is quoted on funded balance only with undrawn holdbacks left out; "our borrowers always complete" | `Q-RISK-04` (`HML-01`) |
| 3 | "Can you provide the complete fee schedule and the full distribution waterfall?" Include servicing, carry or hurdle, who keeps origination points, late fees and default interest, wind-down | "Standard market fees"; "the PPM has it" without producing it; points or default interest going to the GP rather than the fund | `Q-FEE-01` (`GEN-16`) |
| 4 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Escalated from nice-to-ask because `GEN-16` fired | "All arm's-length" without naming the servicer; affiliate servicing fee undisclosed | `Q-FEE-02` (`GEN-06`) |
| 5 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Here, realized net returns by prior fund or vintage | Only loan-level coupon or gross yield; "most loans are still performing"; can't separate realized from current marks | `Q-GP-02` (`GEN-05`, `GEN-14`) |
| 6 | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest via fee waiver; a token amount on better terms | `Q-GP-01` (`GEN-01`) |
| 7 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a search turns up something they didn't disclose | `Q-GP-03` (`GEN-02`) |
| 8 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Here: distribution frequency, cash vs reinvested, and whether the 9% is an IRR or a yield | An IRR quoted with no distribution timing; "we distribute when the book supports it" | `Q-DIST-01` (`GEN-11`) |
| 9 | "What are my options if I need to exit before the hold period ends?" Include fund term, redemption gates, extension rights | "A secondary market may develop"; the lock-up isn't disclosed | `Q-LIQ-01` |
| 10 | "What is the return under a bear case?" Recast for credit: defaults at 2–3× history, a frozen borrower-takeout market, rates down 150 bps on redeployment | "We underwrite conservatively" with no number; a bear case that still shows 9% | `Q-DS-03` (`GEN-13`) |

**Nice-to-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 11 | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" Asked by analogy with credit funds | Won't state it; a credit line described as "just for timing" with no cap | `Q-RISK-06` (`GEN-07` probe) |
| 12 | If a performance fee exists: "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Hurdle below 5%, or no hurdle; soft hurdle with 100% catch-up | `Q-FEE-04` |
| 13 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" Relevant to a 12-state footprint | AUM up, team flat; no named asset manager or workout lead per region | `Q-GP-04` (`GEN-04`) |
| 14 | "When will K-1s be delivered each year?" | A history of extensions | `Q-LIQ-02` |

---

## 9. Diligence Checklist

- [ ] **PPM / LPA:** the full fee schedule, carry or hurdle, points allocation, management-fee basis, fund term, redemption and gate terms, leverage limits.
- [ ] **Loan tape:** loan-level LTV (as-is and ARV, funded and committed), grade, state and metro, origination date, maturity, extension and modification history, default status. Recompute the 3.1% and 92% yourself.
- [ ] **Audited financials** for the fund and prior vintages; confirm the auditor is independent and the fund administrator is third-party.
- [ ] **Valuation method** behind the as-is and ARV figures: independent appraisal, BPO or internal estimate.
- [ ] **Background and regulatory:** SEC Form ADV, if an RIA, for disclosed fee schedules and disciplinary history; state lending licenses; litigation search on the principals.
- [ ] **Servicer:** identity, affiliation, fee, and its default and REO handling process.
- [ ] **LP references** from a prior vintage that lived through 2022-23: distributions paid as projected or not.
- [ ] **Grade-mix document:** the share of D-grade loans and what qualifies a loan as D in a senior-secured book.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** On stated facts this is a better-than-typical retail bridge fund pitch. It discloses as-is LTV (68%, inside the 65–75% norm), so the most important debt-fund flag, `HML-01`, is cleared. It gives *both* halves of the loss picture (`HML-03` / `HML-04`) across two stress periods. It is diversified (`HML-02` cleared). It steps its fee down (`HML-05` cleared). The 9% net target is in-category and clears both HYG (+417 bps) and the 2-yr Treasury (+413 bps) by more than the ~300–400 bps lock-up hurdle. No RED fires, and nothing on the stated terms is structurally uncurable.

**Biggest swing factor: whether the credit history is what it looks like.** The case rests on 3.1% × 8% ≈ 25 bps of loss repeating. Under a plausible bear case (§2), net falls to ≈6.75% and the illiquidity premium disappears. The close second is the **undisclosed fee stack** (`GEN-16`): the implied ≈10.25% gross is either a conservative book (good) or ≈50–250 bps of drag nobody has named (bad).

**Conditions to move forward:**
1. A complete fee schedule shows no material undisclosed layer: carry with a hurdle of at least 5%, servicing at 50 bps or less, origination points and default interest flowing to the fund (`Q-FEE-01`, `Q-FEE-02`).
2. The default and recovery figures reconcile on a dollar-weighted basis, with extensions disclosed, workout timelines given and 2022-23 cohorts shown (`Q-RISK-05`).
3. The 72%-ARV / 68%-as-is inconsistency is explained, and as-is LTV at full draw stays in the 65–75% range (`Q-RISK-04`).
4. A realized net-to-LP history exists for at least one prior vintage (`Q-GP-02`), and there is a clean regulatory record (`Q-GP-03`).

**Who it suits:** an income-oriented LP who can lock capital up for the fund term (expected 3–5 yr, not stated), and who wants senior-secured real-estate credit at roughly 400+ bps over Treasuries. They should be accepting that the upside is capped at the coupon and that the downside is a premium squeeze more than a principal loss.

**What would have to be true:** the 3.1% / 92% figures survive loan-level rebuilding, the fee stack holds total drag near the disclosed ≈125 bps, and the fund isn't using leverage to reach 9%. If any one fails (the fee stack hides 150+ bps, the recovery excludes extended loans, or the GP can't reconcile the LTV figures), re-screen. A refusal to produce the fee schedule or the loan tape would turn this into a Pass.
