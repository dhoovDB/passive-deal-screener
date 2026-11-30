# Eval fixture 13
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

# LP Screen: Large diversified BDC-style private credit fund

**Verdict: Pursue with conditions.** The credit disclosure is unusually complete: leverage stated and inside norms, levered and unlevered IRR both shown, 400+ loans, through-cycle default and recovery. The open question is cost. A 1.5% fee charged on *gross* assets in a 1.1x-levered fund works out to about 2.1–3.1% of your equity each year, before an incentive fee whose rates were not given.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Private credit (fund) | 🟢 |
| Deal type | Private credit fund, BDC-style, fund-level leverage | 🟢 |
| Sponsor / GP | Not stated | — |
| Geography | Not stated | — |
| Minimum investment | Not stated | — |
| Hold / fund term / lock-up | Not stated (category norm 3–7 yrs, `01`) | — |
| Fund size / raise | "Large", not quantified | 🟡 |
| Claimed return | Net IRR stated on a levered basis, unlevered figure also shown. **The figures themselves were not in what you shared.** | 🟢 structure / — figures |
| Fund leverage | ~1.1x debt-to-equity, disclosed, described as within the standard range | 🟢 |
| Portfolio | 400+ loans, diversified across sectors | 🟢 claim, 🟡 unverified |
| Seniority position | Not stated | — |
| Average loan size | Not stated | — |
| Default / recovery | Through-cycle rates disclosed (figures not shared) | 🟢 |
| Management fee | 1.5% of gross assets; 1.0% on assets below the 200% asset-coverage threshold | 🟢 |
| Incentive fee | Two-part, with a hurdle and a high-water mark; rates, hurdle level and catch-up not stated | 🟢 structure / — terms |
| Distribution policy | Not stated | — |

## 2. Return Stress-Test

**Swing assumptions** (in order of impact on net-to-LP):

1. **Credit losses, amplified by leverage.** At 1.1x, each $100 of your equity supports about $210 of loans. A loss of 1% on gross assets is therefore about 2.1% of NAV. 🟡 (arithmetic on stated leverage)
2. **Fee load on the levered base.** The management fee is charged on gross assets, so it scales with leverage, not with your capital (see §4). 🟢 terms / 🟡 equity conversion
3. **Leverage spread.** The fund's cost of borrowing against the loan-book yield. Its sign decides whether the 1.1x adds return or only adds risk. Borrowing cost not disclosed. 🔴

| Case | What happens | LP read |
|---|---|---|
| Base | Default and loss severity run at the disclosed through-cycle rates; leverage spread positive | Net IRR at or near the levered figure stated in the materials |
| Bull | Defaults below through-cycle and income stays high; leverage spread widens | Levered IRR beats the unlevered figure by more; the incentive fee takes a larger share of the upside |
| Bear | Defaults rise above the through-cycle rate and recovery falls to the low end of `01`'s ~60–80% senior-secured band; leverage cost rises | Losses hit NAV at ~2.1x their asset-level size, and the fee is still charged on the full gross base. Equity takes the loss before the lenders do. |

No sensitivity or downside case was described (`GEN-13` probed; ask `Q-DS-03`).

**Versus the public comparator** (`05`: HYG, plus the 2yr Treasury for debt). The fund's own net IRR was not in your message, so `benchmark_comparator.py` was run across `01`'s 8–12% private-credit range. The 5-yr lock-up is 🔴 assumed, because the term was not stated.

| Net IRR (LP) | Lock-up | Premium over HYG (4.83%) | Hurdle | Result | Over 2yr Treasury (4.87%) |
|---|---|---|---|---|---|
| 8% | 5 yr 🔴 | 317 bps | ~300–400 bps | CLEARS (thin) | 313 bps |
| 10% | 5 yr 🔴 | 517 bps | ~300–400 bps | CLEARS comfortably | 513 bps |
| 12% | 5 yr 🔴 | 717 bps | ~300–400 bps | CLEARS comfortably | 713 bps |
| 8% | 7 yr 🔴 | 317 bps | ~400–600 bps | THIN / FAILS | 313 bps |

**Read:** a net IRR in the upper half of the range clears the illiquidity hurdle comfortably. A net IRR near 8% clears only if the lock-up is short. Run the fund's actual **levered net** figure through the same test, and do it **after** the full incentive fee. Per `05`, check that fund leverage is not what creates the spread over HYG (`CREDIT-01`). The disclosed unlevered figure is the right check. `05` also warns that private-credit vehicles report smoothed marks, so any "low volatility" claim understates true risk. 🟢

## 3. Where LP Returns Come From

- **Cash flow (loan income):** the main source. A loan book returns coupon income and principal at par. No terminal-value or exit-cap bet is involved, so `GEN-08` and `EQUITY-06` do not apply. 🟢
- **Exit:** not a material driver for a diversified credit book. 🟡
- **Leverage:** measurable here, because the GP shows both figures. The leverage share of the return is (levered net IRR − unlevered net IRR) ÷ levered net IRR. **If that share exceeds 60%, the return is mainly a financing story** (`GEN-07`, rule 4). The figures were not shared, so this cannot be computed yet. It is the first number to check when you open the materials. 🟡
- **Fee-basis check on the two figures:** the management fee is charged on gross assets, so leverage raises the fee along with the return. Ask whether the unlevered IRR is shown net of a fee on an unlevered base, or with the actual levered-base fee spread over a smaller book. The comparison only isolates leverage if both figures are net of the same fee logic. 🟡

## 4. Fee Stack Summary

| Fee | Disclosed terms | Equity-basis equivalent | `02` norm | Read |
|---|---|---|---|---|
| Management fee | 1.5% of gross assets; 1.0% on assets below the 200% asset-coverage threshold 🟢 | **~3.10% of NAV** (standard reading: $200 of assets at 1.5% + $10 at 1.0% per $100 of equity) 🟡; **~2.10%** if the 1.0% rate applies to the whole base once coverage drops below 200% 🟡 | 1–2% of committed / invested capital; aggressive >2% | **Above the `02` aggressive threshold on an equity basis under either reading.** The headline rate is in range; the base it is charged on is the issue. |
| Incentive fee (income + capital gains legs) | Hurdle + high-water mark; **rates, hurdle level, hurdle type and catch-up not stated** | Not computable | 10–20% above a 5–7% hurdle; aggressive >25% or hurdle <5%; soft hurdle with 100% catch-up is aggressive | Structure is LP-favorable as described (hurdle + HWM is the `02` norm). The economics are unknown. |
| Fund-level leverage costs | Not stated | — | *Variable* (`02`) | Interest on 1.1x of borrowing is a real cost to the LP. |
| Servicing fee | Not stated | — | 0.25–0.5% of loan balance | Ask whether any servicing or origination income goes to the adviser rather than the fund. |
| Admin / fund expenses | Not stated | — | $1–3k per LP or 0.1–0.3% of capital | Not stated. |
| Step-down after investment period | Not stated | — | Industry-standard | Absence is a `02` flag; probe (`HML-05` is the library's step-down flag). |

**Gross-to-net drag: ≥310 bps/yr** (standard fee reading; ≥210 bps/yr on the alternative reading). This counts the management fee only, from `fee_drag_calculator.py` run with `--fund-mgmt-fee 3.1` (and `2.1`) and every undisclosed fee passed as `0`. **This is a floor, not the total.** The incentive fee, leverage interest and fund expenses are excluded because they were not disclosed, and that gap is the finding (`GEN-16`).

*Illustration only, not used for the verdict:* adding an incentive fee at `02`-typical terms (15% over a 6% hurdle, 100% catch-up 🔴) brings total drag to **~470 bps/yr**, with 160 bps from the incentive fee. The calculator's ASSUMED gross IRR is 15% and its ASSUMED hold is 7 years 🔴. The recurring-fee drag does not depend on the gross figure. On `01`'s 8–12% net range, 160 bps decides whether the bottom of the range clears the lock-up.

## 5. Red Flags

**RED:** none fired on disclosed facts.

**YELLOW–RED**
- `GEN-16` — **Incomplete fee disclosure.** Incentive fee rates, hurdle level, hurdle type and catch-up, plus leverage and expense costs, are absent, so gross-to-net drag cannot be computed beyond the ≥310 bps floor. The library says to treat this as RED until answered. A full fee schedule resolves it. → `Q-FEE-01`

**YELLOW**
- **Management fee charged on gross assets.** This is a `02` threshold finding with no matching `03` ID. On an equity basis the fee is ~210–310 bps of NAV, above the `02` aggressive threshold (>2%). Because the fee rises with borrowing, the adviser earns more from adding leverage regardless of LP outcome. The 1.0% rate on assets past the 200% coverage line reduces this but does not remove it. 🟡 → `Q-FEE-01`
- `GEN-17` — **Essential credit disclosure absent:** seniority position and average loan size are on `01`'s private-credit essential list and are not stated. "BDC-style" does not tell you whether the book is first-lien. 🟢 (absence) → `03` `GEN-17` response
- `GEN-11` — **IRR with no distribution schedule.** The proactive trigger fires. Income funds usually distribute steadily, but nothing was stated about policy, frequency or reinvestment. → `Q-DIST-01`

**Probed, not fired** (cited so the gaps stay visible)
- `CREDIT-01` (fund leverage stacked on loan leverage): **addressed by disclosure.** Leverage is stated at ~1.1x, under `02`'s >1.5x line, and the IRR is labeled levered with the unlevered figure shown. That matches `Q-RISK-06`'s good-answer signal. The remaining exposure is the ~2.1x amplification of losses (see §2). → `Q-RISK-06` to confirm the figures
- `GEN-07` (financing story): open until the levered-vs-unlevered gap is computed (§3). → `Q-DS-02`
- `GEN-13` (no downside case): none described. → `Q-DS-03`
- `HML-03` / `HML-04` (default / recovery not disclosed): **addressed.** Both are disclosed through the cycle. Confirm the figures cover 2020 and 2022–23 and include workout timelines. → `Q-RISK-05`
- `CREDIT-02` (sector concentration): diversification is claimed across 400+ loans, but no breakdown or single-largest-sector figure was given. → `03` `CREDIT-02` response
- `GEN-09` (debt maturity inside the horizon): the maturity of the fund's borrowing facility and the fund term are both unstated. → `Q-RISK-01`
- `HML-05` (no fee step-down): step-down terms not stated. → `Q-FEE-01`
- `GEN-01`, `GEN-05`, `GEN-14`, `GEN-02` (GP alignment and track record): nothing stated, so nothing fires, but nothing is verified either (§7). → `Q-GP-01`, `Q-GP-02`, `Q-GP-03`
- `GEN-06` (affiliate fee stacking): no affiliate arrangements disclosed in either direction. → `Q-FEE-02`

**Not applicable:** `GEN-08`, `EQUITY-01`–`EQUITY-07`, `GEN-10`, `HML-01`, `HML-02` (equity, exit-cap and ARV mechanics do not apply to a diversified corporate credit book). `GEN-19`: no office exposure.

**Clusters:** none. The financing-story cluster (`GEN-07`+`GEN-08`+`EQUITY-06`) does not apply. The risk to watch is leverage plus a gross-asset fee base: the same 1.1x that amplifies losses also enlarges the fee base.

## 6. Missing Disclosures

Against `01` (private-credit essentials) and `02` (private-credit fee inventory):

| Missing | Baseline source | Why it matters |
|---|---|---|
| Seniority position (first-lien / unitranche / second-lien share) | `01` essential | Decides which end of the ~60–80% recovery band applies |
| Average loan size | `01` essential | 400+ loans means little if a few large positions dominate |
| Sector breakdown / single-largest exposure | `01` essential (sector mix) | "Diversified" is a claim; `CREDIT-02` needs the number |
| Incentive fee rate(s), hurdle level, soft vs hard hurdle, catch-up %, which leg the HWM governs | `02` | Drag cannot be computed (`GEN-16`) |
| Fund leverage cost and facility maturity | `02` (leverage costs, *variable*) | Sets the leverage spread and the `GEN-09` exposure |
| Fund expenses / admin; any adviser-retained origination or servicing income | `02` | Unpriced recurring drag |
| Fee step-down terms | `02` | Industry-standard; absence is a flag |
| Fund term, lock-up, redemption / liquidity terms | `01` (hold) | Sets the illiquidity hurdle; §2 had to assume it 🔴 |
| Distribution policy and schedule | `03` `GEN-11` | J-curve and income timing |
| The actual levered net IRR, unlevered net IRR, default and recovery figures | Stated in materials, not shared here | Needed for §2 and §3 |
| GP identity, track record, co-invest | `04` GP questions | Alignment is unverified (§7) |
| Minimum investment, fund size | Snapshot | Not stated |

**ASSUMED inputs in this screen:** 5-yr and 7-yr lock-ups (`benchmark_comparator.py`); 15% gross IRR and 7-yr hold (`fee_drag_calculator.py` defaults; the recurring-fee drag does not depend on them); 15% / 6% / 100% incentive terms (the §4 illustration only).

## 7. GP Alignment

- **Co-investment:** Not stated. Unverified. 🔴
- **Track record:** None cited, realized or unrealized. **No track record has been shown, so none is verified.** The disclosed default and recovery history is credit performance, not a net-to-LP return record. 🔴
- **Fee alignment:** Mixed. 🟡
  - *For the LP:* the incentive fee has a hurdle and a high-water mark. 🟢
  - *Against the LP:* the management fee scales with gross assets, so it pays the adviser for leverage rather than for performance. The reduced 1.0% rate on assets past the 200% coverage line only partly offsets this.
  - *Unknown:* with a two-part fee, the HWM may cover only one leg. If the income leg has no look-back, incentive fees can be paid on income while NAV falls from credit losses. 🟡 (structural inference; confirm in the docs)
- **Affiliate fees:** Not stated. Unverified.
- **Transparency signal:** Disclosing both levered and unlevered IRR, plus through-cycle default and recovery, is a strong good-faith signal. Most credit funds that fail `CREDIT-01` fail it by hiding exactly this. 🟢

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-FEE-01` (`GEN-16`, `HML-05`) | "Can you provide the complete fee schedule: incentive fee rates on each leg, hurdle level, hard or soft hurdle, catch-up %, which leg the high-water mark covers, fund expenses, leverage costs and any step-down?" | "Standard BDC terms"; a partial list; "the PPM has it" without producing it. |
| `Q-FEE-03` (incentive waterfall) | "What is the catch-up rate on the incentive fee, and is there a look-back or clawback if NAV falls after income incentive fees are paid?" | Can't explain the catch-up; "you get paid when we get paid"; no look-back on the income leg. |
| `Q-FEE-04` (stated hurdle) | "What is the hurdle rate, and is it cumulative, so missed hurdle in a weak quarter carries forward?" | Hurdle below 5% (`02` aggressive); non-cumulative; vague on carry-forward. |
| `Q-DS-02` (`GEN-07`) | "What are the levered and unlevered net IRRs, and is the unlevered figure net of the same fee basis?" | The unlevered figure turns out to be gross, or uses a different fee base; "leverage is just how the deal works." |
| `Q-RISK-06` (`CREDIT-01`) | "Confirm the leverage ratio over time, its maximum permitted level, and the cost of that debt." | Leverage was higher earlier or can rise without LP consent; no cost figure given; "leverage is conservative" with no number. |
| `Q-RISK-05` (`HML-03`, `HML-04`) | "What were default and realized recovery rates, with workout timelines, through 2020 and 2022–23?" | One number without the other; "we've never had a loss"; silence on 2022–23. |
| `Q-RISK-01` (`GEN-09`) | "When does the fund's credit facility mature relative to the fund term, and what's the extension or refinance plan?" | Facility matures inside the fund term; "we'll refinance" with no terms. |
| `Q-DS-03` (`GEN-13`) | "What is the LP return if defaults double and recovery drops to the low end of your history?" | No downside case; "we underwrite conservatively" with nothing to show. |
| `Q-DIST-01` (`GEN-11`) | "What is the distribution policy and frequency? Is income paid out or reinvested?" | "We distribute when the portfolio supports it"; no stated policy. |
| `Q-GP-02` (`GEN-05`, `GEN-14`) | "Can you show net-to-LP returns on fully realized prior funds or vintages?" | Only gross or fund-level figures; "most vintages are still active"; realized and marked figures mixed together. |
| `Q-GP-01` (`GEN-01`) | "How much of your own capital is in the fund, on LP terms?" | A fee waiver presented as co-invest; a token amount. |
| `Q-GP-03` (`GEN-02`) | "Any regulatory action, enforcement or investor litigation against the adviser or its principals?" | "Nothing material"; a search finds something they did not disclose. |
| `Q-FEE-02` (`GEN-06`) | "Which service providers (administrator, origination, servicing) are adviser-affiliated, and what do they charge?" | "All arm's-length" without naming them; fees retained by the adviser not disclosed. |
| `Q-LIQ-01` | "What is the fund term or redemption mechanism? How do I get out early, and at what discount or gate?" | "A secondary market may develop"; vague redemption language with gates not explained. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `03` `CREDIT-02` response | "What is the sector breakdown and the single-largest sector exposure?" | "Diversified" with no table. |
| `03` `GEN-17` response | "What share of the book is first-lien senior secured, and what is the average loan size?" | Seniority described only as "senior"; hold sizes withheld. |
| `Q-GP-04` (`GEN-04`) | "How many credit professionals monitor the 400+ loans, and has the team scaled with AUM?" | AUM multiplied while the team stayed flat; no named portfolio monitoring. |
| `Q-DIST-02` | "If this is a drawdown structure, what is the capital-call schedule and the penalty for a missed call?" | "Calls as needed"; punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When are tax forms (K-1 or 1099) delivered, and have they been on time historically?" | "As soon as we can"; a history of extensions. |

## 9. Diligence Checklist

- [ ] Offering document / PPM and advisory agreement: confirm the management fee basis and how the 1.0% tier is calculated (marginal assets or the whole base).
- [ ] Incentive fee mechanics in the documents: rates on both legs, hurdle, catch-up, HWM scope, any look-back.
- [ ] Financial statements: leverage history, interest expense, fund expense ratio, NAV history.
- [ ] Schedule of investments: seniority mix, loan sizes, sector and single-borrower concentration.
- [ ] Credit facility agreement: maturity, covenants, margin-call or borrowing-base triggers.
- [ ] Default and recovery data: independently reconciled to realized outcomes, including 2020 and 2022–23.
- [ ] Valuation policy and third-party valuation agent (marks are smoothed per `05`).
- [ ] Adviser background: SEC Form ADV, regulatory and litigation search on principals.
- [ ] Auditor identity and opinion.
- [ ] Realized track record of prior funds or vintages, net to LP.

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** This is the rare private-credit pitch that answers the library's main debt-fund question before it is asked. Leverage is stated and modest (~1.1x, under `02`'s 1.5x line). The IRR is labeled levered and the unlevered figure is shown, which defuses `CREDIT-01`. Default and recovery are disclosed through the cycle, which addresses `HML-03`/`HML-04`. With 400+ loans, single-borrower risk is diversified away. Enough is disclosed to underwrite the core credit story, so this is a merits verdict. The gaps below are conditions, not a reason to pass.

**Biggest swing factor: fee drag on your equity.** A 1.5% fee on gross assets in a 1.1x-levered fund costs about **210–310 bps of NAV per year** before any incentive fee. That is above the `02` aggressive threshold on an equity basis under either reading of the tier. At `02`-typical incentive terms, total drag could reach ~470 bps (illustrative, 🔴). Across `01`'s 8–12% net range, that is the difference between clearly clearing HYG plus the illiquidity premium and failing it on a 7-year lock-up.

**Conditions to move to commit:**
1. Full incentive fee terms (`Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`): hurdle ≥5%, a hard hurdle or a catch-up below 100%, and confirmation of which leg the HWM covers.
2. The levered net IRR, after all fees and on the actual lock-up, clears HYG by the `05` hurdle (≥300–400 bps for 3–5 yrs; ≥400–600 bps for 7–10 yrs), and leverage provides less than 60% of it (`Q-DS-02`).
3. Seniority mix and average loan size show a predominantly senior secured, granular book (`GEN-17`).
4. Realized net-to-LP track record on prior vintages (`Q-GP-02`), plus meaningful co-invest (`Q-GP-01`).
5. Defined term or redemption mechanics and a distribution policy (`Q-LIQ-01`, `Q-DIST-01`).

**Who it suits.** An income-oriented LP who wants diversified senior credit exposure, accepts modest fund leverage and a multi-year lock-up, and will pay for scale and transparency. It does not suit an LP who needs liquidity or who prices fees on headline rates rather than on their equity basis.

**What would have to be true.** Through-cycle losses stay near the disclosed history while leverage multiplies them ~2.1x on NAV. The leverage spread stays positive. The incentive fee terms are at or better than `02` norms. If those hold, the transparency here is a real edge. If the incentive fee is aggressive on top of a ~310 bps equity-basis management fee, the leverage mostly pays the adviser.
