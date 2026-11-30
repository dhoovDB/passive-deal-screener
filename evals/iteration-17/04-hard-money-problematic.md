# Eval fixture 04
*Iteration-17 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF).*

**Verdict: Pass as presented — insufficient disclosure.** Four facts (11% net target, 70% LTV with no stated basis, fix-and-flip, Phoenix metro) and one unquantified claim ("never had a loss") are not enough to underwrite a bridge fund's core return story: the collateral cushion, the default and recovery history, and the fee stack between gross book yield and the 11% net are all missing. Nothing on the stated terms is disqualifying. Re-screen once the list in §10 is answered.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Hard Money / Bridge Loan (residential fix-and-flip lending) | 🟢 |
| Deal type | Hard money / bridge debt fund (LP is a lender, not an equity holder) | 🟢 |
| Sponsor | Not stated (unnamed "experienced team") | 🟢 |
| Geography | Phoenix metro, single metro | 🟢 |
| Minimum investment | Not stated | 🟢 |
| Hold / fund term / lock-up | Not stated (`01` typical: 6–18 mo per loan, 3–5 yr fund commitment) | 🟢 absent |
| Raise / fund size / loan count | Not stated | 🟢 absent |
| Claimed return | "Target 11% net." A target, not a realized figure; net of what (fees? credit losses?) not stated | 🟢 |
| Leverage on collateral | 70% LTV, **basis not stated** (as-is vs ARV) | 🟢 stated / basis 🟡 |
| Lien position | Not stated (`01` assumes senior secured for this class) | 🟢 absent |
| Fund-level leverage | Not stated | 🟢 absent |
| Fees | Not stated | 🟢 absent |
| Track record | "We've never had a loss." No figures, no history length, no AUM, no realized returns | 🟢 claim / 🔴 unverifiable |

## 2. Return Stress-Test

**Swing assumptions (bridge-fund specific):** (1) **default rate** on the loan book, (2) **loss severity**, which is set by the real as-is LTV, not the quoted 70%, and (3) **ARV realization**: whether the flip sells at the after-repair value the loan was sized on, including foreclosure and resale time when it doesn't.

**Against the category norm.** `01` puts hard money / bridge net-to-LP at **8–10%**, with **11–13% gross before fees common**. This deal's 11% *net* target sits ~100 bps above the top of the category net range and at the bottom of the category *gross* range 🟢. Something has to pay for that: higher-risk loans (higher rates or points), a thinner fee stack, fund-level leverage, or a "net" figure that is not net of credit losses. The deal doesn't say which 🟡.

| Case | Net to LP | What has to happen | vs HYG (4.83%) | Read (3-yr lock-up 🔴 assumed) |
|---|---|---|---|---|
| Bull | 11.0% (target) | Target delivered, credit losses ≈ 0 | +617 bps | Clears comfortably (hurdle ~300–400 bps) |
| Base (category) | 8.0% | Book performs at `01`'s category net, or ~300 bps/yr of credit loss against the target (e.g. 10% of loans default at 30% severity) 🔴 | +317 bps | Clears, thin, lower half of the hurdle band |
| Bear | 6.0% | ~500 bps/yr of credit loss (e.g. 10% default at 50% severity, plausible if the 70% is on ARV and as-is LTV is near 100%; see `HML-01`) 🔴 | +117 bps | Thin / fails the illiquidity hurdle |

`benchmark_comparator.py --deal-type hard-money`: at 11% net the implied premium is **617 bps** over HYG and **676 bps** over the 3-month Treasury (4.24%). The verdict is "clears comfortably" at a 1-, 3- or 5-year lock-up 🟢 (script). `05`'s category band for hard money is ≈315–575 bps over the 3mo–2yr bill, so this target asks for more spread than the category typically earns. That is either GP skill or more risk, and nothing disclosed tells you which. **Clearing the comparator is necessary, not sufficient**, and here it rests entirely on an unverified target. The bear-case inputs are illustrative 🔴 because the deal discloses no default or recovery data to stress (`GEN-13`, no downside case).

**Lock-up:** not stated, so the hurdle tier is assumed 🔴. The verdict doesn't move across 1–5 years at 11%, but it does at 6–8%.

## 3. Where LP Returns Come From

- **Cash flow (contractual interest + borrower-paid origination points):** on its face, a bridge fund's return is income, not exit. The equity exit-dependence test (`GEN-08`, >60% from terminal value) doesn't apply in its equity form 🟡.
- **Where the exit risk actually sits:** in the default tail. When a flipper defaults, the LP's recovery is a forced sale of a partially renovated house. That is an exit bet on ARV realization, and its size depends on the as-is LTV the deal didn't disclose (`HML-01`, `HML-04`) 🟡.
- **Leverage:** fund-level leverage is not disclosed. An 11% net target above the 8–10% category range is the pattern `03` describes for a modest loan-book yield levered into a marketable LP IRR (`GEN-07`, financing story; the credit-fund analog is `CREDIT-01`). Not fired: the leverage share **can't be computed from this disclosure** 🔴, so it routes to a must-ask (Q-DS-02).
- **Unlevered overlay:** not applicable as an NCREIF NPI comparison, because this is debt. The equivalent test is unlevered loan-book yield vs. the 11% LP net.

## 4. Fee Stack Summary

**Gross-to-net drag: not computable. No fee is disclosed (`GEN-16`).** The 0 bps below is not a real result; it is what the disclosed stack adds up to.

`fee_drag_calculator.py` (all undisclosed fees passed as 0; hold ASSUMED 7 yrs by script default, which doesn't matter at zero fees): gross 11.00% → net 11.00%, **0 bps disclosed drag**.

Illustrative only, using `02`'s typical hard-money stack 🔴 (3-yr hold assumed):

| Scenario (`02` typical) | Gross book yield | Net to LP | Drag |
|---|---|---|---|
| 1.5% fund mgmt + 0.25% servicing, no performance fee | 13.0% | 11.25% | 175 bps/yr |
| Same + 15% performance fee over 6% hurdle, no catch-up | 13.0% | 10.21% | 279 bps/yr |

**Read:** with typical fees, an 11% net needs roughly **12.75–13.8% gross** from the loan book, which is at or above the top of `01`'s common 11–13% gross range, before any credit losses 🟡. Either the book is priced aggressively (higher-risk borrowers) or the fees are thinner than typical. Both are answerable, and neither is disclosed.

Fee lines `02` says this deal type carries, all **undisclosed**:
- **Origination points (borrower-paid, 1–3 typical):** do they flow to the fund or to the GP? Under 1 point is a yield flag. Points kept by the GP are an affiliate fee layer (`GEN-06`).
- **Fund management fee (1–2% of AUM typical; >2.5% aggressive):** is there a step-down (`HML-05`)?
- **Servicing fee (0.25–0.5% typical; >1% aggressive).**
- **Performance fee / carry (10–20% over a 5–8% hurdle; no-hurdle is aggressive).**
- **Late fees / default interest:** these should accrue to the fund. Check that none are diverted into a GP "workout fee."
- **Wind-down / liquidation fee (0.5–1% typical).**
- **Feeder / fund-of-funds layer:** if accessed through a wrapper, add 50–150 bps (`02`). Not indicated here.

## 5. Red Flags

**RED**
- **`HML-01` — LTV quoted with no as-is basis (RED, 🟡 inferred basis).** "70% LTV" with no basis, on fix-and-flip loans where `01` says the convention is to quote on ARV. On ARV, 70% can be 100%+ of current value, which leaves **no equity cushion if the renovation or the flip fails**. The LP's loss severity on every default depends on this number. Treat as RED until the as-is LTV is produced.
- **`GEN-14` — No realized track record cited (RED, 🟢 absent).** "We've never had a loss" is the entire track record: no realized exits, no net-to-LP returns, no history length, no vintage. Rule 5 applies: no realized track record means no track record. (`GEN-05` isn't fired because no IRR of any kind was cited. Its probe still travels with Q-GP-02.)

**YELLOW–RED**
- **`HML-03` — Default rate not disclosed (🟢).** "Never had a loss" is not a default rate. A fund can have frequent defaults and still report zero *realized* loss.
- **`HML-04` — Recovery rate not disclosed (🟢).** Without default *and* recovery, realized loss is unknowable. `03`: a 2% default rate at 40% recovery is worse than 5% at 90%. "Never had a loss" is also, word for word, a listed bad-answer signal for Q-RISK-05. The pitch leads with the dodge. A zero-loss record can mean (🟡, each to be ruled out): defaults fully recovered through foreclosure (good, but show it); troubled loans extended or carried as REO at par (unrealized losses); a history too short to include 2020 and 2022–23; or losses absorbed by the GP or affiliates outside the fund.
- **`GEN-16` — No fee or waterfall disclosure (🟢).** Gross-to-net drag can't be computed (§4).
- *(`GEN-15` missing financials, i.e. no loan tape or fund financials, is subsumed under `GEN-17` below and cited here for completeness.)*

**YELLOW**
- **`HML-02` — Geographic concentration (🟢 stated).** The whole book is one metro. One local housing downturn hits default rate, ARV realization and resale time together, with nothing to offset it.
- **`GEN-17` — Essential category disclosure absent (🟢).** `01`'s hard-money essentials (as-is and ARV LTV, default history, foreclosure process and recovery, sponsor history through a downturn) are all absent.
- **`GEN-11` — No distribution schedule (🟢 absent).** A return target with no stated distribution cadence (monthly/quarterly income vs. accrual) or reinvestment policy.
- **`GEN-13` — No downside case (🟢 absent).** A single-point "target 11%" with no sensitivity to default or loss severity.
- **`GEN-03` — Substance-light materials (🟡).** "Experienced team" and "never had a loss" stand in for underwriting detail and actuals.

**Clusters**
- **Credit-quality blind spot: `HML-01` + `HML-03` + `HML-04` (+ `GEN-17`).** The LP can't see the cushion, the default frequency or the loss given default, which are the three inputs to a debt fund's realized return. Per `03`, a YELLOW cluster reads as RED.
- **Unverified-record cluster: `GEN-14` + `GEN-03`.** The only performance evidence is an assertion.

**Probed, not fired (absent, not adverse):** `GEN-01` (co-invest unknown), `GEN-02` (regulatory history unknown), `GEN-06` (affiliates/points unknown), `GEN-07` / `GEN-08` (§3), `HML-05` (fee step-down unknown). `CREDIT-01` (fund leverage) is a credit-fund flag, cited only as the analog behind the `GEN-07` probe. `GEN-09` / `GEN-10` / `EQUITY-07` are not applicable: no fund-level debt is stated, and a bridge loan's usual term is not a refi need.

## 6. Missing Disclosures

Against `01` (hard money essentials) and `02` (hard money fee inventory):
1. **As-is LTV**, and the basis of the quoted 70% (`01` essential).
2. **Default rate history**, including 2020 and 2022–23 (`01` essential).
3. **Foreclosure process and realized recovery rate / workout timeline** (`01` essential).
4. **Sponsor history through a downturn**: years operating, vintages lent through (`01` essential).
5. **Full fee schedule**: management fee and step-down, servicing, performance fee and hurdle, who keeps origination points, late-fee and default-interest treatment, wind-down fee (`02`).
6. **Whether "11% net" is net of all fees *and* credit losses**, and whether it is a target or a realized trailing figure.
7. **Fund term, lock-up, redemption / withdrawal terms and gates.**
8. **Distribution schedule and reinvestment policy.**
9. **Fund-level leverage** (credit line or warehouse facility), and whether the 11% is levered.
10. **Portfolio composition**: fund size, loan count, average and largest loan, sub-market mix within Phoenix, borrower concentration, lien position. (`01` lists loan count / size as private-credit essentials, and the same logic applies here.)
11. **Sponsor identity, GP co-investment, minimum investment, raise size.**
12. **Realized, net-to-LP track record**, and the loan tape behind "never had a loss."

## 7. GP Alignment

- **Co-invest:** Not stated. Cash amount and pari-passu terms unknown (`GEN-01` probe).
- **Track record:** **Unverified.** One unquantified claim ("never had a loss"). No realized net-to-LP returns, no default/recovery data, no length of record, no evidence of lending through 2020 or 2022–23 (`GEN-14`; `GEN-05` probe).
- **Waterfall / performance fee:** Not stated, so alignment can't be assessed. A performance fee with no hurdle would be aggressive (`02`).
- **Affiliate fees:** Not stated. In this deal type the usual affiliate layers are origination points retained by the GP, servicing, draw inspections and REO / workout management (`GEN-06` probe).
- **Regulatory / litigation history:** Not stated (`GEN-02` probe).

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the dodge) | 03 ref |
|---|---|---|---|
| Q-RISK-04 | "What is the average portfolio LTV on as-is value, not just ARV?" | Quotes only LTV-on-ARV; can't produce as-is LTV; "our borrowers always complete." | HML-01 |
| Q-RISK-05 | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | Default without recovery (or vice versa); **"we've never had a loss"** (already given, so press for the loan-level data behind it); silence on 2022–23. | HML-03, HML-04 |
| Q-GP-02 | "Can you restate your track record as net-to-LP returns on fully-realized loans only?" | Only project- or GP-level figures; "most loans are still performing"; can't separate realized from carried-at-par. | GEN-14, GEN-05 |
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall, including any performance fee and hurdle?" | "Standard market fees"; partial list; "the PPM has it" without producing it. | GEN-16 |
| Q-FEE-02 | "Which service providers are GP-affiliated (servicing, draw inspections, REO / workout), what do they charge, and do origination points go to the fund or to you?" | "All arm's-length" without naming providers; points retained by the GP and undisclosed; no benchmark. | GEN-06 |
| Q-DS-02 *(debt form)* | "What is the unlevered loan-book yield, and is the 11% net levered by a fund credit line?" | Treats the levered figure as the only figure; no unlevered view; "leverage is just how the fund works." | GEN-07 (CREDIT-01 analog) |
| Q-DS-03 | "What is LP net return under a bear case: higher defaults, lower recovery, slower resale?" | No downside case; "we underwrite conservatively" with nothing to show; the bear case is still 11%. | GEN-13 |
| Q-RISK-03 *(debt form)* | "Can you provide the current loan tape, fund financials and trailing-twelve-month performance?" | Partial or short-window data; "confidential until you commit." | GEN-15 (escalated; `GEN-17` fired) |
| Q-GP-01 | "How much of your own capital is in this fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. | GEN-01 |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search turns up something undisclosed. | GEN-02 |
| Q-DIST-01 | "What is the distribution schedule, and is income paid out or reinvested?" | "We'll distribute when the fund supports it"; a target quoted with no cadence. | GEN-11 |
| Q-LIQ-01 | "What are my options if I need to exit before the fund term ends, and what gates apply to redemptions?" | "We'll try to accommodate"; liquidity promised with no mechanism or gate disclosed. | — |
| `03` response (no `04` entry) | "What is the geographic distribution of the loan book, by submarket within Phoenix?" | One answer ("Phoenix") with no submarket or borrower concentration data. | HML-02 |
| `03` response (no `04` entry) | "Can you provide the full underwriting model and the historical actuals behind the 11% target?" | Glossy deck with no loan-level actuals. | GEN-03, GEN-17 |

**Nice-to-ask**

| ID | Question | Bad-answer signal | 03 ref |
|---|---|---|---|
| `03` response (no `04` entry) | "Does the management fee step down after the investment period?" | Full fee on committed capital through wind-down. | HML-05 |
| Q-GP-04 | "How have your headcount and loan-monitoring capacity grown alongside AUM?" | AUM multiplied, team flat; no named asset or workout manager. | GEN-04 |
| Q-DIST-02 | "Are there capital calls, and what is the consequence of a missed call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. | — |
| Q-LIQ-02 | "When are K-1s delivered, and have they historically arrived before the filing deadline?" | "As soon as we can"; a history of extensions. | — |

## 9. Diligence Checklist

- [ ] **PPM / LPA / subscription docs:** fee schedule, performance fee and hurdle, redemption terms and gates, fund leverage limits, affiliate-transaction policy.
- [ ] **Loan tape (third-party reconciled):** every loan's as-is value, ARV, LTV on both bases, lien position, status (current, extended, default, REO), and resolution.
- [ ] **Independent valuation sampling:** spot-check as-is and ARV appraisals on a sample of loans against Phoenix sales comps.
- [ ] **Audited fund financials** (not just an investor update). Confirm REO and extended loans aren't carried at par.
- [ ] **Background / regulatory check** on the sponsor and principals: SEC / state securities actions, Arizona licensing for lending and servicing, litigation search.
- [ ] **Custody and fund administration:** independent administrator, who controls loan payoff accounts.
- [ ] **Reference calls** with existing LPs, including any who redeemed.
- [ ] **Fund-level lender** (if any): credit-facility terms, covenants, and what happens to LP distributions on a covenant breach.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Nothing in the stated terms disqualifies the fund. A 70% LTV is inside `01`'s 65–75% typical band, and an 11% net would clear HYG and the Treasury floor comfortably if it were real (617 bps / 676 bps). No RED fires in `03`'s GP-behavior or Structural sections, so this is not a Pass on the merits. But the essential `01` disclosures for this class are substantially absent: as-is LTV, default rate, recovery rate and sponsor history through a downturn, plus the entire fee stack. Those are the inputs to a debt fund's realized return, so the core return story can't be underwritten. The only performance evidence is "never had a loss," which `04` lists word for word as a bad-answer signal (Q-RISK-05).

**Biggest swing factor:** **the basis of the 70% LTV.** On as-is value, defaults are cushioned and the 11% has a plausible path. On ARV, the as-is exposure can be 100%+ (`HML-01`), so every default becomes a principal loss on a half-renovated house in a single metro (`HML-02`). Default and recovery history (`HML-03`/`HML-04`) tells you how often that has happened. The as-is LTV tells you how bad it gets.

**Who it might suit, if the re-screen clears:** an LP who wants short-duration, senior secured income and accepts single-metro residential exposure and a multi-year lock-up, and who has sized the position for a bear case near 6% net.

**What would have to be true (re-screen list):**
1. As-is LTV disclosed, leaving a real equity cushion if a renovation fails (Q-RISK-04).
2. Default *and* recovery rates disclosed at loan level, covering 2020 and 2022–23, with REO and extended loans identified (Q-RISK-05, Q-RISK-03).
3. Full fee schedule disclosed, so the 11% net reconciles to a gross book yield inside or explainably above `01`'s 11–13% (Q-FEE-01, Q-FEE-02).
4. Confirmation that the 11% is net of fees *and* credit losses, and whether it is levered by a fund facility (Q-DS-02).
5. Realized, net-to-LP track record with its length stated (Q-GP-02).
6. Meaningful cash co-invest on LP terms (Q-GP-01) and a clean regulatory history (Q-GP-03).
7. Fund term, distribution cadence and redemption gates stated (Q-DIST-01, Q-LIQ-01).

If items 1–3 come back clean, re-screen. The likely outcome is **Pursue with conditions**, with geographic concentration (`HML-02`) as a standing condition on position size.
