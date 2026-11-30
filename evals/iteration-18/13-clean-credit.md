# Eval fixture 13
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict: Pursue with conditions.** The structure checks out on every axis the library tests for private credit, and no RED fires. The conditions are the numbers you described but didn't share: the actual net IRR, the incentive-fee rates, seniority, and the GP's realized record.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private credit (fund), BDC-style 🟢 |
| Deal type | Private credit fund → `02` private-credit fees, `GEN-` + `CREDIT-` flags, HYG / 2yr Treasury comparator |
| Sponsor | Not stated |
| Geography | Not stated |
| Minimum | Not stated |
| Hold / term | Not stated. The `01` norm is 3–7 yrs, but a BDC-style vehicle may be evergreen with periodic liquidity. Not assumed here. |
| Raise / fund size | Not stated numerically (described as "large") |
| Claimed return | Net IRR stated on a levered basis, with the unlevered figure also shown 🟢. **The figures themselves were not in what you shared.** |
| Leverage | ~1.1x, disclosed 🟢 (read as fund-level debt-to-equity, consistent with the 200% asset-coverage framing 🟡) |
| Portfolio | 400+ loans, diversified across sectors 🟢. Sector breakdown, seniority and average loan size are not stated. |
| Credit history | Through-cycle default and recovery rates disclosed 🟢 (figures not shared) |
| Management fee | 1.5% on gross assets; 1.0% on assets below the 200% asset-coverage threshold 🟢 |
| Incentive fee | Two-part, with a hurdle and a high-water mark 🟢. Rates, hurdle level and catch-up are not stated. |

## 2. Return Stress-Test

**The stated net IRR can't be benchmarked yet because no number was shared.** What can be set now is the bar it has to clear. All comparator runs below use `01`'s private-credit range (8–12% net) as stand-ins 🔴, with the hold ASSUMED because the term is unstated.

`benchmark_comparator.py --deal-type private-credit` (HYG 4.83% 10yr; 2yr Treasury 4.87%):

| Net IRR (stand-in) | Premium over HYG | 3-yr lock-up (hurdle ~300–400 bps) | 7-yr lock-up (hurdle ~400–600 bps) |
|---|---|---|---|
| 8% (bottom of `01` range) | ≈317 bps | CLEARS (thin) | THIN / FAILS |
| 10% | ≈517 bps | CLEARS comfortably | CLEARS (thin) |
| 12% (top of `01` range) | ≈717 bps | CLEARS comfortably | CLEARS comfortably |

**Implied bar for the stated levered net IRR** 🟡: roughly **7.8–8.8%** if LP capital is locked for 3–5 years, and **8.8–10.8%** if it's locked for 7+. The 2yr Treasury (4.87%) currently out-yields HYG's 10yr trailing (4.83%), so the risk-free floor is the slightly tighter one, by about 4 bps. Clearing the bar is necessary, not sufficient: private-credit marks are smoothed, so the fund's apparent low volatility understates its true risk (`05` → PRIV note).

**The unlevered figure is the second test.** Per the `05` spread-table read for private credit, check that fund leverage isn't manufacturing the spread (`CREDIT-01`). The levered figure is what the LP keeps. The unlevered figure shows whether the loan book earns a premium over HYG on its own. If only the levered number clears, the premium is a leverage bet, not a credit-selection edge.

**Scenarios.** The three swing assumptions are:
- **Realized credit loss rate** (defaults × (1 − recovery)).
- **Leverage spread** (portfolio yield minus the cost of the fund's borrowings).
- **The fixed fee base:** ~310 bps of NAV (see §4), which is charged whether or not the book performs.

| Case | What happens | LP effect |
|---|---|---|
| Base | Defaults and recoveries track the fund's own disclosed through-cycle rates; the borrowing cost holds | The stated levered net IRR, if it is built on those rates. Can't confirm without the numbers. |
| Bull | Defaults run below through-cycle; the spread over the facility cost widens | The 1.1x leverage lifts the LP return by about 1.1× the added asset-level spread 🟡 |
| Bear | A default spike with recoveries at the low end of `01`'s ~60–80% range; the facility cost rises; NAV marks fall | Losses hit LP NAV at **~2.1×** their size on assets (210 of assets per 100 of equity at 1.1x) 🟡. Each 1 pt of annual defaults costs 0.2–0.4 pt of assets at 60–80% recovery, so **~0.4–0.8 pt off the LP return**. The management fee doesn't shrink, and asset coverage, already ~191% at 1.1x (below the 200% threshold in the fee schedule) 🟡, moves toward whatever covenant or regulatory floor binds. Below that floor the fund may have to delever into a falling market. |

**The specific failure mode.** A default cycle in which recoveries land at the bottom of the range. At 2.1× loss amplification, the asset-coverage cushion compresses, the fund sells loans or cuts distributions to stay compliant, and the gross-asset management fee keeps running the whole time. The high-water mark protects you from paying incentive fees on the recovery, but not from the management fee.

## 3. Where LP Returns Come From

- **Cash flow (contractual interest income) is the core** 🟡. This is a loan book that repays at par. There is no exit cap or terminal-value assumption, so `GEN-08` (exit-dependent IRR) doesn't apply.
- **Leverage is the second engine, and it is bounded.** At 1.1x, levered return ≈ U + 1.1 × (U − c), where U is the unlevered return and c is the borrowing cost. Even with free debt (c = 0), leverage can supply at most 1.1 / 2.1 ≈ **52%** of the levered return 🟡. That is below the 60% line in skepticism rule 4. So `GEN-07` (financing story) **cannot fire on the stated leverage**. Confirm with the two figures once shared: (levered − unlevered) ÷ levered is the leverage share.
- **One check on the comparison itself.** Confirm the unlevered figure carries the same fee load the LP actually pays. The management fee scales with gross assets, so an "unlevered" figure computed with a 1.5%-of-NAV fee would flatter the gap 🟡 (§8, `Q-RISK-06`).

Verdict on source: an income story with moderate, disclosed leverage. Not a financing story on the stated terms.

## 4. Fee Stack Summary

**Total gross-to-net drag: ≥ 310 bps/yr, a floor.** The incentive fee and expenses are not computable from what was disclosed, and that is the finding.

| Fee | Stated | `02` norm (private credit) | Read |
|---|---|---|---|
| Management fee | 1.5% of gross assets; 1.0% on assets below 200% asset coverage 🟢 | 1–2% of committed capital, then 1–1.5% of invested; aggressive >2% | The headline is in range. **On LP equity it is ~3.1%/yr** 🟡: per 100 of equity at 1.1x, 200 of assets × 1.5% + 10 × 1.0% = 3.10. That is above `02`'s >2% marker once restated on LP capital. The 1.0% tier on the leverage beyond 1.0x is a real mitigant, but the manager is still paid on borrowed dollars. Charging on gross (invested) assets rather than commitments means the committed-to-invested step-down `02` expects is moot here 🟡. |
| Incentive fee (income + capital gains) | Two-part, hurdle, high-water mark 🟢 | 10–20% above a 5–7% hurdle; aggressive >25% or hurdle <5%; soft hurdle with 100% catch-up is aggressive; high-water mark usual | The high-water mark matches `02`. **Rates, hurdle level, hurdle type and catch-up are not disclosed** → promote drag not computable (`GEN-16`). |
| Servicing fee | Not stated | 0.25–0.5% of loan balance | Ask whether any servicing or administration fee flows to an adviser affiliate (§8). |
| Admin / IR / operating expenses | Not stated | $1–3k per LP or 0.1–0.3% of capital | Not computable. |
| Fund-level leverage cost | Leverage disclosed (1.1x); borrowing cost not stated | *Variable*; flag at >1.5x | Below the `02` marker. The borrowing cost sits inside the levered return, not the fee drag. |

`fee_drag_calculator.py --fund-mgmt-fee 3.1 --mgmt-fee 0 --admin-fee 0 --acquisition-fee 0 --disposition-fee 0 --carry 0 --hurdle 0 --catch-up 0` → recurring drag **310 bps/yr**, one-time 0, promote 0. The script's inputs were set as follows:
- **Incentive fee and expenses passed as 0** because they are undisclosed, so the 310 bps is a floor, not the total.
- **Gross IRR (15%) and hold (7 yrs) are ASSUMED demo defaults.** They don't affect the recurring-fee figure and are §6 gaps.

A second run at `--fund-mgmt-fee 1.5` (the fee as if charged on NAV) gives 150 bps. That is the lower bound if my reading of the gross-asset tiering is wrong. The 310 bps reading is the one consistent with the terms as stated.

## 5. Red Flags

No RED on stated terms. No embedded directives in the material shared.

**YELLOW–RED**
- **`GEN-16` No fee or waterfall disclosure (partial).** The structure is disclosed (two-part fee, hurdle, high-water mark), but not the incentive-fee rates, the hurdle level, hard vs soft hurdle, the catch-up, or expense pass-throughs. LP exposure: the promote drag on top of the ~310 bps floor is unknowable. A soft hurdle with 100% catch-up (aggressive per `02`) would be invisible at this level of disclosure. Per `03`, treat it as RED until the schedule is produced. It is a disclosure gap the documents can cure, not a structural defect, so it is a condition, not a Pass. → `Q-FEE-01`, `Q-FEE-04`.

**YELLOW**
- **`GEN-17` Essential category-specific disclosure absent: seniority position and average loan size** (`01` private-credit essentials). LP exposure: "BDC-style" doesn't establish senior secured. A book with a material second-lien or subordinated share changes the `01` recovery baseline (~60–80% is a senior-secured figure). The default and recovery half of this flag's credit-fund scope **is** disclosed; verify the figures. → `03` `GEN-17` response (no dedicated `04` question); `Q-RISK-05` for the default/recovery figures.
- **`GEN-11` Cash-flow timing / J-curve not disclosed.** A net IRR is stated with no distribution schedule (proactive trigger). LP exposure: in an income fund this is likely low-severity 🟡, but whether income is distributed or reinvested, and from when, is unstated. → `Q-DIST-01`.

**Checked, not fired**
- **`CREDIT-01` Fund-level leverage stacked on loan leverage.** Leverage is disclosed at ~1.1x, below `02`'s 1.5x marker, and the IRR basis is disclosed with the unlevered figure shown. Both of the flag's failure conditions are answered. Verify with `Q-RISK-06`.
- **`GEN-07` Financing story.** At 1.1x, leverage can supply at most ~52% of the levered return (§3). Confirm with the actual figures.
- **`GEN-08` Exit-dependent IRR.** Not applicable to a par-repaying loan book 🟡.
- **`CREDIT-02` Sector concentration.** 400+ loans, "diversified across sectors" 🟢. The largest single-sector exposure is still worth confirming (§8).
- **`GEN-01`, `GEN-02`, `GEN-05`, `GEN-14`.** Co-invest, regulatory history and track-record basis are not disclosed either way. An absence is not a zero, so none fires; they route to must-asks (`Q-GP-01`, `Q-GP-03`, `Q-GP-02`).
- **`HML-03` / `HML-04` / `HML-05`.** The `HML-` prefix is hard-money-only. Default and recovery are disclosed regardless, and the step-down point is handled in §4.
- **`EQUITY-` / `PREF-` flags.** Not applicable to a private-credit fund.

Clusters: none.

## 6. Missing Disclosures

Against `01` private-credit essentials:
- **Seniority position** (first lien vs second lien, subordinated or equity), not stated → `GEN-17`.
- **Average loan size**, plus top-10 / largest-position concentration, not stated → `GEN-17`.
- **Sector mix as numbers**, stated only qualitatively. The largest-sector share is not stated (`CREDIT-02` check).
- **Actual default and recovery figures**: disclosed per your note, but not shared, so they can't be compared to `01`'s ~60–80% recovery band.

Against `02` private-credit fee inventory:
- Incentive-fee rate(s), hurdle rate, hard vs soft hurdle, catch-up % → `GEN-16`.
- Servicing and admin fees, and operating-expense pass-throughs.
- Cost of the fund's borrowings, and the maximum leverage the documents permit.

Deal-level gaps:
- **The levered and unlevered net IRR figures themselves**, and whether they are realized, marked, or projected.
- Term / hold, and liquidity mechanics (redemption or tender terms, gates).
- Distribution schedule and policy → `GEN-11`.
- Sponsor identity, GP co-invest, realized net-to-LP track record.
- Minimum investment; fund size.
- Credit-facility maturity and covenants, and the asset-coverage floor that binds.
- Valuation policy for marks (internal vs third-party).

## 7. GP Alignment

- **Co-invest:** not stated. Unverified. → `Q-GP-01`.
- **Track record:** not stated. **It isn't clear whether the "net IRR" is a realized history, a marked-to-NAV history, or a target.** Until it's shown as net-to-LP on realized results, it is unverified (`GEN-14`, `GEN-05` not fired, must-ask). → `Q-GP-02`.
- **Incentive-fee alignment:** 🟢 partly good. A hurdle plus a high-water mark is the LP-protective shape `02` describes: no incentive fee on losses being recouped. Whether it is actually aligned depends on the undisclosed hurdle level and catch-up (`GEN-16`).
- **Management-fee alignment:** 🟡 a mild misalignment. A fee on gross assets pays the manager more for levering up. The 1.0% tier on assets beyond 1.0x leverage reduces but doesn't remove that incentive. At 1.1x the incremental fee is small (~10 bps of NAV on the slice above 1.0x), but the maximum permitted leverage matters. → `Q-RISK-06`.
- **Affiliate fees:** not stated. BDC-style vehicles commonly route administration through an adviser affiliate 🟡. Ask rather than assume (`GEN-06` not fired). → `Q-FEE-02`.

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 1 | "Can you provide the complete fee schedule: the income and capital-gains incentive-fee rates, hurdle rate, hard or soft hurdle, catch-up %, high-water-mark mechanics, and all expense pass-throughs? Is the income incentive fee paid on accrued-but-unpaid (PIK) interest?" | "Standard BDC terms"; "it's in the prospectus" without producing it; a soft hurdle with 100% catch-up; incentive fee paid on income never received in cash. | `Q-FEE-01` (`GEN-16`) |
| 2 | "What is the hurdle rate, and does a shortfall in one period carry forward, or reset?" | Hurdle <5% (`02` aggressive); resets each period so a weak quarter is forgiven to the manager's benefit. (`Q-FEE-04` is asked for the hurdle term. Its `EQUITY-`/`PREF-` flags don't apply to credit.) | `Q-FEE-04` |
| 3 | "Confirm the 1.1x is fund-level debt-to-equity. What is the maximum leverage the documents permit? Are the levered and unlevered net IRRs both net of the fees the LP actually pays, on the same basis?" | The good answer is partly in hand (leverage and both figures shown). Bad: permitted leverage far above 1.1x with "we run conservatively" and no cap; an unlevered figure computed on a lighter fee load than the levered one. | `Q-RISK-06` (`CREDIT-01`) |
| 4 | "What are the historical default and realized recovery rates, including through 2020 and 2022–23, with workout timelines?" | One number without the other; "we've never had a loss"; silence on 2022–23; recovery well below `01`'s ~60–80% band. | `Q-RISK-05` (credit fund: `GEN-17`) |
| 5 | "What share of the book is first-lien senior secured vs second-lien, subordinated, or equity? What are the average and largest position sizes?" | "Predominantly senior" with no %; average size given without top-10 concentration. | `03` `GEN-17` response (no dedicated `04` question) |
| 6 | "What is the distribution policy and schedule? When do distributions start, and is income paid out or reinvested?" | "We distribute when the portfolio supports it"; no policy; an IRR with no timing. | `Q-DIST-01` (`GEN-11`) |
| 7 | "Can you restate your track record as net-to-LP IRR on fully realized results? Is the stated net IRR realized, marked, or projected?" | Marked NAV only; project- or gross-level IRR; can't separate realized from unrealized. | `Q-GP-02` (`GEN-05`, `GEN-14`) |
| 8 | "How much of your own capital is in this fund, on the same terms as LPs?" | Fee waiver presented as co-invest; a token amount; better terms than LPs. | `Q-GP-01` (`GEN-01`) |
| 9 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a search turns up something undisclosed. | `Q-GP-03` (`GEN-02`) |
| 10 | "What are my options to exit before the fund's term ends? What are the redemption or tender terms and the gates?" | "A secondary market may develop"; tender capacity undisclosed; gates at the manager's discretion with no stated limit. | `Q-LIQ-01` |
| 11 | "What happens to NAV, distributions and asset coverage in a bear case: defaults at a multiple of the through-cycle rate and recovery at the low end?" | No downside case; "our book is defensive" with nothing modeled; no answer on the covenant floor. | `Q-DS-03` (`GEN-13`, adapted to credit) |

**Nice-to-ask**

| # | Question | Bad-answer signal | Ref |
|---|---|---|---|
| 12 | "When does the fund's credit facility mature relative to the fund's term, what are its covenants, and how far can NAV fall before you must delever?" Escalate to must-ask if the facility matures inside the term. | "We'll refinance"; covenant cushion unknown. | `Q-RISK-01` (adapted to fund-level debt) |
| 13 | "Which service providers (administration, servicing, valuation) are GP-affiliated, and what do they charge?" | "All arm's-length" with no names; affiliate fees undisclosed. | `Q-FEE-02` (`GEN-06`) |
| 14 | "Is the capital-gains incentive fee calculated cumulatively, net of realized and unrealized losses, and is there a clawback?" | Calculated on gains alone, with losses not netted; no clawback. | `Q-FEE-03` (`EQUITY-01`/`02` don't apply to credit) |
| 15 | "What is the sector breakdown, and your single largest sector exposure?" | "Diversified" with no breakdown. | `03` `CREDIT-02` response (no `04` question) |
| 16 | "When will tax documents be delivered each year, and have they historically arrived before the filing deadline?" | "As soon as we can"; a history of extensions. | `Q-LIQ-02` |

## 9. Diligence Checklist

- **Offering documents:** PPM / prospectus and the investment advisory agreement. Recompute the management fee at the actual leverage and confirm the incentive-fee formula.
- **Audited financials:** non-accrual levels, PIK share of income, realized vs unrealized gains and losses.
- **Regulatory and background check on the adviser and principals** (`Q-GP-03`). Form ADV Part 2 for the fee schedule if the adviser is an RIA (`02` provenance).
- **Loan tape or schedule of investments:** seniority mix, average and top-10 position sizes, sector breakdown, vintage spread.
- **Valuation:** policy for marks, and whether a third-party valuation agent reviews them (marks are smoothed per `05`).
- **Credit facility agreement:** maturity, rate, covenants, the asset-coverage floor that binds, and the cushion at current NAV.
- **Default and recovery data:** source and methodology for the through-cycle figures. Confirm they include 2020 and 2022–23.
- **Liquidity terms:** redemption or tender mechanics and gate history.

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** On stated terms this fund passes every test `03` applies to private credit:
- Leverage is disclosed and below `02`'s 1.5x marker.
- The IRR basis is disclosed, with the unlevered figure shown.
- 400+ loans across sectors.
- Through-cycle default and recovery are disclosed.
- The incentive fee carries a hurdle and a high-water mark.

No RED fires in the GP-behavior or Structural sections. The essential disclosures aren't substantially absent: the core return story (diversified income, moderate disclosed leverage) is underwritable. So this is a merits verdict, and the residual gaps become conditions. Two things keep it from a clean Pursue:
- The incentive-fee terms are undisclosed (`GEN-16`).
- No return figure, seniority mix or GP record was in what you shared.

**Biggest swing factor:** the realized credit loss rate, amplified ~2.1× at 1.1x leverage, against a ~310 bps/yr management fee that doesn't flex with performance. Second is the incentive-fee design: a soft hurdle with a 100% catch-up would move the drag materially.

**Who it suits:** an LP who wants diversified, income-led credit exposure, can live with the fund's term and liquidity terms (once known), and accepts that smoothed private-credit marks understate volatility.

**What would have to be true:**
1. The stated levered net IRR clears ~7.8–8.8% for a 3–5-year lock-up, or ~8.8–10.8% for 7+ years. The unlevered net figure clears HYG (4.83%) on its own, so the premium isn't leverage-made.
2. The incentive fee sits within `02` norms: 10–20% over a 5–7% hurdle, and not a soft hurdle with 100% catch-up.
3. The book is predominantly first-lien senior secured, with no outsized single position or sector.
4. Through-cycle recoveries, including 2020 and 2022–23, sit at or above `01`'s ~60–80% band.
5. A realized net-to-LP track record and meaningful pari-passu GP co-invest.
6. The redemption or term structure matches your liquidity needs, and the credit facility leaves a real asset-coverage cushion.
