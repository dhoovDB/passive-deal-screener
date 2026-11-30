# Eval fixture 13
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pursue with conditions.** This is a well-disclosed, diversified, moderately levered private credit fund, and no RED flag fires. The conditions cover three open items: the loan book's seniority mix, the incentive-fee rates (not stated), and the fund's term and liquidity terms.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Private credit (fund) | 🟢 stated |
| Deal type | Private credit fund, BDC-style. Routes to `02` Private credit funds, `03` `GEN-` / `CREDIT-` flags, `05` HYG + 2yr Treasury comparator | 🟢 stated |
| Sponsor | Not stated | — |
| Geography | Not stated (borrower geography, fund domicile) | — |
| Minimum | Not stated | — |
| Hold / term | Not stated. `01` baseline for the class is 3–7 yrs. Evergreen versus closed-end, and any investment period, also not stated | — |
| Raise / fund size | Not stated beyond "large" | — |
| Portfolio | 400+ loans, diversified across sectors | 🟢 stated |
| Average loan size / largest sector | Not stated | — |
| Seniority position | Not stated | — |
| Fund leverage | ~1.1x, read as debt-to-equity (consistent with the 200% asset-coverage tier, which sits at 1.0x), disclosed, within standard range | 🟢 level / 🟡 basis |
| Management fee | 1.5% on gross assets; 1.0% on the assets that take coverage below 200% | 🟢 stated / 🟡 tier mechanics (see §4) |
| Incentive fee | Two-part, with a hurdle and a high-water mark; rates, hurdle level and catch-up not stated | 🟢 structure / rates not stated |
| Claimed return | Net IRR stated on a levered basis, unlevered figure also shown. The figures themselves were not in what you shared | 🟢 basis / figures not in hand |
| Credit history | Through-cycle default and recovery rates disclosed; figures not in what you shared | 🟢 disclosed / figures not in hand |

---

## 2. Return Stress-Test

**Swing assumptions (in order of impact):**
1. **Realized credit-loss rate** (default rate × (1 − recovery)), amplified by fund leverage.
2. **The spread between loan yields and the fund's own borrowing cost.** This is the source of the levered kicker.
3. **Fee and expense load.** The base fee runs on gross assets whether or not the book performs.

**Leverage arithmetic (🟡, from the stated 1.1x):** gross assets ≈ 2.1x NAV. Every 100 bps of annual credit loss on the loan book costs the LP about **210 bps** of NAV return. Every 100 bps of narrowing between loan yield and borrowing cost costs about **110 bps**.

| Case | Assumptions | LP net outcome |
|---|---|---|
| **Bull** | Losses at the low end of the GP's own through-cycle history. Recoveries near the top of `01`'s ~60–80% senior-secured band. Borrowing-cost spread holds | At or above the stated levered net IRR |
| **Base** | Losses at the disclosed through-cycle average | The stated levered net IRR (figure not in hand; `01` class band 8–12% net) |
| **Bear** (🔴 illustrative) | Defaults rise to 5% with recovery at the bottom of `01`'s band (60%), so 2.0% annual loss on assets, about 420 bps off NAV return. Add 100 bps of spread compression, about 110 bps more | A 10% stated net falls to **~4.7%** for that period. That is below HYG (4.83%) and the 2yr Treasury (4.87%), so the illiquidity premium is gone |

Replace the bear inputs with the GP's own worst through-cycle year once you have it. `03`'s calibration point applies here: 2% defaults at 40% recovery (1.2% loss, about 250 bps of NAV at this leverage) is worse than 5% defaults at 90% recovery (0.5% loss, about 105 bps). Recovery matters as much as default.

**Versus the public comparator** (`scripts/benchmark_comparator.py --deal-type private-credit`). The deal's figure wasn't supplied, so these rows run the `01` class band. Hold is not stated, so both ends of the `01` 3–7 yr range are shown (🔴 assumed hold):

| Net-to-LP IRR | Premium over HYG (4.83%) | 5-yr lock-up (hurdle ~300–400 bps) | 7-yr lock-up (hurdle ~400–600 bps) | Spread over 2yr Treasury (4.87%) |
|---|---|---|---|---|
| 8% | 317 bps | Clears (thin) | Thin / fails | 313 bps |
| 10% | 517 bps | Clears comfortably | Clears (thin) | 513 bps |
| 12% | 717 bps | Clears comfortably | Clears comfortably | 713 bps |

- **The 2yr Treasury is the tighter floor at this snapshot.** It yields 4.87%, above HYG's 4.83% trailing 10yr (`05`), so read the spread against both.
- **Run two tests on the GP's actual figures.**
  - (a) The levered net IRR against the row it falls in.
  - (b) **The unlevered figure against the same bar.** If the unlevered return alone clears HYG plus the illiquidity hurdle, the asset story stands on its own. If only the levered figure clears, fund leverage is manufacturing the spread (`05` → `CREDIT-01`). The disclosure exists to make this test possible; use it.
- **Caveats (`05`).** Clearing the spread is necessary, not sufficient: the median fund trails its marketed figure. Private-credit vehicles also report smoothed marks, so the fund's apparent low volatility understates true risk. Don't read this as bond-like.

---

## 3. Where LP Returns Come From

- **Cash flow: the dominant source (🟡).** The return is contractual interest income across 400+ loans. There is no terminal-value or exit-cap assumption, so `GEN-08` (>60% from exit) does not apply.
- **Leverage: measurable but not yet measured.** The leverage contribution is **levered net IRR minus unlevered net IRR**, and both are disclosed. Flag it under rule 4 if (levered − unlevered) ÷ levered exceeds 60%. Until you have the figures, the leverage share is open (🔴 unknown). There is no cap-rate-compression component in a loan book, so the `GEN-07` financing-story pattern does not fire on what's stated.
- **Exit / principal.** Capital comes back through loan repayment and NAV realization, not an asset sale. The exposure is valuation: NAV is the fund's own mark until loans repay.

---

## 4. Fee Stack Summary

**Gross-to-net drag: ~310 bps/yr of NAV from the disclosed terms (base fee only). The total is not computable from disclosure.** Illustratively, adding a `02`-midpoint incentive fee gives **~460–480 bps/yr**.

| Fee | This deal | `02` norm (private credit) | Status |
|---|---|---|---|
| Base management fee | 1.5% of gross assets; 1.0% on assets beyond 1.0x debt-to-equity (below 200% coverage) | 1–2% of committed capital in the investment period, 1–1.5% of invested capital after; aggressive >2% | 🟡 **≈3.1% of NAV at 1.1x**: 1.5% × 2.0x NAV + 1.0% × 0.1x NAV. On the equity base `02`'s range uses, that is above the >2% line |
| Incentive fee, income part | Stated, with hurdle | 10–20% above a 5–7% hurdle; aggressive >25% or hurdle <5% | Rate and hurdle level not stated |
| Incentive fee, capital-gains part | Stated, with high-water mark | High-water mark usual | Rate not stated; HWM is LP-favorable 🟢 |
| Hurdle type / catch-up | Not stated | Hard hurdle more LP-favorable; soft hurdle with 100% catch-up aggressive | Not stated |
| Servicing fee | Not stated | 0.25–0.5% of loan balance | Not stated (may sit at the loan level) |
| Admin / IR | Not stated | $1–3k per LP or 0.1–0.3% of capital | Not stated |
| Fund-level leverage costs | Leverage disclosed; cost not stated | *Variable*; verify leverage and IRR basis | Leverage and IRR basis 🟢; interest cost not stated |
| Affiliate fees | Not stated | Disclose and benchmark (`GEN-06`) | Not stated |
| Feeder / wrapper layer | Not stated | +50–150 bps/yr if accessed through a feeder | Confirm you're buying direct |

**Calculator runs** (`scripts/fee_drag_calculator.py`; undisclosed fees passed as `0`, one-time fees `0`, 5-yr hold 🔴 assumed):
- **Disclosed terms only:** `--mgmt-fee 3.1 --carry 0` gives **310 bps/yr** recurring drag. This is a floor, not a total.
- **Illustrative incentive fee** (🔴 `02` midpoint: 15% carry, 6% hurdle, 100% catch-up). At an illustrative 12–14% gross levered return, the incentive fee adds 149–169 bps, for a **total of 459–479 bps/yr**.
- **Model limits.** The calculator models a bullet-exit waterfall on a simple pref, not a quarterly income fee, and does not model the high-water mark (which only reduces drag after losses). Treat the incentive line as an order-of-magnitude figure.

**What this does and doesn't change.**
- The stated IRR is *net*, so the fee load is already inside it. Fees don't move the §2 benchmark read, provided "net" means net of the incentive fee *and* fund expenses (confirm via `Q-FEE-01`).
- The fee load matters in three places:
  - how much of the gross spread you keep;
  - bear-case rigidity, because a fee on gross assets doesn't shrink until assets are written down;
  - alignment, because a fee on gross assets pays the manager more for adding leverage. The 1.0% tier above 1.0x partly blunts this.

If the tier works differently from the reading above, the effective base fee moves. With everything at 1.5% it would be ~315 bps. Confirm the mechanics in the fee table.

---

## 5. Red Flags

**RED:** none.

**YELLOW**
- **`GEN-17` (essential category disclosure absent): seniority position not stated, nor average loan size.** `01` lists both as essential for private credit. Exposure: the `01` Low-Med risk tier and the ~60–80% recovery band assume *senior secured* loans. A meaningful second-lien or subordinated slice pushes recoveries lower, and the 2.1x gross-asset exposure amplifies the difference. 🟢 absence.
- **`GEN-16`, partial (fee disclosure incomplete).** The incentive-fee *structure* is disclosed, but its rates, hurdle level, hard/soft hurdle and catch-up are not, and neither are fund operating and leverage expenses. The library rates `GEN-16` YELLOW–RED for full non-disclosure; it is rated YELLOW here because the structure is stated. Exposure: total gross-to-net drag is not computable (§4). 🟢 absence.
- **`GEN-11` (no distribution schedule): a net IRR quoted without a distribution schedule** (proactive trigger). Exposure is lower for an income vehicle than for an equity deal, but the cadence and split of income versus capital return are unknown. 🟢 absence.
- **Fee-base observation (`02` threshold; no `03` ID).** A 1.5% fee on gross assets at 1.1x is about 310 bps of NAV, above `02`'s >2% aggressive line when restated on equity (🟡). It travels with the leverage family (`CREDIT-01`, considered below) because the fee base grows with borrowing.

**Considered, not fired**
- **`CREDIT-01` (fund-level leverage).** Leverage is disclosed at ~1.1x, under `02`'s 1.5x threshold, and the IRR is shown levered *and* unlevered. That is the `Q-RISK-06` good answer: the flag's failure mode (hidden leverage, levered IRR presented as unlevered) is resolved. The residual loss amplification is quantified in §2. 🟢
- **`CREDIT-02` (sector concentration).** 400+ loans across sectors. The single-largest-sector weight is still worth a number. 🟢
- **`HML-03` / `HML-04` (default / recovery not disclosed).** Both are disclosed through-cycle. 🟢
- **`HML-05` (no fee step-down).** No step-down is stated, but the fund's term and investment period are not stated either. It is a probe, not fired.
- **`GEN-07` / `GEN-08` (financing story / exit-dependent IRR).** The return is income-driven and the unlevered figure is shown. The `GEN-07` share test is pending the numbers (§3); `GEN-08` does not apply. The financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`) does not fire.
- **`GEN-01`, `GEN-05`, `GEN-14` (co-invest and track-record realization).** Unknown, and not fired on assumption. All three are must-asks.
- **`GEN-02`, `GEN-06`, `GEN-09`, `GEN-13` (regulatory history, affiliate fees, credit-facility maturity, downside case).** Probes. The sponsor is unnamed, and affiliates, facility maturity and the bear case are unstated.
- `EQUITY-` and `PREF-` flags don't apply to a debt fund.

---

## 6. Missing Disclosures

Against the `01` Private Credit essentials and the `02` private-credit fee inventory:

- **Seniority position:** the first-lien, second-lien and subordinated mix (`01` essential; `GEN-17`).
- **Average loan size** (`01` essential; loan count is given).
- **Sector mix detail:** the breakdown and the largest single-sector weight (`01` essential; diversification is asserted, not quantified).
- **Incentive-fee rates, hurdle level, hard/soft hurdle, catch-up** (`02`; `GEN-16`).
- **Fund expenses:** admin/IR, servicing, the interest cost of fund leverage, and any affiliate fees (`02`).
- **Fund term:** evergreen or closed-end, investment period, any fee step-down (`01` hold; `02` step-down; `HML-05`).
- **Distribution schedule** (`GEN-11`).
- **LP liquidity:** redemption or tender terms, and any lock-up (`Q-LIQ-01`).
- **Fund credit-facility terms:** maturity relative to the loan book, covenants, borrowing cost (`GEN-09` probe).
- **GP co-investment** (`GEN-01` probe).
- **Track-record basis:** realized versus marked, and vintage coverage (`GEN-14` / `GEN-05` probes).
- **Sponsor identity, geography, minimum, fund size.**
- **Valuation policy for marks** (`05` smoothed-marks caveat).

These are disclosed but not in what you shared, and are needed to finish the screen: the levered and unlevered net IRR figures, and the through-cycle default and recovery figures. Supply them to re-run §§2–3 with real inputs.

---

## 7. GP Alignment

- **Co-investment: not stated, unverified.** The amount, whether it is cash, and whether it is pari-passu are all open (`Q-GP-01`).
- **Track record: unverified.** A net IRR is stated, but not whether it is realized or marked, nor which vintages it covers. A BDC-style book carries a large marked component, and marks-only figures are unverified by rule (`GEN-14`, `GEN-05`; `Q-GP-02`).
- **Incentive alignment: structurally sound so far (🟢).**
  - A hurdle plus a high-water mark is the LP-favorable shape in `02`.
  - Still open: whether the hurdle is hard or soft and what the catch-up is (`02`: a soft hurdle with 100% catch-up is aggressive).
  - Also open (🟡): whether the income part of the fee can be earned while capital losses accrue.
- **Fee base: a mild misalignment (🟡).** A fee on gross assets pays the manager for leverage as well as performance. The 1.0% tier above 1.0x reduces the marginal incentive.
- **Affiliate fees: not stated** (`Q-FEE-02`).
- **Disclosure quality: a positive signal (🟢).** Volunteering both the unlevered IRR and through-cycle loss data is what the good answers to `Q-RISK-06` and `Q-RISK-05` look like.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Flag | Bad-answer signal |
|---|---|---|---|
| (`GEN-17`; from `01`, no dedicated `04` entry) | "What is the seniority mix of the book (first lien, second lien, subordinated) by value, and the average and largest loan size?" | `GEN-17` | "Senior secured" with no first-lien/second-lien split; a unitranche/second-lien slice that surfaces only on follow-up; no loan-size distribution |
| `Q-FEE-01` | "Can you provide the complete fee schedule, including incentive-fee rates, hurdle level and catch-up, plus all fund operating and leverage expenses?" | `GEN-16` | "Standard market fees"; partial list; "the PPM has it" without producing it |
| `Q-FEE-04` (adapted to a credit hurdle) | "What is the hurdle rate, is it hard or soft, what is the catch-up, and is the hurdle cumulative?" | `GEN-16`; `02` hurdle norms | Hurdle below 5%; soft hurdle with 100% catch-up; can't explain how the high-water mark interacts with the income part |
| `Q-RISK-05` | "What are your historical default and realized recovery rates, including through 2020 and 2022–23?" | `HML-03`, `HML-04` (disclosed; confirm the window and compare recovery to `01`'s ~60–80%) | Default without recovery or vice versa; "we've never had a loss"; silence on 2022–23 |
| `Q-RISK-06` | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" (Largely answered; ask for both figures and the facility cost) | `CREDIT-01` | Won't give the numbers behind the stated basis; "leverage is conservative" with no cost of funds |
| `Q-DS-02` | "Strip out leverage: what is the unlevered return?" (Shown; get the figure to run the §2/§3 tests) | `GEN-07` | Treats the levered IRR as the only relevant number; the unlevered figure doesn't clear HYG plus the hurdle |
| `Q-DS-03` | "What is the return under a bear case: elevated defaults, low recoveries, borrowing-cost spread compression?" | `GEN-13` | Single-point projection; "we underwrite conservatively" with nothing to show |
| `Q-RISK-01` (adapted to the fund credit facility) | "When does the fund's credit facility mature relative to the loan book, and what happens if it can't be renewed on current terms?" | `GEN-09` | Facility matures inside the book's life; "we'll refinance" with no terms; covenant-driven forced deleveraging not addressed |
| `Q-DIST-01` | "What is the distribution schedule, and how much of each distribution is net investment income versus return of capital?" | `GEN-11` | "We'll distribute when the portfolio supports it"; no split of income versus capital |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund's term ends?" | — | "A secondary market may develop"; "we'll try to accommodate"; tender or redemption limits undisclosed |
| `Q-GP-01` | "How much of your own capital is in the fund, on the same terms as LPs?" | `GEN-01` | Co-invest is a fee waiver, not cash; token amount on better terms |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized loans and funds only?" | `GEN-05`, `GEN-14` | Only marked or portfolio-level IRR; "most loans are still performing"; can't separate realized from marked |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | `GEN-02` | "Nothing material"; a search surfaces something undisclosed |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates benchmarked?" | `GEN-06` | "All arm's-length" without naming providers; affiliate fees undisclosed |

**Nice-to-ask**

| ID | Question | Flag | Bad-answer signal |
|---|---|---|---|
| (`CREDIT-02` response) | "What is the sector breakdown, and your single-largest-sector exposure?" | `CREDIT-02` (not fired) | "Diversified" with no breakdown |
| (`HML-05` response) | "Does the management fee step down after the investment period?" | `HML-05` (probe) | No step-down in a long-dated vehicle; full fee on gross assets through wind-down |
| `Q-FEE-03` (adapted) | "Is the incentive fee calculated on a cumulative or total-return basis, so earlier losses offset later fees?" | Credit analog of `EQUITY-01` / `EQUITY-02` (not applicable as written) | Income fee paid quarter by quarter with no lookback while NAV is falling |
| `Q-GP-04` | "How have headcount and monitoring capacity grown alongside AUM?" | `GEN-04` | 400+ loans monitored by a flat team; no named portfolio-monitoring function |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed call?" | — | "Calls as needed"; punitive dilution buried in the docs |
| `Q-LIQ-02` | "When are annual tax documents delivered, and have you met that date historically?" | — | "As soon as we can"; a history of extensions |
| (`05` caveat) | "How are loans valued: third-party valuation, how often, and how did marks move in 2022–23?" | — | Manager-only marks; no third-party valuation agent; marks that barely moved through stress |

---

## 9. Diligence Checklist

- **Offering documents:** the PPM or prospectus fee table, the incentive-fee calculation exhibit, and the fund's term and redemption provisions.
- **Audited financials** and the schedule of investments, to verify loan count, seniority, sector mix and loan sizes. If it is a registered BDC, its public filings also apply.
- **Credit history reconciliation:** check the disclosed default and recovery rates against audited realized losses and non-accruals across 2020 and 2022–23.
- **Credit facility agreement:** maturity, covenants, borrowing cost, and asset-coverage triggers.
- **Valuation:** the third-party valuation agent's reports and the valuation policy.
- **Background and regulatory check** on the manager and principals (SEC / FINRA / state actions, investor litigation).
- **Service providers:** confirm the independence of the administrator, auditor and custodian, and identify affiliated providers.
- **Access route:** if you'd come in through a feeder or platform, get its fee layer separately.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

- **Why it's a merits verdict, not "as presented."** Most of what `01` treats as essential for private credit is disclosed, and disclosed the way the question bank's *good* answers look:
  - leverage ratio, within `02`'s range;
  - the IRR basis, levered *and* unlevered;
  - loan count and sector diversification;
  - through-cycle default and recovery.

  The core return story is underwritable once the figures are in hand. The absences below are residual, so they become conditions rather than the verdict.
- **Biggest swing factor: realized credit losses amplified by leverage.** At ~1.1x, gross assets are about 2.1x NAV, so each 100 bps of annual loss on the book costs the LP about 210 bps. A credit-cycle year with losses at the bottom of `01`'s recovery band can take a 10% net return below HYG and the 2yr Treasury for that period (§2). The fee on gross assets keeps running through it.
- **Conditions to clear before committing:**
  1. **Seniority (`GEN-17`).** The book is predominantly first-lien senior secured, the basis for `01`'s risk tier and ~60–80% recovery band. A material second-lien or subordinated slice re-opens the screen.
  2. **Unlevered test (`CREDIT-01`, `GEN-07`).** The unlevered net figure itself clears HYG (4.83%) and the 2yr Treasury (4.87%) by a meaningful margin, and leverage is under 60% of the levered return. Otherwise the spread is leverage-made.
  3. **Fee terms (`GEN-16`).** Incentive-fee rates and the hurdle sit within `02` (10–20% over a 5–7% hurdle, not a soft hurdle with 100% catch-up). The stated net IRR must be net of the incentive fee and all fund expenses. Confirm the ~3.1%-of-NAV base-fee reading.
  4. **Liquidity and term (`Q-LIQ-01`, `GEN-11`).** You know the hold or redemption terms and the distribution cadence. On a 7-yr lock-up, an 8% net is thin against the ~400–600 bps hurdle.
  5. **Track record and co-invest (`GEN-14`, `GEN-05`, `GEN-01`).** A realized net-to-LP record and cash co-invest on LP terms.
- **Who it suits.** An income-oriented LP who can accept a multi-year lock-up and levered credit risk, and who sizes it as credit exposure rather than a bond substitute. Smoothed marks will understate how volatile it really is (`05`).
- **Who it doesn't suit.** Anyone needing liquidity on demand, or treating the reported low volatility as low risk.
