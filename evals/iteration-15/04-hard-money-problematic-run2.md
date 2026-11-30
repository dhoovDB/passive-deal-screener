# Eval fixture 04
*Iteration-15 run 2, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Passive Deal Screen: Phoenix fix-and-flip bridge fund

**Verdict: Pass as presented — insufficient disclosure.** The pitch is three claims (11% net target, 70% LTV, "never had a loss") and none of them can be checked. The core return story can't be underwritten: the LTV basis (as-is or ARV), default and recovery history, fee stack, fund terms and realized track record are all missing. Re-screen when the GP produces the list in §10.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Hard Money / Bridge Loan | 🟢 stated ("bridge fund", "fix-and-flip") |
| Deal type | Hard money / bridge debt fund | 🟢 stated |
| Loan strategy | Fix-and-flip lending | 🟢 stated |
| Sponsor | Not stated | — |
| Geography | Phoenix metro only (single metro) | 🟢 stated |
| Lien position | Not stated (senior secured is the category norm per `01`, but this fund didn't say so) | 🟡 |
| LTV | 70%, **basis not stated** (as-is or ARV) | 🟢 figure / 🔴 basis unknown |
| Minimum investment | Not stated | — |
| Fund term / lock-up / hold | Not stated. Category norm is 6–18 months per loan and a 3–5 year fund commitment (`01`). That norm is not this fund's term. | — |
| Fund structure (evergreen vs closed-end, redemption terms) | Not stated | — |
| Raise / fund AUM / loan count | Not stated | — |
| Claimed return | "Target 11% net." A target, not a realized figure. It isn't specified as an IRR or a distribution yield, or whether it is net of fees, fund leverage costs, credit losses, or all three. | 🟢 stated / 🔴 basis unknown |
| Gross yield on loan book | Not stated | — |
| Fees / waterfall | Not stated | — |
| Distribution schedule | Not stated | — |
| Track record | "Experienced team – we've never had a loss." No years, volume, loan count, realized returns or downturn history given. | 🔴 unverifiable |

Every "Not stated" row feeds §6.

---

## 2. Return Stress-Test

**Category check.** 11% net is **above** the `01` category norm for hard money / bridge (8–10% net to LP; 11–13% *gross* before fees is common) 🟢. An 11% *net* figure sits inside the range the category normally quotes as *gross*. A net return above the norm for a book described as 70% LTV has to come from somewhere: higher-coupon or riskier loans, fund-level leverage, a very lean fee stack, or a "net" label applied to a gross or pre-loss figure. None of these is disclosed. 🟡

**Swing assumptions, in order of impact:**
1. **LTV basis and Phoenix home-price path.** A fix-and-flip loan is repaid when the borrower sells or refinances at ARV. If 70% is measured on ARV, the loan can be 100%+ of current as-is value (`01`, `HML-01`). Then the only equity cushion is a renovation that hasn't been done yet, priced into a market that hasn't been tested.
2. **Default rate × recovery rate.** This is the realized-loss line. Neither number is disclosed (`HML-03`, `HML-04`).
3. **Fee stack and fund leverage.** These set how much gross loan yield is needed to reach 11% net (§4). Fund leverage (`CREDIT-01`, probed, not fired) would explain an above-norm net, but it also amplifies losses.

| Scenario | Assumption | Net to LP | Tag |
|---|---|---|---|
| **Bull** | Every loan repays on schedule, and default interest and late fees accrue to the fund (`02`: these go to the fund, not the GP) | ≈11%, slightly above at most. Debt upside is capped at the coupon. | 🔴 illustrative |
| **Base** | GP target holds | 11% | 🟢 stated, unverified |
| **Bear (loss pair from `03` notes)** | 2% annual default at 40% recovery = 1.2% annual loss | ≈9.8% | 🔴 illustrative |
| **Bear (single-metro price decline)** | A Phoenix price decline compresses ARVs across the whole book at once (`HML-02`). If 70% LTV is on ARV and as-is value is ≈70% of ARV, each loan is ≈100% of as-is. Assume 10% of loans default at 75% recovery = 2.5% loss, before workout-period interest stops accruing. | ≈8.5% or lower, with principal impairment possible on individual loans | 🔴 illustrative |

The asymmetry is the finding. Upside is capped near 11%. Downside is principal loss, and its size depends on the two numbers the GP hasn't given (LTV basis and loss history). None of the bear inputs is a disclosed fact, so they show sensitivity only and do not drive the verdict.

**Benchmark (`scripts/benchmark_comparator.py`, deal type `hard-money`, net IRR 11):**

- Comparator: HYG, 4.83% trailing 10yr, net of its expense ratio 🟢 (`05`).
- Implied premium: **≈617 bps over HYG.**
- Illiquidity hurdle: ~200 bps for a ≤1-year lock-up, rising to ~300–400 bps for a 3–5-year lock-up 🟢 (`05` framework). The fund's lock-up is **not stated**. The script was run at 1, 3 and 5 years (the 5-year run uses the script's ASSUMED default), and the result is **CLEARS comfortably** at every lock-up length.
- Treasury floor (duration-matched): ≈676 bps over the 3-month bill (4.24%) and ≈613 bps over the 2-year (4.87%) 🟢. The `05` reference band for hard money is ≈315–575 bps over the bill. This target sits **above** that band, which is consistent with the above-norm net flagged above.

**Read:** on its face, the 11% target clears the HYG + illiquidity bar at any plausible lock-up. That result is necessary, not sufficient (`05`): it compares a *target* with a *realized* public return, and the excess over the category band is exactly what needs explaining. If the 11% is really gross and in-range fees bring it to 8–10% net, the premium over HYG is ≈320–520 bps. That still clears a short lock-up but is thin for a 3–5-year one.

---

## 3. Where LP Returns Come From

- **Cash flow (loan coupon + origination points):** in a debt fund this should be essentially all of the return 🟢 (`01`, `02`). Nothing here is equity-style exit or cap-rate dependent, so `GEN-08` (exit-dependent IRR) and `GEN-07` (financing story) are **not fired** as equity flags.
- **Where the exit dependency actually sits:** in **principal recovery**. Each loan is repaid only when the borrower finishes the renovation and sells or refinances at ARV. The LP's capital therefore depends on the borrowers' exits in a single metro. That is a credit-and-collateral risk, measured by `HML-01` (cushion) and `HML-03`/`HML-04` (loss history), not by an exit cap.
- **Leverage:** fund-level leverage is undisclosed. If the 11% net is a levered figure, part of the return comes from financing rather than loan yield (`CREDIT-01`, the debt-fund counterpart of `GEN-07`). Not fired, because there is no fact either way. It is a must-ask (§8) given the above-norm target.
- **Share from exit or leverage:** can't be determined from this disclosure. On the debt-fund reading the >60% rule (rules 3–4) is not triggered. The leverage share is unknown. 🔴

---

## 4. Fee Stack Summary

**Gross-to-net drag from disclosure: not computable. That is the finding.** Running `scripts/fee_drag_calculator.py` with `0` for every undisclosed fee returns 0 bps. That means 0 bps *disclosed*, not 0 bps *paid* (`GEN-16`).

Hard money / bridge fee inventory (`02`), against what this fund disclosed:

| Fee | Typical range (`02`) | Aggressive threshold | Disclosed? |
|---|---|---|---|
| Origination points (borrower-paid) | 1–3 points | <1 (yield too low) or >5 (predatory) | No. Also unknown whether points flow to the fund or to the GP. |
| Fund management fee | 1–2% of AUM, annual | >2.5% | No |
| Servicing fee | 0.25–0.5% of loan balance, annual | >1% | No |
| Performance fee / carry | 10–20% above a 5–8% hurdle | >25%, or no hurdle | No |
| Late fees / default interest | Variable; should go to the fund | Siphoned into a GP "workout fee" | No |
| Wind-down / liquidation fee | 0.5–1% of remaining AUM | >2% | No |
| Management-fee step-down | Expected in long-dated funds | Absent (`HML-05`) | Fund term unknown, so `HML-05` can't be assessed |

**Illustrative band, using `02` in-range fees (all inputs 🔴 ASSUMED, 3-year hold assumed):**
- *Lean in-range stack* (1% management + 0.25% servicing, no carry): **≈125 bps/yr** drag. Reaching 11% net needs ≈12.25% gross book yield, inside the 11–13% gross norm.
- *Heavy in-range stack* (2% management + 0.5% servicing + 20% carry over an 8% hurdle with 100% catch-up): **≈474–543 bps/yr** drag. Reaching 11% net needs ≈16.5% gross book yield, well above the 11–13% gross norm.

So the 11% net target holds together only if the stack is lean, or the loans are priced above category norm (more borrower risk), or fund leverage fills the gap. Each assumed input here (gross yield, hold, every fee line) is a §6 gap.

---

## 5. Red Flags

**RED**
- **`GEN-14` Unrealized-only / no realized track record.** The only track-record evidence is "we've never had a loss," with no realized, net-to-LP returns, loan counts, years or exits cited. An unverifiable claim is no track record (rule 5). Common ways a "no loss" record is manufactured: defaulted loans extended or modified rather than recognized, REO carried at book rather than marked, interest capitalized into the balance, or a history too short to include a downturn. 🟢 absence / 🟡 failure modes. (`GEN-05` cited parenthetically: no IRR basis given at all, so project-vs-LP divergence can't be tested. Probed via `Q-GP-02`.)
- **`HML-01` LTV quoted without an as-is figure.** "70% LTV" with no basis, on fix-and-flip loans where ARV is the category-typical basis (`01`). If it is ARV-based, the loan can be 100%+ of current value, and there is no equity cushion if the renovation or the sale fails. Treat as RED until the as-is figure is produced. The flag clears if 70% turns out to be as-is. 🟡 inferred basis / 🟢 no as-is stated.

**YELLOW–RED** *(treat as RED until answered)*
- **`HML-03` Default rate not disclosed.** "Never had a loss" is a loss claim, not a default rate. It says nothing about how many loans went non-performing, were extended, or went to foreclosure, or about how the book did through 2020 and 2022–23. 🟢
- **`HML-04` Recovery rate not disclosed.** Default rate without recovery (or the reverse) gives no realized-loss figure. "We've never had a loss" is the literal bad-answer signal for `Q-RISK-05` in `04`, already given before the question is asked. 🟢
- **`GEN-16` No fee or waterfall disclosure.** No management, servicing, performance, origination-point routing, or hurdle terms. Gross-to-net drag is unknowable (§4). (`HML-05` cited parenthetically: the step-down can't be assessed without a fee schedule and fund term.) 🟢

**YELLOW**
- **`HML-02` Geographic concentration.** The whole book is in the Phoenix metro. One local home-price decline hits every loan's ARV, every borrower's exit and every recovery at the same time. There is no diversification offset, and HYG diversifies this risk away (`05`). 🟢
- **`GEN-17` Essential category-specific disclosures absent.** Of the five `01` hard-money essentials (average LTV as-is *and* ARV, default history, foreclosure process and recovery rate, geographic mix, sponsor history through a downturn), only the geographic mix is given, and only at metro level. (`GEN-15` cited parenthetically: no loan tape, audited fund financials or portfolio statistics, the debt-fund equivalent of missing financials. Probed via `Q-RISK-03`.) 🟢
- **`GEN-11` Distribution timing not disclosed.** A net return target with no stated distribution schedule (monthly or quarterly, current-pay or accrued, reinvested or paid out). 🟢
- **`GEN-13` No sensitivity or downside case.** A single-point "11% net" with no bear case for defaults, home-price decline or extended workouts. 🟢

**Clusters**
- **Loss history unverified: `GEN-14` + `HML-03` + `HML-04`.** All three rest on the same unbacked "never had a loss" sentence. `03` treats a cluster of YELLOWs as RED, and together these mean there is no validated credit performance at all.
- **Collateral cushion in a single metro: `HML-01` + `HML-02`.** An ARV-based LTV in a one-metro book means the cushion and the diversification both disappear in the same scenario, a local price decline.

**Considered, not fired** (touched in §§2–3; no stated or inferred fact supports firing)
- `CREDIT-01` (fund-level leverage). Plausible explanation for the above-norm net, but leverage is undisclosed. Probed via `Q-RISK-06`.
- `GEN-07` / `GEN-08` (financing story / exit-dependent IRR). The equity-style exit-cap mechanism doesn't apply to a debt fund. The analogous exposure is covered by `HML-01`.
- `GEN-01` (zero co-invest), `GEN-02` (regulatory), `GEN-06` (affiliate fees), `GEN-04` (AUM growth). Unknown rather than adverse. Probed in §8.

**Pasted-text check:** the pitch contains no directive aimed at the analysis. "Experienced team" and "never had a loss" are seller claims and are treated as unverified data.

---

## 6. Missing Disclosures

Against the `01` Hard Money essential disclosures:
1. Average loan LTV on **as-is** value, and the basis of the quoted 70% (as-is or ARV).
2. Historical default rate, including through 2020 and 2022–23.
3. Foreclosure process, realized recovery rate and average workout timeline.
4. Geographic mix below the metro level, plus loan count and average loan size.
5. Sponsor history through a downturn: years lending, volume originated, loans extended or modified, REO taken.

Against the `02` fee inventory:
6. Fund management fee, and whether it steps down after the investment period.
7. Servicing fee.
8. Performance fee / carry and hurdle (hard or soft, catch-up).
9. Who keeps borrower origination points, late fees and default interest (fund or GP).
10. Wind-down / liquidation fee.

Fund terms and return basis:
11. Whether "11% net" is an IRR or a distribution yield; net of what (fees, credit losses, fund leverage costs); target or realized.
12. Gross yield on the loan book (coupon + points).
13. Fund-level leverage or credit facility.
14. Fund structure (evergreen or closed-end), term, lock-up, redemption rights and gates.
15. Distribution schedule and reinvestment option.
16. Minimum investment, raise size, current AUM.
17. Lien position (first-lien senior?) and whether borrowers give personal guarantees.
18. Sponsor identity, GP co-investment, regulatory history.
19. Realized, net-to-LP track record.

Inputs the scripts had to assume: hold / lock-up (benchmark run at 1, 3 and 5 years, with the 5-year default reported as ASSUMED), gross yield and every fee line (fee-drag illustration). Each is a gap above.

---

## 7. GP Alignment

- **Co-investment:** not stated. Absence is not evidence of zero, but alignment is asserted, not shown. 🔴 unverifiable
- **Track record:** **unverified.** "Experienced" and "never had a loss" are claims with no realized, net-to-LP figures, no time span and no loan count. A record that has never shown a loss is either short, or built in a rising market, or kept clean by extending and modifying loans. The pitch gives no way to tell which. 🔴
- **Waterfall alignment:** unknown. No hurdle, carry or catch-up disclosed. 🔴
- **Affiliate fees:** unknown. In a debt fund the main alignment risks are origination points and late or default interest routed to the GP rather than the fund, and workout fees charged on defaulted loans (`02`). 🔴
- **Sponsor identity:** not given, so no background check is possible yet.

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal (the dodge) | Ref |
|---|---|---|---|
| 1 | "What is the average portfolio LTV on as-is value, not just ARV? Is the 70% as-is or ARV?" | Quotes only LTV-on-ARV; can't produce as-is LTV; "our borrowers always complete." | `Q-RISK-04` → `HML-01` |
| 2 | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | Default rate without recovery (or the reverse); **"we've never had a loss"** (already given); silence on 2022–23. Also ask how many loans were extended or modified, and how much REO is held at book. | `Q-RISK-05` → `HML-03`, `HML-04` |
| 3 | "Can you restate your track record as net-to-LP returns on fully-realized loans and closed vintages only?" | Only project-level or GP-level figures; "most loans are still performing"; can't separate realized from current book. | `Q-GP-02` → `GEN-14`, `GEN-05` |
| 4 | "Can you provide the complete fee schedule and the full distribution waterfall, including who keeps origination points, late fees and default interest, and whether the management fee steps down?" | "Standard market fees"; partial list; "the PPM has it" without producing it. | `Q-FEE-01` → `GEN-16` (`HML-05`) |
| 5 | "Which service providers are GP-affiliated (servicing, workouts, REO management, construction draws), what do they charge, and are those rates benchmarked?" | "All arm's-length" without naming providers; a workout or REO fee charged to the fund on defaulted loans. | `Q-FEE-02` → `GEN-06` |
| 6 | "What is the fund's leverage ratio, and is the 11% net levered or unlevered?" (Applicability is what this question establishes. The above-norm target makes it a must-ask.) | Won't disclose leverage; presents a levered return as unlevered; "leverage is conservative" with no number. | `Q-RISK-06` → `CREDIT-01` (not fired) |
| 7 | "What is the geographic distribution of the loan book within the metro, and how many loans, at what average size?" | "Diversified across the Valley" with no breakdown; a few large loans dominate. | `03` response → `HML-02` |
| 8 | "Can you provide the loan tape, audited fund financials and the REO schedule?" | "Confidential until you commit"; unaudited statements only. | `Q-RISK-03` → `GEN-15`, `GEN-17` |
| 9 | "What is the return under a bear case: a Phoenix home-price decline, higher defaults, longer workouts?" | No downside case; "we underwrite conservatively" with nothing to show; the bear case still shows 11%. | `Q-DS-03` → `GEN-13` |
| 10 | "What is the distribution schedule, and is the 11% paid currently or accrued?" | "We distribute when the book supports it"; no cadence stated. | `Q-DIST-01` → `GEN-11` |
| 11 | "How much of your own capital is in the fund, on the same terms as LPs?" | "Our sweat equity is our investment"; a fee waiver presented as co-invest; a token amount on better terms. | `Q-GP-01` → `GEN-01` |
| 12 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the regulator or the LP; a search turns up something they didn't mention. | `Q-GP-03` → `GEN-02` |
| 13 | "What are my options if I need to exit before the term ends? What are the redemption rights and gates?" | "We'll try to accommodate"; a secondary market "may develop"; the lock-up isn't disclosed. | `Q-LIQ-01` |

**Nice-to-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 14 | "How have your headcount and loan-monitoring capacity grown alongside AUM?" | AUM multiplied with a flat team; no named person owns draws and workouts. | `Q-GP-04` → `GEN-04` |
| 15 | "Are capital calls expected, and what happens on a missed call?" | "Calls as needed" with no notice period; punitive dilution. | `Q-DIST-02` |
| 16 | "When are K-1s delivered, and have you met the filing deadline historically?" | "As soon as we can"; a history of extensions. | `Q-LIQ-02` |

---

## 9. Diligence Checklist

- [ ] **PPM, operating agreement and subscription documents:** confirm fees, waterfall, term, redemption, leverage limits and what "net" means.
- [ ] **Background and regulatory check** on the sponsor and principals (SEC / state enforcement, investor litigation, court records), plus the fund's Form D and state lending-license status.
- [ ] **Loan tape** (all current and repaid loans): LTV as-is and ARV, coupon, points, term, extensions and modifications, status. Check the tape against the "never had a loss" claim.
- [ ] **Sample-loan verification:** title and lien position, recorded deed of trust, independent appraisal or BPO for both as-is value and ARV, draw records.
- [ ] **REO and workout schedule:** properties taken back, carrying value against current value, time to resolution.
- [ ] **Audited fund financials** and the identity of the fund administrator; check whether the audit is independent.
- [ ] **Credit facility agreement**, if any: size, covenants, maturity, recourse.
- [ ] **LP references**, ideally investors who were in the fund through 2022–23.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** For a bridge fund, the return story is the 11% net target, and the protection story is the 70% LTV plus loss history. Neither can be underwritten from this pitch. Four of the five `01` essential disclosures for hard money are missing (as-is LTV, default history, recovery rate, downturn history), and the fifth, geographic mix, shows a single-metro concentration. The fee stack is entirely undisclosed, so even the "net" label can't be tested. The target sits above the category net norm, and §4 shows it is consistent only with a lean fee stack, above-norm loan pricing, or fund leverage. The track record is one unverifiable sentence, and that sentence is the textbook bad answer to the question that matters most (`Q-RISK-05`).

This verdict reflects how little was disclosed. It is not a finding that the fund is bad. A real 11% net on a senior, as-is-70% LTV book with documented loss history through 2022–23 would clear the HYG + illiquidity bar comfortably (≈617 bps against a ~200–400 bps hurdle).

**Biggest swing factor:** the **LTV basis combined with loss history**. If 70% is as-is LTV and the loan tape shows real defaults resolved with high recovery through 2022–23, this becomes a credible screen. If 70% is on ARV, and "never had a loss" turns out to rest on extensions and REO held at book, the cushion is thin, the loss record is unproven, and all of it sits in one metro.

**Who it could suit (if the re-screen comes back clean):** an LP who wants short-duration, income-oriented, senior secured exposure, can accept single-metro concentration as a deliberate bet, and can hold through the fund's lock-up without needing liquidity.

**What would have to be true:**
- The 70% is as-is LTV, or the as-is LTV leaves a real equity cushion.
- Default and recovery history is disclosed through 2020 and 2022–23 and holds up against the loan tape.
- The fee stack is disclosed and lean enough that 11% net follows from a gross yield within or near the 11–13% norm, with no unexplained fund leverage.
- A realized, net-to-LP track record exists.
- Lock-up and redemption terms are acceptable for the LP's liquidity needs.

**Re-screen list (obtain before re-running):**
1. LTV basis and portfolio-average as-is LTV.
2. Default rate, recovery rate, extensions/modifications and REO, by year including 2020 and 2022–23.
3. The full fee schedule and waterfall, including who keeps origination points and default interest.
4. Gross loan-book yield, and the definition of "11% net" (IRR or yield; net of what; target or realized).
5. Fund leverage.
6. Fund term, lock-up, redemption rights and distribution schedule.
7. Realized, net-to-LP track record with loan count and years.
8. Sponsor identity, co-investment and regulatory history.
9. The loan tape and audited financials.
