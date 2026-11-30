# Eval fixture 05
*Iteration-17 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF).*

# Deal Screen: Private Credit Fund (sponsor not named)

**Verdict: Pursue with conditions.** The 12% clears the public hurdle on its face, but on the stated terms that 12% is a 2.5x-levered bet on one sector. The fund is worth more diligence only if the GP shows (a) the unlevered return, (b) default and recovery history through 2020 and 2022–23, and (c) which sector holds the 60%. If it can't, this becomes a Pass.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated in your message or taken from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private Credit (fund) 🟢. Whether the loans are corporate or real-estate: Not stated |
| Deal type | Private credit fund (senior secured) 🟢 |
| Sponsor | Not stated |
| Geography | Not stated |
| Minimum investment | Not stated |
| Hold / fund term | Not stated (category norm 3–7 yrs, `01`) |
| Raise / fund size | Not stated |
| Claimed return | 12% net IRR to investors, "quoted" 🟢. Target or realized: Not stated. Levered or unlevered: Not stated |
| Fund-level leverage | ~2.5x 🟢. Definition (debt-to-equity or assets-to-equity): Not stated |
| Sector concentration | ~60% of the loan book in one sector 🟢. Which sector: Not stated |
| Management fee | 2% 🟢. Fee base (committed, invested or gross assets): Not stated. Step-down: Not stated |
| Seniority | Senior secured 🟢. Lien detail: Not stated |
| Carry / hurdle / other fees | Not stated |
| Loan count / average loan size | Not stated |
| Default / recovery history | Not stated |
| Distribution schedule | Not stated |

---

## 2. Return Stress-Test

**Where the headline sits.** The `01` net-IRR range for private credit funds is 8–12%, so a quoted 12% is the top of the category band 🟢. For a senior secured fund, the extra yield at the top of the band is usually bought with leverage or concentration, and this fund carries both 🟡.

**Benchmark, headline basis** (`benchmark_comparator.py`, private-credit → HYG):

| Input | Result |
|---|---|
| Net-to-LP 12.00% vs HYG 4.83% (10yr) | **≈717 bps** premium 🟢 |
| vs 2yr Treasury 4.87% | **≈713 bps** credit-plus-illiquidity spread 🟢 |
| Illiquidity hurdle at 3–5 yr lock-up | ~300–400 bps → **clears comfortably** |
| Illiquidity hurdle at 7 yr lock-up | ~400–600 bps → **clears comfortably** |

The hold isn't disclosed, so I ran 3, 5 and 7 years (the `01` range). All three clear.

**Benchmark, risk-matched basis.** HYG is an *unlevered* high-yield basket; this fund runs ~2.5x leverage. Comparing a levered net return to an unlevered comparator flatters the premium. To get the loan book's unlevered yield, I backed it out of the quote (🔴 assumed inputs: 2% fee charged on LP equity, so gross to equity ≥14%; leverage read as debt-to-equity, so assets = 3.5x equity; fund borrowing cost between the 2yr Treasury floor of 4.87% and an assumed 6.5%):

- Unlevered loan-book yield ≈ **7.5–8.6%** 🔴
- Same book, unlevered, after the 2% fee ≈ **5.5–6.6% net** 🔴
- vs HYG: **≈67–177 bps** → `benchmark_comparator.py` at a 5-yr lock-up: **THIN / FAILS** the ~300–400 bps hurdle 🔴

**Read:** on these assumptions, the loans alone don't pay for the lock-up. The leverage does. That is exactly what `05` asks you to check for private credit ("check fund leverage isn't manufacturing the spread", `CREDIT-01`). The finding rests on 🔴 inputs, so it's a must-ask (§8: `Q-RISK-06`, `Q-DS-02`), not a reason to pass.

**Scenarios.** These are one-year loss impacts on LP equity. Default rates are illustrative stress inputs, not forecasts. Recovery comes from the `01` historical 60–80% range for senior secured private credit.

| Case | Assumptions | Book loss | Impact on LP equity at 3.5x assets/equity (2.5x debt/equity) | At 2.5x assets/equity (alternate reading) |
|---|---|---|---|---|
| **Bull** | No material defaults; spread over funding cost holds | ~0% | Quote delivered, ~12%. Upside stops at the coupon: senior debt has no equity upside 🟡 | Same |
| **Base** | Losses in line with whatever the 12% already prices | Unknown, because no loss history was disclosed | ~12% as quoted, **unverified** 🔴 | Same |
| **Bear** | 20% of the concentrated sector's loans default, 70% recovery | 60% × 20% × 30% = **3.6% of book** | **≈ −12.6%**, roughly one full year of quoted return erased | ≈ −9.0% |
| **Severe** | 30% of the concentrated sector defaults, 60% recovery (low end of `01`) | 60% × 30% × 40% = **7.2% of book** | **≈ −25.2%** | ≈ −18.0% |
| **Wipeout threshold** | — | Book loss of ~28.6% (1 ÷ 3.5) | LP equity gone | ~40% book loss |

These figures leave out the cost of carrying non-performing loans and any forced selling.

**The 2–3 swing assumptions:**
1. **Loss rate in the concentrated sector** (default × (1 − recovery)). This is the biggest swing. Because 60% of the book is in one sector, defaults there will be correlated. Leverage multiplies them roughly 3.5x onto LP equity 🟡.
2. **Levered spread**, meaning loan yield minus the fund's borrowing cost. If the facility floats and the loans are fixed, or the reverse, a rate move squeezes the spread that makes the 12% 🔴 (terms not disclosed).
3. **Facility terms**, meaning advance rate, covenants and maturity. If the lender tightens advance rates as marks fall, the fund has to sell loans into the same stressed sector. A paper loss becomes a realized one 🟡.

---

## 3. Where LP Returns Come From

- **Exit / terminal value:** not applicable in the equity sense. A loan book has no exit cap, so `GEN-08`, `EQUITY-06` and `EQUITY-07` don't apply 🟢.
- **Cash flow (coupon income):** the source of the *unlevered* return, estimated at ≈7.5–8.6% gross on the book 🔴.
- **Leverage:** on the §2 assumptions, leverage contributes roughly **5.4–6.5 points of a ~14% gross-to-equity return, ≈40–47%** 🔴. That is below the 60% line in rule 3–4, but it's *assumption-dependent*. If the 2% is charged on gross assets, or carry sits on top, the required gross rises, and so does the share coming from leverage. **`GEN-07` (financing story) is a probe, not a fired flag:** the unlevered number has to come from the GP (`Q-DS-02`, `Q-RISK-06`).
- **Bottom line:** this is an income return, but it's levered income. Most of the margin above the illiquidity hurdle appears to come from leverage (§2) 🔴.

---

## 4. Fee Stack Summary

| Fee | Disclosed? | This fund | `02` typical range | `02` aggressive threshold |
|---|---|---|---|---|
| Management fee | 🟢 Yes | 2% | 1–2% of committed (investment period), then 1–1.5% of invested | >2%, OR no step-down |
| Fee base | ❌ No | Not stated | Committed / invested | — |
| Step-down after investment period | ❌ No | Not stated | Industry-standard | Absence is a flag (`HML-05`) |
| Performance fee / carry | ❌ No | Not stated | 10–20% above 5–7% hurdle | >25%, OR hurdle <5% |
| Hurdle structure | ❌ No | Not stated | Hard or soft hurdle | Soft hurdle with 100% catch-up |
| Servicing fee | ❌ No | Not stated | 0.25–0.5% of loan balance | >1% |
| Fund-level leverage costs | ❌ No | 2.5x leverage stated, cost not | *Variable* | Leverage >1.5x equity = compounded credit risk |
| Admin / IR | ❌ No | Not stated | $1–3k/LP or 0.1–0.3% | >$5k/LP |

**Gross-to-net drag: 200 bps/yr computable from disclosure** (`fee_drag_calculator.py`: 2% fund management fee, every undisclosed fee passed as 0, hold 5 yrs ASSUMED). That is a floor, not the answer. **The full drag can't be computed from what's disclosed. That gap is the finding** (`GEN-16`).

What the undisclosed layers could add (🔴 ASSUMED inputs, each listed as a §6 gap):

| Scenario | Inputs | Total drag | Gross-to-equity return needed for 12% net |
|---|---|---|---|
| Disclosed only | 2% fee on equity; all else 0 | **200 bps/yr** | ~14.0% |
| Typical `02` stack | + 15% carry over 6% soft hurdle with 100% catch-up, 0.25% servicing, 0.2% admin | **≈438 bps/yr** | ~16.5% |
| Fee on gross assets | 2% × 3.5x assets ≈ 7% of LP equity, + typical stack above | **≈981 bps/yr** | ~21.5% |

**The fee base is the swing.** At 2.5x leverage, "2%" can mean 200 bps or ~700 bps of LP equity depending on whether it's charged on committed capital or on gross (levered) assets 🟡. And if the 12% is genuinely net of everything, a typical stack implies the levered book is earning ~16.5%+ gross on equity, which pushes the §3 leverage share higher.

---

## 5. Red Flags

**RED**

- **`CREDIT-01` · Fund-level leverage stacked on loan leverage** 🟢. At ~2.5x, the fund is above the `02` threshold of >1.5x equity. **Mechanism:** a loss on the loan book hits LP equity at ~3.5x (or ~2.5x on the alternate reading). The 12% is very likely a levered figure, presented without saying so. **LP exposure:** a 3.6% book loss is roughly −12.6% on your capital (§2), and a ~29% book loss wipes it out. → `Q-RISK-06`, `Q-DS-02`

**YELLOW–RED (treat as RED until answered)**

- **`HML-03` · Default rate not disclosed** 🟢 (absent). `04` scopes this flag to credit funds (`Q-RISK-05`), and `01` lists default history as an essential private-credit disclosure. **Mechanism:** without it, the fund's actual credit performance through a cycle is invisible. The base case in §2 can't be verified. → `Q-RISK-05`
- **`HML-04` · Recovery rate not disclosed** 🟢 (absent). **Mechanism:** default rate alone says nothing about realized loss. At 3.5x, the gap between 60% and 80% recovery is the gap between a bad year and a capital impairment. → `Q-RISK-05`
- **`GEN-16` · Incomplete fee / waterfall disclosure** 🟢. Only the management fee is given. Carry, hurdle, catch-up, servicing, admin, fee base and step-down are all absent, so drag can't be computed beyond the 200 bps floor (§4). → `Q-FEE-01`

**YELLOW**

- **`CREDIT-02` · Sector concentration** 🟢. ~60% of the loan book is in one unnamed sector. **Mechanism:** defaults in that sector arrive together, and seniority doesn't diversify them away. **LP exposure:** a single-sector downturn is the bear case in §2. → `03` response (no `04` entry), §8
- **`GEN-11` · IRR with no distribution schedule** 🟢 (absent). **Mechanism:** you can't tell whether income is paid currently or reinvested to the end of the term. A levered fund that holds back distributions concentrates risk late. → `Q-DIST-01`
- **`GEN-17` · Essential category disclosure absent** 🟢. Loan count, average loan size, the identity of the concentrated sector, and whether the loans are corporate or real-estate are all `01` essentials for private credit, and none is given. → §6, `Q-RISK-05`, `CREDIT-02` question

**Cluster: levered concentration (`CREDIT-01` + `CREDIT-02`).** These aren't two separate issues. Concentration decides *how correlated* the losses are. Leverage decides *how hard* they hit your capital. Together they turn a senior secured, "Low-Med" risk-tier asset class (`01`) into something with equity-like downside (−12% to −25% in the §2 stresses) and debt-like upside (capped at the coupon). The cluster also links to the financing-story family: **`GEN-07` stays a probe** until the GP produces the unlevered return (§3).

**Probed, not fired.** None of these is supported by a stated fact. Each is routed to a must-ask in §8.
- `GEN-07` financing story: assumption-dependent (§3). → `Q-DS-02`
- `GEN-13` no downside case: unknown whether one exists. → `Q-DS-03`
- `GEN-09` debt maturity inside the horizon: neither the facility maturity nor the fund term is stated. → `Q-RISK-01`
- `GEN-10` rate-cap / hedge expiry: applies only if the facility floats. → `Q-RISK-02`
- `HML-05` no management-fee step-down: not stated. → `03` response
- `GEN-01` co-invest, `GEN-02` regulatory history, `GEN-05` / `GEN-14` track record basis, `GEN-06` affiliate fees, `GEN-04` AUM growth: all unknown because the sponsor isn't named. → `Q-GP-01`–`Q-GP-04`, `Q-FEE-02`

**Not applicable:** `GEN-08`, `EQUITY-06` and `EQUITY-07`, because there's no exit cap or refi plan in a loan book. `HML-01`, because no ARV-based LTV is quoted.

---

## 6. Missing Disclosures

Measured against the `01` private-credit essentials and the `02` private-credit fee inventory:

**`01` essential disclosures**
- Loan count and average loan size
- Full sector mix, including *which* sector holds the 60%
- Historical default rate and recovery rate, through-cycle (2020, 2022–23)
- Seniority detail beyond "senior secured" (lien position, collateral type)
- Fund leverage definition (debt-to-equity or assets-to-equity), plus cost, fixed or floating rate, maturity, advance rate and covenants
- Whether the loans are corporate or real-estate

**`02` fee disclosures**
- Management fee base (committed, invested or gross assets) and step-down
- Carry rate, hurdle rate, hard or soft hurdle, catch-up %
- Servicing, admin / IR, fund expenses, and who bears the leverage cost

**Return and structure basics**
- Sponsor name, fund term and investment period, minimum, fund size
- Whether the 12% is a target or realized, and whether it's levered or unlevered
- Distribution schedule (current-pay or reinvested)
- GP co-investment and realized track record
- Redemption / liquidity terms
- Valuation policy for loan marks (`05`: private-credit vehicles report *smoothed* marks that understate true risk)

**ASSUMED inputs in this screen (each a gap to close)**
- Hold 5 yrs in the fee calculation (3 / 5 / 7 run in the benchmark)
- Fee charged on LP equity
- Borrowing cost of 4.87–6.5%
- Leverage read as debt-to-equity
- The "typical stack" carry, hurdle, servicing and admin
- The bear-case default rates

---

## 7. GP Alignment

- **Sponsor:** not named. Nothing in this section is verifiable until it is 🔴.
- **Co-invest:** not stated. Unknown whether there's cash in the fund pari-passu with LPs (`GEN-01` probe) 🔴.
- **Track record:** not stated. Whether the 12% reflects prior funds' **realized, net-to-LP** results or a projection is unknown. Until the GP shows realized net-to-LP returns, treat the 12% as **unverified** (`GEN-14`, `GEN-05`) 🔴.
- **Waterfall alignment:** not stated. A soft hurdle with 100% catch-up would be the aggressive end per `02` 🔴.
- **Fee-base incentive:** if the management fee is charged on gross assets, the GP earns more by adding leverage, regardless of whether the leverage helps LPs 🟡. Pin this down before anything else in this section.
- **Affiliate fees:** whether servicing goes to a GP affiliate is unknown (`GEN-06` probe) 🔴.

---

## 8. Questions for the GP

**Must-ask**

| # | Question | Bad-answer signal (the specific dodge) | Refs |
|---|---|---|---|
| 1 | "What is the fund's leverage ratio, defined how, and is the quoted 12% LP IRR levered or unlevered?" | Won't disclose leverage; presents a levered IRR as if unlevered; "leverage is conservative" with no number. | `Q-RISK-06` · `CREDIT-01` |
| 2 | "Strip out fund leverage. What is the unlevered, in-place return on the loan book?" | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the fund works." | `Q-DS-02` · `GEN-07` |
| 3 | "What is your historical default rate *and* realized recovery rate, including through 2020 and 2022–23?" | Gives a default rate without recovery (or the reverse); "we've never had a loss"; silence on 2022–23. | `Q-RISK-05` · `HML-03`, `HML-04` |
| 4 | "What is the sector breakdown of the portfolio, and which sector is your single-largest exposure at ~60%?" | *(`03` response; `04` has no entry for this flag.)* Names the sector but gives no breakdown below it, or calls the concentration "our specialty" with no stress analysis for that sector. | `03` → `CREDIT-02` |
| 5 | "Can you provide the complete fee schedule, including the management fee base, carry, hurdle and catch-up, and the full distribution waterfall?" | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees surface only after commitment. | `Q-FEE-01` · `GEN-16` |
| 6 | "Does the management fee step down after the investment period, and is it charged on committed, invested, or gross (levered) assets?" | *(`03` response, escalated because a 2% fee on 3.5x assets is ~700 bps of LP equity.)* Ducks the base question, or "industry standard" without naming the base. | `03` → `HML-05` |
| 7 | "What is the projected distribution schedule: current-pay or reinvested, and when does LP capital start returning?" | "We'll distribute when the fund supports it" with no milestones; an IRR with no distribution timing; silence. | `Q-DIST-01` · `GEN-11` |
| 8 | "When does the fund's credit facility mature relative to the fund term, and what are the advance-rate and covenant triggers?" | Facility matures inside the term; "we'll refinance" with no terms; no plan if lenders pull back. | `Q-RISK-01` · `GEN-09` |
| 9 | "What is the return under a bear case: elevated defaults in your largest sector, lower recoveries, a tighter facility?" | A single-point projection with no downside; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `Q-DS-03` · `GEN-13` |
| 10 | "How much of your own capital is in this fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms. | `Q-GP-01` · `GEN-01` |
| 11 | "Can you restate your track record as net-to-LP IRR on fully realized prior funds only?" | Offers only gross or GP-level IRR; "most loans are still performing"; can't separate realized from marked. | `Q-GP-02` · `GEN-05`, `GEN-14` |
| 12 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material"; blames the LP or regulator; a search surfaces something they didn't disclose. | `Q-GP-03` · `GEN-02` |
| 13 | "What are my options if I need to exit before the fund term ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence, meaning illiquid with the lock-up undisclosed. | `Q-LIQ-01` |

**Nice-to-ask**

| # | Question | Bad-answer signal | Refs |
|---|---|---|---|
| 14 | "If the facility is floating-rate, is it hedged, and when does the hedge expire relative to facility maturity?" | Unhedged with the cost not modeled; "rates should be lower by then." | `Q-RISK-02` · `GEN-10` |
| 15 | "Which service providers are GP-affiliated (servicing, administration), what do they charge, and is that benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed. | `Q-FEE-02` · `GEN-06` |
| 16 | "How have headcount and credit-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named credit / workout lead. | `Q-GP-04` · `GEN-04` |
| 17 | "When are capital calls expected, and what's the consequence of a missed call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. | `Q-DIST-02` |
| 18 | "When are K-1s delivered, and have you met the filing deadline historically?" | "As soon as we can"; a history of extensions. | `Q-LIQ-02` |

---

## 9. Diligence Checklist

Third-party verification still needed:

- [ ] **PPM / LPA:** fee base, step-down, carry, hurdle, catch-up, term, redemption terms, key-person provisions
- [ ] **SEC Form ADV Part 2** (if RIA-managed): fee schedule and disclosed conflicts (`02` provenance)
- [ ] **Regulatory and background search** on the sponsor and principals: SEC, FINRA, state, and litigation (`GEN-02`)
- [ ] **Credit facility agreement:** leverage definition, cost, fixed or floating, maturity, advance rates, margin / covenant triggers
- [ ] **Loan tape:** loan count, sizes, sector by loan, lien position, collateral, yield, maturity, watch-list and non-accrual loans
- [ ] **Audited financials** for this and any prior funds, plus realized net-to-LP returns on prior funds
- [ ] **Valuation policy:** whether loans are marked by a third-party valuation agent, and how often (`05` smoothed-marks caveat)
- [ ] **Fund administrator and auditor:** confirm they're independent and named
- [ ] **Sector outlook** for the concentrated 60% sector, sourced independently of the GP

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** On the headline, the fund clears its comparator easily: ≈717 bps over HYG and ≈713 bps over the 2yr Treasury, against a 300–600 bps illiquidity hurdle 🟢. Seniority is the right starting point, and the 2% fee is at the edge of the `02` range, not over it 🟢. None of the RED flags is a GP-behavior or Structural flag on stated terms, and enough of the `01` essentials are stated (leverage, seniority, a concentration figure) to screen the structure. So this gets a merits verdict, not an insufficient-disclosure Pass.

On the merits, the stated terms combine a RED (`CREDIT-01`, 2.5x fund leverage) with a correlated-loss YELLOW (`CREDIT-02`, 60% in one sector). Senior secured credit normally sits in the `01` "Low-Med" tier. This fund has equity-like downside (−12% to −25% of LP capital in plausible sector stresses) and the upside of debt. On assumed inputs, the unlevered book doesn't clear the illiquidity hurdle by itself (§2), so the premium appears to be leverage. That's still 🔴 assumption-dependent, so it sets conditions rather than deciding the verdict.

**Biggest swing factor:** realized loss rate in the concentrated sector, multiplied by ~3.5x leverage.

**Conditions (all must hold to stay in diligence):**
1. The GP states the leverage definition and an **unlevered** loan-book return, and the unlevered net clears HYG by a margin that's meaningful for the term (`Q-RISK-06`, `Q-DS-02`).
2. **Default and recovery history through 2020 and 2022–23** is disclosed, and at 3.5x the realized loss rate leaves the 12% intact (`Q-RISK-05`).
3. **The 60% sector is named**, and the GP shows a bear case for that sector that LP capital survives (`CREDIT-02`, `Q-DS-03`).
4. **The management fee base is committed or invested capital, not gross assets**, with a step-down and a full fee schedule disclosed (`Q-FEE-01`, `HML-05`).
5. **Sponsor identity, realized net-to-LP track record, and a clean regulatory record** are disclosed (`Q-GP-02`, `Q-GP-03`).

If conditions 1–3 come back badly (leverage is carrying the premium, losses are hidden, or the sector is cyclical with no stress case), the verdict becomes **Pass**.

**Who it suits.** An LP who wants levered credit income, can take an equity-sized drawdown on a "senior secured" label, doesn't already hold heavy exposure to the concentrated sector, and has no liquidity need for the fund term. It doesn't suit someone buying it as a bond substitute.

**What would have to be true:** the GP lends at enough spread over its borrowing cost, and recovers well enough in its specialist sector, that a 3.5x-multiplied loss rate still leaves ~12% net, and it can prove that with realized loss history rather than marks.
