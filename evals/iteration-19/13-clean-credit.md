# Eval fixture 13
*Iteration-19 run 1, 2026-11-29, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 40c2e33bfd62 (LF).*

# Passive Deal Screen: Large Diversified BDC-Style Private Credit Fund

**Verdict: Pursue with conditions.** This fund discloses more than most on the points that matter for a credit fund: leverage, diversification, through-cycle default and recovery, and a levered IRR shown next to the unlevered figure. No RED flag fires. The biggest swing factor is the fee load. The management fee is charged on gross assets, so at 1.1x leverage it comes to about 3.1% of the LP's NAV each year, before the incentive fee. The incentive-fee rates are not disclosed, so total drag can't yet be computed.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private Credit (fund) 🟢 |
| Deal type | Private credit fund, BDC-style 🟢 |
| Sponsor / GP | Not stated |
| Geography | Not stated |
| Minimum investment | Not stated |
| Hold / lock-up | Not stated (fund term, evergreen vs finite life, and redemption terms all absent). The category baseline is 3–7 years (`01`) |
| Raise / fund size | Not stated ("large," no figure) |
| Claimed return | Net IRR stated on a levered basis, with the unlevered figure also shown 🟢. **The figures themselves are not in the material provided.** Not stated |
| Management fee | 1.5% on gross assets; 1.0% on assets financed by leverage that takes asset coverage below 200% (i.e. above 1.0x debt-to-equity) 🟢 terms / 🟡 reading of the threshold language |
| Incentive fee | Two-part (income + capital gains is the usual BDC split; read as such 🟡), with a hurdle and a high-water mark 🟢. Rates, hurdle level and catch-up: Not stated |
| Fund leverage | ~1.1x, disclosed, "within the standard range" 🟢 |
| Portfolio | 400+ loans, diversified across sectors 🟢. Average loan size: Not stated. Seniority mix: Not stated |
| Credit history | Through-cycle default and recovery rates disclosed 🟢. The figures themselves were not provided |

---

## 2. Return Stress-Test

**No net IRR figure was provided**, so the deal can't yet be tested against its own number. The cases below use **illustrative inputs** to show how the fee structure and leverage behave. Inputs marked 🔴 are assumptions and each one is a §6 gap. Run through `scripts/fee_drag_calculator.py` and `scripts/benchmark_comparator.py` (private-credit → HYG, 5-year lock-up assumed 🔴).

**Fixed inputs across cases:**
- Management fee as a share of NAV: **3.10%/yr** 🟡. At 1.1x, gross assets = 2.1x NAV. The first 2.0x of NAV is charged 1.5% (3.0% of NAV) and the 0.1x above 1.0x leverage is charged 1.0% (0.1% of NAV).
- Incentive fee: 15% over a 6% hurdle with a 100% catch-up 🔴. These are the midpoints of `02`'s private-credit ranges (10–20% over 5–7%), with the catch-up set at the LP-unfavorable end.
- Hold: 5 years 🔴.
- No admin, servicing or interest-cost line is passed separately, because none was disclosed (`02`: pass 0 for undisclosed fees). The real drag is higher by whatever those turn out to be.

| Case | Gross return on NAV (before fees) | Swing assumption | Net to LP | Fee drag | Over HYG (4.83% 10yr) | Over 2yr Treasury (4.87%) | Clears 5-yr hurdle (~300–400bps)? |
|---|---|---|---|---|---|---|---|
| Bull | 16.0% 🔴 | Low credit losses; wide spread over the fund's cost of debt | 11.02% | 498bps | +619bps | +615bps | Clears comfortably |
| Base | 14.0% 🔴 | Moderate losses | 9.21% | 479bps | +438bps | +434bps | Clears comfortably |
| Bear | 10.64% 🔴 | 4% annual defaults at 60% recovery (the low end of `01`'s ~60–80% senior-secured range): 1.6% unlevered loss × 2.1 leverage = 3.36pts off NAV | 6.19% | 445bps | +136bps | +132bps | **Fails** |

**Category check (`01` net range 8–12%):** at 8% net, the premium is +317bps over HYG and +313bps over the 2yr. That clears, but thinly, in the lower half of the hurdle band. At 12% it is +717bps and clears comfortably.

**The three swing assumptions:**
1. **Credit loss rate (defaults × (1 − recovery)), amplified by leverage.** Each 1% of annual default costs 20–40bps unlevered at `01`'s 60–80% recovery. At 2.1x assets per dollar of NAV, that becomes **42–84bps off LP NAV** 🟡. Recovery assumptions only hold if the book is senior secured, and **seniority is not disclosed** (§5, `GEN-17`).
2. **Asset yield vs the fund's cost of debt.** The 1.1x of borrowed money only adds return while loan yields exceed the fund's borrowing cost. Whether the book and the fund's debt are floating or fixed is not stated 🔴. That gap determines how a rate move hits the levered spread.
3. **Incentive-fee terms.** These are undisclosed. In the base case they account for about 170bps of the 479bps drag 🔴.

**Structural point:** the management fee is a fixed charge on gross assets, so **it doesn't shrink when returns fall.** In the bear case the 310bps management-fee drag is unchanged while gross return drops about 3.4pts. Fee drag rises from about a third of gross return in the base case to about 42% in the bear 🟡.

**Two caveats on the comparators (`05`):** at this snapshot, the 2yr Treasury (4.87%) yields slightly more than HYG's trailing 10yr return (4.83%), so the Treasury is the tighter floor. PRIV, the most direct public private-credit comparator, is too new to benchmark against. Private-credit vehicles also report smoothed marks, so any "low volatility" claim understates true risk. Dispersion (Preqin note) means the median fund lands well below the marketed top quartile.

**Script note:** the fee-drag model adds drag together and charges the incentive fee against the gross return. Per its own documentation, that slightly overstates drag compared with a sequential waterfall, which errs on the conservative side for screening.

---

## 3. Where LP Returns Come From

- **Cash flow vs exit.** A senior-lending fund earns mostly contractual interest income, not terminal value. The equity-style exit-cap test doesn't apply, so `GEN-08` (exit-dependent IRR) doesn't fire 🟡. The capital-gains leg of the incentive fee implies some gains component, but it should be small relative to income. Confirm with the income vs realized/unrealized gains split.
- **Leverage.** Each dollar of LP capital controls about $2.10 of loans 🟢 (1.1x). Leverage is a real share of the return, and the fund makes it measurable by showing both the levered and unlevered figures 🟢. That directly answers the core concern behind `CREDIT-01` and `Q-RISK-06`.
- **The rule-4 test still has to be run once the numbers are in hand.** If the unlevered net is less than 40% of the levered net (i.e. more than 60% of the LP return comes from leverage), it is a financing story (`GEN-07`, `CREDIT-01`). If the unlevered net is at or below the 2yr Treasury (4.87%), leverage is manufacturing the entire premium. `05`'s spread table names exactly this check for private credit. This can't be decided from the material provided, so it is a condition, not a flag.

---

## 4. Fee Stack Summary

| Fee | Disclosed term | `02` private-credit norm | Read |
|---|---|---|---|
| Management fee | 1.5% of gross assets (1.0% on assets above 1.0x leverage) 🟢 | 1–2% of committed capital in the investment period; 1–1.5% of invested capital after; aggressive >2% or no step-down | About 1.48% of gross assets is in range. **On the LP's NAV it is about 3.10%/yr 🟡, above `02`'s >2% aggressive threshold.** The gross-asset base also pays the manager more for adding leverage. The reduced 1.0% rate above 1.0x softens that incentive but doesn't remove it |
| Step-down | Not stated | Industry standard; absence is a flag | Fund life and structure are not stated, so `HML-05` can't be tested (§6) |
| Incentive fee: rate | Not stated | 10–20% | Undisclosed |
| Incentive fee: hurdle | Exists 🟢; level not stated | 5–7%; aggressive <5% | Undisclosed |
| Hurdle type / catch-up | Not stated | Hard hurdle is LP-favorable; soft with 100% catch-up is aggressive | Undisclosed |
| High-water mark | Yes 🟢 | Usual; no carry on losses recouped | Positive for the LP |
| Servicing | Not stated | 0.25–0.5% of loan balance | Undisclosed |
| Fund-level leverage costs | Not stated | *Variable*; >1.5x is compounded credit risk | Leverage of 1.1x sits below the 1.5x line 🟢; interest cost undisclosed |
| Admin / IR | Not stated | $1–3k/LP or 0.1–0.3% | Undisclosed |

**Gross-to-net drag:**
- **Disclosed fees only:** **310bps/yr** 🟡. This comes from the management fee alone. It is a floor, not the total.
- **Illustrative full stack:** about **445–500bps/yr** across the stress cases 🔴. This uses the §2 assumed incentive terms.
- **The total is not computable from the disclosure.** The incentive rate, hurdle level, catch-up, servicing, admin and leverage costs are all missing. That gap is itself the finding (§6).

---

## 5. Red Flags

**RED:** none.

**YELLOW:**
- **`GEN-17`: an essential category disclosure is absent.** Seniority position and average loan size are missing; `01` lists both as essential for private credit 🟢 (absence). "BDC-style" and "400+ loans" say nothing about the first-lien vs second-lien or subordinated mix. The disclosed recovery rate can't be read without that mix, because `01`'s ~60–80% recovery is a senior-secured figure. **LP exposure:** subordinated or second-lien loans levered 1.1x are a much riskier book than levered first-lien loans with the same headline diversification. This combines with the leverage point under `CREDIT-01` below.
- **`GEN-11`: an IRR is stated with no distribution schedule** 🟢 (absence). The proactive trigger fires. An income fund usually cures this easily, so it should clear on a straight answer. **LP exposure:** the timing of cash back to the LP is unknown until the GP answers.

**Fee-stack finding (`02` threshold; no `03` flag ID):** the management fee works out to about 3.1% of NAV 🟡, against `02`'s >2% aggressive threshold. The fee base also rises with leverage. This is the biggest swing factor in the verdict.

**Probed and not fired (cited for completeness):**
- **`CREDIT-01`** (fund leverage on top of loan leverage). Leverage is disclosed at 1.1x, below `02`'s 1.5x compounded-risk line, and the IRR is labeled levered with the unlevered figure shown 🟢. The flag's specific mechanism, a levered IRR presented as unlevered, is answered. The amplification itself remains the bear-case driver in §2.
- **`GEN-07`** and **`GEN-08`** (financing story; exit-dependent return). The return is income-driven. Whether leverage supplies more than 60% of the return can't be tested until the two IRR figures are in hand (§3). That is a condition, not a flag fired on assumed numbers.
- **`CREDIT-02`** (sector concentration). The book is stated as diversified across sectors 🟢. The single-largest sector exposure still needs confirming.
- **`HML-03`** and **`HML-04`** (default and recovery rates). Both are disclosed through-cycle 🟢. Verify the figures and that the 2020 and 2022–23 periods are included.
- **`GEN-16`** (fee and waterfall disclosure). The structure is disclosed but the incentive rates are not. That is a residual gap and a condition, not a Pass trigger.
- **`HML-05`** (no management-fee step-down). Fund life is not stated, so this can't be tested. It goes to the must-ask list.
- **`GEN-09`** (debt maturity inside the business-plan horizon). The fund's credit-facility and note maturities are not stated. Probed via `Q-RISK-01`.
- **`GEN-13`** (no downside case). Whether the GP offers a stress case is not stated. Probed via `Q-DS-03`.
- **`GEN-01`, `GEN-02`, `GEN-05`, `GEN-06`, `GEN-14`** (co-invest, regulatory history, IRR presentation, affiliate fees, realized track record). None of these was stated either way, so they are must-asks, not fired flags.
- **`HML-01`** (LTV on ARV) does not apply to a corporate lending book.

**Clusters:** no financing-story cluster is present. Watch the pairing of seniority-unknown (`GEN-17`) with fund leverage (`CREDIT-01`). If the book proves meaningfully junior, the 1.1x leverage reads very differently.

---

## 6. Missing Disclosures

Against `01` (private credit essentials) and `02` (private credit fee inventory):

1. **The actual net IRR figures**, both levered and unlevered. The material says they exist but doesn't give them.
2. **Seniority position** (first-lien, second-lien, subordinated mix). An `01` essential (`GEN-17`).
3. **Average loan size.** An `01` essential (`GEN-17`).
4. **Incentive fee terms:** rate on each part, hurdle level, hard vs soft hurdle, catch-up percentage, and whether the income fee has a total-return lookback (`GEN-16`).
5. **Other recurring costs:** servicing, admin/IR, fund operating expenses, and the cost of the fund's leverage (`02`).
6. **Fund structure and life:** evergreen vs finite, any investment period, and any management-fee step-down (`HML-05`).
7. **LP liquidity terms:** lock-up, redemption or tender mechanics, and any gates (`Q-LIQ-01`).
8. **Distribution schedule** (`GEN-11`).
9. **Fund-level debt terms:** maturities, fixed vs floating, and covenants (`GEN-09`).
10. **The default and recovery figures themselves**, with the periods covered (`HML-03`, `HML-04`).
11. **Single-largest sector exposure** (`CREDIT-02`).
12. **GP co-investment** (`GEN-01`).
13. **Realized net-to-LP track record** (`GEN-05`, `GEN-14`).
14. **Sponsor identity, regulatory history, minimum, fund size and vintage** (`GEN-02`).
15. **Valuation policy for marks**, including whether a third party values them. This is relevant because private-credit marks are smoothed (`05`).

The assumed inputs in §2 (gross return on NAV, incentive rate, hurdle, catch-up, hold) are all gaps from this list.

---

## 7. GP Alignment

- **Co-investment:** Not stated. Unverified (`GEN-01`).
- **Track record:** Not stated. **Unverified.** Only realized net-to-LP figures count (`GEN-05`, `GEN-14`).
- **Incentive alignment:** mixed.
  - **Positive:** the incentive fee has a hurdle and a high-water mark 🟢, so no carry is earned on recouping losses.
  - **Open:** with a two-part fee, the income leg can pay out quarterly on interest income while credit losses erode NAV, unless there is a total-return lookback. Whether one exists is not stated.
  - **Negative:** management fees on gross assets reward adding leverage and growing the book. The 1.0% rate above 1.0x leverage blunts the leverage incentive but doesn't remove it 🟡.
- **Affiliate fees:** Not stated. Administrator, servicing and any other affiliated providers need naming (`GEN-06`).

---

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID → `03` flag) | Bad-answer signal |
|---|---|---|
| 1 | **`Q-FEE-01` → `GEN-16`.** Complete fee schedule: the rate on each part of the incentive fee, plus servicing, admin, operating expenses and leverage costs. | "Standard market fees"; a partial list; "the PPM has it" without producing it |
| 2 | **`Q-FEE-04` → hurdle (`EQUITY-04`/`EQUITY-05` family).** What is the hurdle level, is it hard or soft, and what is the catch-up? | `04`: a hurdle below 6% or absent, or non-cumulative. For private credit specifically, `02` treats a hurdle below 5%, or a soft hurdle with a 100% catch-up, as aggressive |
| 3 | **`Q-FEE-03` → incentive mechanics.** Does the income incentive fee have a total-return lookback or clawback? What happens to fees already paid if losses later reduce NAV? | Can't explain the catch-up; "you get paid when we get paid"; no lookback, with the income fee paid regardless of realized losses |
| 4 | **Seniority and loan size, from `GEN-17`'s `03` response; no `04` question carries this.** What share of the book is first-lien vs second-lien or subordinated, and what is the average loan size? | A qualitative label ("predominantly senior secured") with no percentage breakdown. This is by analogy to `04`'s pattern of a substituted label standing in for the number |
| 5 | **`Q-RISK-06` → `CREDIT-01`** (largely answered; confirm in the documents). What are the target and maximum fund leverage, and how is leverage treated in the fee base? | Leverage presented as "conservative" with no number; a levered IRR presented as if unlevered |
| 6 | **`Q-DS-02` → `GEN-07`** (answered in principle). What are the levered and unlevered net IRRs, side by side? | Treats the levered IRR as the only relevant figure, or the unlevered figure sits at or below the 2yr Treasury |
| 7 | **`Q-RISK-05` → `HML-03`, `HML-04`.** What are the historical default and realized recovery rates, including 2020 and 2022–23, with workout timelines? | Default rate without recovery (or the reverse); "we've never had a loss"; silence on 2022–23 |
| 8 | **`Q-DS-03` → `GEN-13`.** What happens to NAV in a stress-default scenario at current leverage? | A single-point projection; "we underwrite conservatively" with nothing to show |
| 9 | **`Q-RISK-01` → `GEN-09`.** When do the fund's credit facilities or notes mature relative to the loan book, and what is the refinance or extension plan? | Maturities fall inside the book's life with "we'll refinance" and no terms; no plan if credit markets shut |
| 10 | **`Q-DIST-01` → `GEN-11`** (flag fired). What is the distribution schedule, and is it covered by net investment income? | "We'll distribute when the portfolio supports it"; no milestones; silence |
| 11 | **`Q-LIQ-01`.** What are my options if I need to exit before the fund's term ends: redemption or tender terms, gates, any secondary market? | "A secondary market may develop"; "we'll try to accommodate"; silence |
| 12 | **`Q-GP-01` → `GEN-01`.** How much of the GP's own capital is in the fund, on the same terms as LPs? | Co-invest is a fee waiver, not cash; a token amount; better terms than LPs |
| 13 | **`Q-GP-02` → `GEN-05`, `GEN-14`.** What is the track record restated as net-to-LP IRR on fully realized, exited funds or vintages? | Only gross or GP-level IRR; "most loans are still performing"; can't separate realized from marked |
| 14 | **`Q-GP-03` → `GEN-02`.** Any regulatory action, enforcement or investor litigation? | "Nothing material"; deflection; a search surfaces something they didn't disclose |
| 15 | **`Q-FEE-02` → `GEN-06`.** Which service providers (administrator, servicer, others) are GP-affiliated, what do they charge, and are those rates benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed |

**Nice-to-ask**
- **`CREDIT-02`'s `03` response:** what is the single-largest sector exposure?
- **`HML-05`'s `03` response:** does the management fee step down at any point? This escalates to must-ask if the fund has a finite life with an investment period.
- **`Q-GP-04` → `GEN-04`:** how have team size and credit-monitoring capacity grown alongside AUM? This matters for a large book of 400+ loans. Bad answer: AUM multiplied while the team stayed flat.
- **`Q-DIST-02`:** if the fund draws capital in stages, what is the call schedule and the penalty for a missed call? Bad answer: punitive dilution buried in the documents.
- **`Q-LIQ-02`:** when are tax documents delivered each year? Bad answer: "as soon as we can," or a history of late delivery.

---

## 9. Diligence Checklist

- [ ] Offering documents (PPM or prospectus) and the advisory agreement. Confirm the management-fee mechanics on gross assets, all incentive-fee terms, the lookback, and the high-water mark.
- [ ] Manager's Form ADV Part 2 (`02` provenance) and, if the BDC is SEC-registered, its periodic filings.
- [ ] Background and regulatory check on the manager and principals (`GEN-02`).
- [ ] A loan-tape or schedule-of-investments sample. Verify the seniority mix, average loan size, sector breakdown, largest-borrower exposures and the 400+ count.
- [ ] Source data behind the through-cycle default and recovery rates. Check the periods covered and how "default" is defined.
- [ ] Credit-facility and note agreements: maturities, rate type, covenants, and how close the fund runs to the asset-coverage limits.
- [ ] Valuation policy, third-party valuation agent, and auditor (smoothed marks, `05`).
- [ ] Realized net-to-LP track record by prior fund or vintage, with an independent source where possible.
- [ ] Redemption, tender or liquidity provisions, and any gate history.
- [ ] Administrator and servicer identities and fees (`GEN-06`).

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** This is a well-disclosed credit fund on the axes `01` treats as core: loan count, sector diversification, fund leverage, and through-cycle default and recovery, plus a levered IRR shown alongside the unlevered one. Leverage of about 1.1x sits below `02`'s 1.5x compounded-risk line. The transparent levered/unlevered presentation answers `CREDIT-01`'s central concern. No RED fires, and no GP-behavior or structural RED sits on stated terms. Disclosure is not substantially absent; the gaps are residual and become conditions.

**Biggest swing factor: the fee load on gross assets.** At 1.1x leverage, the management fee is about 310bps of NAV per year 🟡, above `02`'s >2% threshold, before an undisclosed incentive fee. On illustrative terms 🔴, total drag runs about 450–500bps. That leaves a base-case net around 9.2%, comfortably over HYG and the 2yr Treasury. A credit-loss bear case (4% defaults at 60% recovery, amplified 2.1x by leverage) drops net to about 6.2%, which fails the 300–400bps illiquidity hurdle. Because the fee is fixed on assets, it doesn't flex down when credit losses rise.

**Conditions to proceed:**
1. **Incentive-fee terms in writing** (rate, hurdle level, hard vs soft, catch-up, lookback), so total drag is computable. Re-run §4 on the real figures.
2. **Stated net IRR clears the floor.** The levered net IRR should clear the 2yr Treasury (4.87%) by the ~300–400bps hurdle, i.e. roughly **8–9% net or better**. The **unlevered net should be above the Treasury on its own**, so that leverage isn't manufacturing the whole premium (`05`, `CREDIT-01`). Leverage should supply no more than about 60% of the levered net (`GEN-07`).
3. **The seniority mix is predominantly first-lien**, consistent with the disclosed recovery rate (`GEN-17`).
4. **A realized net-to-LP track record** (`GEN-05`, `GEN-14`) and **meaningful cash GP co-investment** (`GEN-01`).
5. **Liquidity terms the LP can live with** (`Q-LIQ-01`) and fund-debt maturities that don't come due inside the book's life (`GEN-09`).

**Who it suits.** An income-oriented LP with a 3–7 year horizon (or acceptance of limited redemptions) who wants diversified, levered senior credit and accepts that leverage roughly doubles the hit from credit losses on NAV.

**What would have to be true.** Senior-secured credit quality holds through the cycle at roughly the disclosed loss rates. The spread between loan yields and the fund's cost of debt stays positive. The full fee stack, once disclosed, still leaves at least 300–400bps over the 2yr Treasury after fees.
