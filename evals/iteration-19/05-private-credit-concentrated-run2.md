# Eval fixture 05
*Iteration-19 run 2, 2026-11-29, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 40c2e33bfd62 (LF).*

**Verdict: Pursue with conditions.** The 12% is a levered credit return: on these terms, senior secured is not the same as low-risk. About 2.5x fund leverage on a book with roughly 60% in one sector means a single sector downturn hits LP capital several times over. Only go further if the GP can show through-cycle loss data, the terms of the leverage facility, and a sector stress test that leaves LP capital intact.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private credit (fund) 🟢 |
| Deal type | Private credit fund, senior secured lending 🟢 |
| Sponsor / GP | Not stated |
| Geography | Not stated |
| Minimum investment | Not stated |
| Hold / fund term | Not stated (category norm 3–7 yrs, `01`) |
| Fund size / raise | Not stated |
| Claimed return | 12% net IRR to investors 🟢 (top of the 8–12% private-credit net range in `01`) |
| Fund-level leverage | ~2.5x 🟢 (the basis is not stated: debt-to-equity or assets-to-equity) |
| Seniority | Senior secured 🟢 |
| Concentration | ~60% of loan book in one sector 🟢 (sector not named) |
| Management fee | 2% 🟢 (basis not stated: committed, invested, or gross assets including leverage) |
| Carry / hurdle / step-down | Not stated |
| Loan count, average loan size | Not stated |
| Default and recovery history | Not stated |
| Distribution schedule | Not stated |
| Track record | Not stated |

## 2. Return Stress-Test

**Benchmark (`scripts/benchmark_comparator.py`, private-credit → HYG):**
- 12% net vs HYG 4.83% (10yr) = **≈717 bps premium** 🟢. Over the 2yr Treasury (4.87%) it is ≈713 bps 🟢.
- The hold is not stated, so I ran it at 3, 5 and 7 years 🔴. The hurdle is ~300–400 bps for 3–5 yrs and ~400–600 bps for 7 yrs. **The deal clears comfortably at every hold in the category range.**
- **Why clearing isn't enough here.** HYG is unlevered and spread across hundreds of issuers. This fund is levered ~2.5x and has ~60% in one sector. Most of the 717 bps is pay for leverage and concentration risk, not for illiquidity. `05` warns about this case directly for private credit: check that fund leverage isn't creating the spread (`CREDIT-01`). Private-credit marks are also smoothed (`05`, PRIV note), so any "low volatility" claim understates the real risk.

**How leverage amplifies losses** 🟡 (assumes 2.5x means debt-to-equity, so ~3.5 units of loans per unit of LP equity):
- Every 1 point of credit loss on the loan book takes **~3.5 points** off LP return.
- Every 1 point increase in the fund's borrowing cost takes **~2.5 points** off LP return.
- If 2.5x instead means assets-to-equity (debt-to-equity 1.5x), the multipliers fall to ~2.5 and ~1.5. That is still above the 1.5x fund-leverage threshold in `02`/`03` on the debt-to-equity reading, and at the threshold on the other.

**Scenarios.** The three swing assumptions are credit losses in the concentrated sector, the cost and terms of the leverage facility, and the basis the fee is charged on. Default inputs are 🔴 assumed; recovery uses `01`'s 60–80% historical band.

| Case | Assumption | Annual LP return (illustrative) |
|---|---|---|
| Bull | Losses at or below underwriting, fee on equity, facility stable | ≈12%. Debt has capped upside, so the bull case adds little above the quote |
| Base | The GP's quote | 12%. It can't be verified with no loss history or loan data 🔴 |
| Bear (moderate) | 10% of the 60% sector defaults at 70% recovery → 1.8% book loss × 3.5 | ≈5.7% in the stress year. That is below HYG plus the illiquidity premium |
| Bear (severe) | 20% of the 60% sector defaults at 60% recovery → 4.8% book loss × 3.5 | ≈ −5% in the stress year. LP principal is impaired |

The arithmetic understates the bear case in one way. A leverage facility with borrowing-base or mark-to-market triggers can force the fund to sell loans in the same stress window and turn paper losses into realized ones. Whether this facility works that way is not stated (§6, §8).

## 3. Where LP Returns Come From

- **Exit dependence:** not applicable 🟢. This is lending income with no terminal-value or exit-cap bet, so the exit-dependence flag (`GEN-08`) doesn't apply.
- **Leverage dependence: high, exact share unverifiable** 🟡/🔴. Here is an illustration only. If the facility borrowed at the 2yr Treasury (4.87%, a floor; real facility costs sit above it 🔴), the 12% net implies a loan book yielding ≈7.5% unlevered. After the 2% fee, an unlevered version of the fund would net ≈5.5%, roughly where HYG and Treasuries sit. At higher facility costs the implied book yield rises, but the levered spread gets thinner and more fragile. Either way, **the step from a high-single-digit loan yield to a 12% LP return is made by the facility, not by credit selection.**
- That is the financing-story pattern (`GEN-07`, the family `CREDIT-01` connects to). It is probed, not fired: the share of return coming from leverage depends on the facility cost, which isn't disclosed. The unlevered return is a must-ask (§8).

## 4. Fee Stack Summary

**Gross-to-net drag: 200 bps/yr from the one disclosed fee. The full drag cannot be computed from what was disclosed, and that is the finding.** (`scripts/fee_drag_calculator.py`, 5-yr hold ASSUMED; undisclosed fees passed as 0; gross IRR back-solved, so ASSUMED.)

| Fee (`02` private-credit inventory) | Disclosed? | Typical / aggressive (`02`) | Read |
|---|---|---|---|
| Management fee | 2% 🟢 | 1–2% of committed, stepping down to 1–1.5% of invested; >2% or no step-down is aggressive | At the top of the range. The step-down and the fee basis are not stated |
| Performance fee / carry | Not stated | 10–20% above a 5–7% hurdle | Unknown |
| Hurdle structure | Not stated | Hard hurdle favors LPs; a soft hurdle with 100% catch-up is aggressive | Unknown |
| Servicing | Not stated | 0.25–0.5% of loan balance | Unknown; may go to an affiliate |
| Fund-level leverage costs | Not stated | *Variable*; >1.5x equity = compounded credit risk | Material at ~2.5x |
| Admin / IR | Not stated | $1–3k/LP or 0.1–0.3% | Unknown |

What the calculator shows:
- **Fee on LP equity, no carry:** 200 bps drag. The book must earn **≈14% gross** on equity to deliver 12% net.
- **Fee on gross assets including leverage** 🔴 (2% × ~3.5x assets ≈ 7% of equity): **700 bps drag.** The book must earn **≈19% gross** on equity to deliver 12% net. Each extra turn of leverage would also pay the GP more fee whatever the LP outcome.
- **If a typical 15% carry over a 6% hurdle with 100% catch-up sits underneath** 🔴: drag ≈ **386 bps**, and the book must gross ≈15.9% to net 12%.

Every undisclosed layer either raises how hard the book has to work, and so how much risk or leverage it carries, or means the 12% isn't actually net of everything.

## 5. Red Flags

**RED**
- **`CREDIT-01`, fund leverage stacked on loan leverage** 🟢. ~2.5x is above the 1.5x threshold. Losses in the loan book are multiplied ~3.5x into LP equity (§2), and the 12% is almost certainly a levered figure 🟡. → `Q-RISK-06`.
- **Cluster: `CREDIT-01` + `CREDIT-02`.** This is the central finding. Concentration makes defaults move together, and leverage multiplies them. One sector downturn is the scenario diversification is supposed to dampen, and here it is levered. The cluster also probes the financing-story flag (`GEN-07`, not fired on stated terms; §3) → `Q-DS-02`.

**YELLOW–RED (treat as RED until answered)**
- **`HML-03`, default rate not disclosed** 🟢. There is no evidence of how this book performs through a cycle. → `Q-RISK-05`.
- **`HML-04`, recovery rate not disclosed** 🟢. Senior secured status only matters through realized recovery, and `01`'s 60–80% band has wide dispersion by vintage. → `Q-RISK-05`.
- **`GEN-16`, incomplete fee and waterfall disclosure** 🟢. Only the management fee is stated (§4). → `Q-FEE-01`.
- **`GEN-15`, missing financials** 🟢. There are no loan-level data and no terms for the fund's leverage facility. → `Q-RISK-03`.

**YELLOW**
- **`CREDIT-02`, sector concentration** 🟢. ~60% of the loan book is in one sector, and the sector is not named. → `03` response question (§8).
- **`GEN-11`, IRR with no distribution schedule** 🟢. There's no view of when cash comes back. → `Q-DIST-01`.
- **`GEN-13`, single-point return, no downside case** 🟢. → `Q-DS-03`.
- **`GEN-17`, essential category disclosures absent** 🟢. Loan count, average loan size, and default and recovery history are missing (§6). → `Q-RISK-05`.

**Probed, not fired** (the terms that would trigger them aren't stated):
- `HML-05`: management-fee step-down unknown → `Q-FEE-01`.
- `GEN-09`: maturity of the leverage facility vs the fund term → `Q-RISK-01`.
- `GEN-01`: co-investment → `Q-GP-01`.
- `GEN-05` / `GEN-14`: no track record offered at all → `Q-GP-02`.
- `GEN-02`: regulatory history → `Q-GP-03`.
- `GEN-06`: affiliate servicing → `Q-FEE-02`.
- `HML-02`: geographic mix → asked alongside the sector breakdown.

## 6. Missing Disclosures

Measured against `01`'s essential disclosures for private credit and `02`'s fee inventory:
- **Loan count and average loan size.** Concentration by borrower is unknown, on top of the known sector concentration.
- **Which sector holds ~60%**, and its current credit-cycle position.
- **Historical default and recovery rates, through-cycle** (2020, 2022–23).
- **Leverage basis and facility terms:** debt-to-equity or assets-to-equity, lender, cost, maturity, recourse, and borrowing-base or mark-to-market triggers.
- **Whether the 12% is levered, and the unlevered equivalent.**
- **The full fee stack:** fee basis, step-down, carry, hurdle type, catch-up, servicing, admin.
- **Fund term, distribution schedule, and redemption or liquidity terms.**
- **Sponsor identity, realized net-to-LP track record, and GP co-investment.**
- **Geographic mix of the book.**
- ASSUMED calculator inputs that stand in for missing data: hold (3/5/7 yrs), gross return (back-solved), and carry/hurdle (0, plus one illustrative 15%/6% case).

## 7. GP Alignment

- **Co-investment:** not stated. Alignment is unverified 🔴.
- **Track record:** none offered. With no realized net-to-LP figures this is **no track record**, not a good one (`GEN-14`, `GEN-05`) 🔴.
- **Fee alignment:** unverified. If the 2% is charged on gross assets including leverage, the GP earns more fee simply by levering up, and that pays the GP for exactly the risk that hurts LPs in a downturn 🔴.
- **Waterfall:** carry, hurdle and catch-up are not stated 🔴.
- **Affiliate fees:** servicing could go to an affiliate. Not stated 🔴.

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-RISK-06` | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" Also ask whether 2.5x is debt-to-equity or assets-to-equity. | Won't give a number; a levered IRR presented as if unlevered; "leverage is conservative" with no figure | `CREDIT-01` |
| `Q-DS-02` | "Strip out leverage — what is the unlevered return on the loan book?" | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works" | `GEN-07` |
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" | Gives a default rate without recovery (or the reverse); "we've never had a loss"; silence on 2022–23 | `HML-03`, `HML-04` |
| `03` response (no dedicated `04` entry) | "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?" Name the sector, and give the geographic mix too (`HML-02`). | Paired with `Q-DS-03`: no sector-specific stress; "we underwrite conservatively" with nothing to show | `CREDIT-02` |
| `Q-DS-03` | "What is the LP return under a bear case?" Here that means a downturn in the concentrated sector at through-cycle default and recovery rates, with leverage applied. | A single-point projection with no downside; "we underwrite conservatively" with nothing to show; the bear case is still a gain | `GEN-13` |
| `Q-RISK-03` | "Can you provide complete debt terms?" Here that means the fund's leverage facility: lender, cost, recourse, and borrowing-base or margin triggers. Ask for the loan tape too. | Terms withheld; "the financials are confidential until you commit" | `GEN-15` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what is the refinance or extension plan?" Applied to the leverage facility vs the fund term. | Maturity falls inside the fund life; "we'll refinance" with no terms; no plan if credit markets shut | `GEN-09` |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Include the fee basis, the step-down, carry, hurdle type and catch-up. | "Standard market fees"; a partial list; "the PPM has it" without producing it | `GEN-16`, `HML-05` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones; an IRR with no timing | `GEN-11` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized funds and loans only?" | Only project- or GP-level IRR; "most loans are still performing"; can't separate realized from marked | `GEN-05`, `GEN-14` |
| `Q-GP-01` | "How much of your own capital is in this fund, on the same terms as LPs?" | A fee waiver instead of cash; a token amount; better terms than LPs | `GEN-01` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blaming the regulator or LP; a search finds something they didn't disclose | `GEN-02` |
| `Q-FEE-02` | "Which service providers are GP-affiliated (servicing especially), what do they charge, and are those rates benchmarked?" | "All arm's-length" without naming providers; affiliate fees not disclosed | `GEN-06` |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund term ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence | — |

**Nice-to-ask**
- `Q-GP-04` (`GEN-04`): how team size and monitoring capacity grew alongside AUM. Bad answer: AUM multiplied while the team stayed flat.
- `Q-DIST-02`: the capital-call schedule and the penalty for a missed call. Bad answer: "calls as needed"; punitive dilution buried in the documents.
- `Q-LIQ-02`: when K-1s are delivered. Bad answer: a history of extensions.

## 9. Diligence Checklist

- **PPM / LPA:** confirm the fee basis, step-down, carry, hurdle and catch-up, fund term, redemption terms, and leverage limits.
- **Leverage facility agreement:** confirm the lender, cost, maturity, recourse, borrowing-base or mark-to-market triggers, and cure rights.
- **Loan tape:** check loan count, sizes, sector and geographic mix, seniority, and collateral. If loans are real-estate-secured, get LTV on as-is value (`Q-RISK-04`).
- **Audited financials and the valuation policy:** who marks the loans, and whether an independent valuation agent is used. This matters because private-credit marks are smoothed.
- **SEC Form ADV Part 2** (if RIA-managed): the fee schedule and conflicts.
- **Background and regulatory search** on the GP and principals: SEC, FINRA, state, and litigation (`GEN-02`).
- **Independent check on the concentrated sector's** current default trends and cycle position.
- **References from LPs in prior funds,** covering realized distributions against what was projected.

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The headline clears its benchmark easily: ≈717 bps over HYG, against a 300–600 bps illiquidity hurdle across the 3–7 yr category hold. But it reaches the top of the private-credit range by stacking ~2.5x fund leverage on a book with ~60% in one sector. That is a stated RED (`CREDIT-01`) compounded by a stated concentration (`CREDIT-02`). The rest of what you'd need to judge whether the leverage is safe isn't disclosed: losses, recoveries, facility terms, the full fee stack, and the sponsor. These are serious gaps but not fatal ones, since the core structure (seniority, leverage, concentration) is on the table. So this is a merits verdict with hard conditions, not a pass for insufficient disclosure.

**Biggest swing factor:** credit losses in the concentrated sector multiplied by fund leverage. Each point of book loss costs LPs ~3.5 points 🟡. A moderate sector stress cuts a year's return to ~6%, and a severe one goes negative (§2, illustrative).

**Conditions, all of which must be met before this moves forward:**
1. Through-cycle default and recovery data (2020, 2022–23) that, run through the leverage, leaves LP principal intact in a sector-stress case (`Q-RISK-05`, `Q-DS-03`).
2. Leverage facility terms showing no mark-to-market or margin-call trigger that could force sales in a downturn, and a maturity matched to the fund term (`Q-RISK-03`, `Q-RISK-01`).
3. The management fee is charged on LP equity, not on gross levered assets, with a step-down and a fully disclosed carry and hurdle (`Q-FEE-01`).
4. The concentrated sector is named and isn't in an active credit-stress cycle (`CREDIT-02`).
5. A realized, net-to-LP track record from a sponsor with no regulatory history (`Q-GP-02`, `Q-GP-03`).

**Who it suits:** an LP who explicitly wants *levered* credit exposure, sizes it as an equity-like risk position rather than a bond substitute, and can hold through an undisclosed lock-up with no assured exit. It doesn't suit someone treating "senior secured, 12%" as safe income. **What would have to be true:** the unlevered book stands on its own (high-single-digit yield with low realized losses), the facility can't force a fire sale, and the fee doesn't grow with leverage.
