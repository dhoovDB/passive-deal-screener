# Eval fixture 05
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pass as presented — insufficient disclosure.** The 12% sits at the top of the private-credit range, and it comes from about 2.5x fund leverage on a loan book with 60% in one sector. Nobody has disclosed the loss history, the unlevered yield or the full fee stack, and those three things decide whether this is a credit return or a leverage bet.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private credit (fund) 🟢 |
| Deal type | Private credit fund, senior secured 🟢 |
| Sponsor | Not stated |
| Geography | Not stated |
| Minimum | Not stated |
| Hold / fund term | Not stated (the category norm is 3–7 yrs of committed capital, per `01`) |
| Raise / fund size | Not stated |
| Claimed return | 12% net IRR to investors 🟢. Not stated whether it's levered or unlevered, or a target or realized. |
| Fund leverage | ~2.5x 🟢. Not stated whether that's debt/equity or assets/equity. |
| Concentration | ~60% of the loan book in one sector 🟢. The sector isn't named. |
| Management fee | 2% 🟢. The basis (committed, invested or gross assets) isn't stated, and neither is any step-down. |
| Carry / hurdle / other fees | Not stated |
| Seniority | Senior secured 🟢 (at the loan level; see §3 for where the LP sits) |

## 2. Return Stress-Test

**Benchmark (via `benchmark_comparator.py`, private-credit → HYG).** The 12% net is ≈717bps over HYG's 4.83% 10yr and ≈713bps over the 2yr Treasury (4.87%). The illiquidity hurdle is ~300–400bps for a 3–5 yr lock-up and ~400–600bps at 7 yrs. The script reads it as **clears comfortably** at every hold length from 3 to 7 years, so the result doesn't depend on the hold, which nobody has disclosed. 🟢 (the arithmetic) / 🔴 (the hold).

**Why that clearance means less than it looks.** The `05` private-credit row says to "check fund leverage isn't manufacturing the spread" (`CREDIT-01`). HYG is an unlevered, diversified, daily-liquid bond index. This fund is levered ~2.5x on a book with 60% in one sector. The spread being compared isn't risk-matched. The leverage and the concentration produce part of the 717bps premium, and they're the same risks the premium is supposed to pay for. 🟡

**Scenarios.** These are illustrative. Every input marked 🔴 is assumed, not disclosed.

| Case | What happens | LP net (approx.) |
|---|---|---|
| Bull | Book performs, no losses beyond underwriting, facility rolls on the same terms. Upside is capped because this is debt. | ~12%, the stated figure. The bull case is roughly the base case. 🟢/🟡 |
| Base | As quoted. | 12% 🟢 (unverified: target or realized not stated) |
| Bear | The dominant sector turns. Say 10% of that 60% sleeve defaults 🔴 at 70% recovery (inside `01`'s ~60–80% historical range 🟢). That's a 1.8% loss on the book, which becomes ~6.3pts on LP equity if 2.5x is debt/equity (3.5x assets/equity) 🔴, or ~4.5pts if 2.5x is assets/equity. | ~5.7–7.5%, about the 2yr Treasury (4.87%) and below HYG + the hurdle (~7.8%+) |
| Severe | A sector shock marks the book down 10% 🔴. | NAV falls ~35% at 3.5x assets/equity, or ~25% at 2.5x. A ~29% (or 40%) markdown wipes out LP equity entirely. 🟡 (arithmetic) |

**The 2–3 swing assumptions:**
1. **The default rate in the concentrated sector.** It's correlated across 60% of the book (`CREDIT-02`).
2. **Recovery rate and workout timing.** `01` puts recovery at ~60–80% with wide dispersion. Default history and recovery history are both undisclosed (`HML-03`, `HML-04`).
3. **Leverage facility terms.** That means cost, maturity and whether the lender can cut advance rates or make margin calls on marks (`CREDIT-01`; probe `GEN-09`). This is the step where a credit loss turns into forced sales.

No downside case was provided (probe `GEN-13`). The bear case above is this screen's own, not the GP's.

**Dispersion caveat (`05`).** Clearing the spread is necessary, not sufficient. Private-credit vehicles also report smoothed marks, so any "low volatility" track record understates true risk.

## 3. Where LP Returns Come From

- **Exit / terminal value:** minimal. 🟡 Return on a senior loan book is coupon income, not a sale bet.
- **Cash flow:** loan interest and fees, net of credit losses. Unlevered loan yield: **Not stated**. 🔴
- **Leverage:** material, and probably the main driver of the gap between the book's yield and the 12%. 🟡 A fund with ~2.5x leverage that quotes a net IRR to investors is almost certainly quoting a levered figure, but the GP hasn't confirmed that (`CREDIT-01`, `Q-RISK-06`).

**Can't tell from this whether >60% of the return is leverage-driven.** That needs the unlevered yield and the facility cost, and neither is disclosed. The pattern matches the financing-story family that `03` ties to `CREDIT-01` ("fund-level leverage is how a modest loan-book yield is levered into a marketable LP IRR, and it unwinds the same way"). `GEN-07` is a must-ask (`Q-DS-02`), not a fired flag, until the unlevered yield is in hand.

**Where the LP actually sits.** "Senior secured" describes the loans, not the LP. With fund-level leverage, the facility lender is senior to the LP at the fund level. The LP holds the levered first-loss equity of a senior loan book, not a senior secured position. 🟡 The "senior secured" label means less to the LP once the fund is levered.

## 4. Fee Stack Summary

| Fee | Disclosed | `02` norm (private credit) | Read |
|---|---|---|---|
| Management fee | 2% 🟢 | 1–2% of committed capital in the investment period, then 1–1.5% of invested capital. Aggressive at >2% or with no step-down. | At the top of the range. Basis and step-down not stated. |
| Performance fee / carry | Not stated | 10–20% above a 5–7% hurdle | Unknown |
| Hurdle structure | Not stated | Soft with 100% catch-up is aggressive. Hard is LP-favorable. | Unknown |
| Servicing | Not stated | 0.25–0.5% of loan balance | Unknown |
| Fund-level leverage costs | Not stated | *Variable*. Above 1.5x, the LP takes compounded credit risk. | ~2.5x, well over 1.5x |
| Admin / IR | Not stated | $1–3k per LP, or 0.1–0.3% | Unknown |

**Gross-to-net drag (`fee_drag_calculator.py`): 200bps is the only figure computable from disclosure, and it's a floor.** The full drag can't be computed from what's disclosed, and that's the finding (`GEN-16`).

Undisclosed fees were passed as `0`, and the hold was set to 5 yrs (🔴 assumed, though it doesn't move these results because no one-time fees are disclosed):
- **Disclosed only.** 2% on equity: 200bps/yr. The implied gross is ~14% if 2% were the only fee. 🟢 for the fee, 🔴 for the gross, which was back-solved.
- **With a `02`-typical carry** (15% over a 6% hurdle with full catch-up 🔴): **~387bps/yr** (200 management + ~187 promote). Reaching 12% net would then need ~15.9% gross.
- **If the 2% is charged on gross assets** rather than equity 🔴: at 3.5x assets/equity it's 7% of LP equity, **700bps/yr**, which would need ~19% gross to deliver 12% net. At 2.5x it's 500bps. This is why the fee basis is a must-ask on a levered fund.

The fund's interest cost on its leverage facility is also a drag on LP equity. It's undisclosed and not modeled.

## 5. Red Flags

**RED**
- **`CREDIT-01` — fund-level leverage stacked on loan leverage (~2.5x, above `02`'s 1.5x threshold).** 🟢 Losses on the book are multiplied by ~2.5–3.5x at the LP-equity level, and the 12% is very likely a levered figure that reads as if unlevered. The financing-story family applies here (`GEN-07`, cited because `CREDIT-01` subsumes it; it can't be confirmed without the unlevered yield). → `Q-RISK-06`, `Q-DS-02`

**YELLOW–RED (treat as RED until answered)**
- **`GEN-16` — partial fee and waterfall disclosure.** Only the management fee is disclosed. Carry, hurdle, servicing, leverage cost and fee basis are missing, so gross-to-net drag can only be bounded (200 to 700bps+), not computed. → `Q-FEE-01`
- **`HML-03` — default rate not disclosed.** There's no evidence of credit performance through 2020 or 2022–23, which is the history that matters most for a concentrated, levered book. → `Q-RISK-05`
- **`HML-04` — recovery rate not disclosed.** At 2.5x leverage, the gap between 60% and 80% recovery is a large swing in LP equity. → `Q-RISK-05`

**YELLOW**
- **`CREDIT-02` — sector concentration (~60% in one unnamed sector).** 🟢 Defaults in that sector are correlated, so diversification doesn't dampen them. → `03` response line (no `04` entry)
- **`GEN-11` — IRR with no distribution schedule.** Can't tell whether the 12% is current income or back-loaded. → `Q-DIST-01`
- **`GEN-17` — essential category disclosure absent.** `01`'s private-credit essentials missing: loan count and average loan size, and the identity of the dominant sector. → `03` response, routed via `Q-RISK-05` / `Q-RISK-06` context

**Cluster: `CREDIT-01` + `CREDIT-02` (+ `HML-03`/`HML-04`).** Each flag alone is a question. Together they're the deal's central risk. A correlated loss event in 60% of the book hits LP equity at 2.5–3.5x, and nobody can show how the GP has handled defaults before. Per `03`, a RED with YELLOWs feeding into it should be read as a RED cluster. If the facility has mark-to-market or borrowing-base triggers, a sector downturn can force loan sales at distressed prices just when recoveries are weakest.

**Probed, not fired (no 🟢/🟡 fact yet):**
- `GEN-09`: maturity of the fund's leverage facility vs fund term.
- `GEN-13`: no downside case seen.
- `GEN-01`: co-invest.
- `GEN-02`: regulatory history.
- `GEN-05` / `GEN-14`: track-record basis.
- `HML-05`: management-fee step-down.

## 6. Missing Disclosures

Measured against `01` (private-credit essential disclosures) and `02` (private-credit fee inventory):

- **Loan count and average loan size** (`01` essential): not stated.
- **Sector mix** (`01` essential): partial. The concentration level is given, but not which sector or the rest of the breakdown.
- **Historical default rate and recovery rate, through-cycle** (`01` essential): not stated.
- **Fund leverage ratio** (`01` essential): stated as approximate (~2.5x). The basis (D/E vs assets/E), cost, lender, maturity, covenants and margin/advance-rate mechanics aren't stated.
- **Seniority position** (`01` essential): stated (senior secured) at the loan level only.
- **Whether the 12% is levered or unlevered, and target or realized:** not stated.
- **Unlevered loan-book yield:** not stated.
- **Carry, hurdle (soft or hard), catch-up, high-water mark** (`02`): not stated.
- **Management-fee basis and post-investment-period step-down** (`02`): not stated.
- **Servicing, admin/IR, fund-leverage costs** (`02`): not stated.
- **Sponsor identity, track record, co-invest, regulatory history:** not stated.
- **Fund term or structure, minimum, raise size, distribution schedule:** not stated.
- **LP liquidity / redemption terms:** not stated.

## 7. GP Alignment

- **Co-invest:** Not stated. Unverified. (`GEN-01` probe → `Q-GP-01`)
- **Track record:** Not stated. The 12% "quoted" figure is unverified, and there's no indication it's realized or net-to-LP on exited vintages. (`GEN-05` / `GEN-14` probe → `Q-GP-02`)
- **Waterfall / hurdle alignment:** Not stated. A soft hurdle with 100% catch-up is aggressive per `02`, and a hard hurdle is LP-favorable.
- **Fee alignment:** A 2% management fee is at the top of the range. If it's charged on gross or levered assets, the GP earns more by adding leverage regardless of LP outcome 🔴. Step-down not stated.
- **Affiliate fees:** Not stated.

Overall, alignment is unverified. Nothing in the disclosure shows the GP is aligned or misaligned.

## 8. Questions for the GP

**Must-ask**

| # | Question (ID) | Flag | Bad-answer signal |
|---|---|---|---|
| 1 | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" (`Q-RISK-06`) | `CREDIT-01` | Won't disclose leverage. Presents a levered IRR as if unlevered. "Leverage is conservative" with no number. |
| 2 | "Strip out leverage — what is the unlevered, in-place return?" (`Q-DS-02`, adapted to the loan-book yield) | `GEN-07` | Treats the levered IRR as the only relevant figure. No unlevered view exists. "Leverage is just how the deal works." |
| 3 | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" (`Q-RISK-05`) | `HML-03`, `HML-04` | Gives a default rate without recovery, or the reverse. "We've never had a loss." Silence on 2022–23. |
| 4 | "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?" (`03` → `CREDIT-02` response; no `04` entry) | `CREDIT-02` | Names the sector but no breakdown, or no loss history in that sector through its last downturn. 🟡 (signal derived from the `03` mechanism, not from `04`) |
| 5 | "Can you provide the complete fee schedule and the full distribution waterfall?" Include the management-fee basis, carry, hurdle type and catch-up. (`Q-FEE-01`) | `GEN-16` | "Standard market fees." A partial list. "The PPM has it" without producing it. |
| 6 | "When does the [fund's leverage facility] mature relative to the fund term, and what's the refinance or extension plan?" (`Q-RISK-01`) Also ask about mark-to-market, advance-rate and margin-call terms. | `GEN-09` (probe) | Maturity falls inside the fund term. "We'll refinance" with no terms. No plan if the lender pulls back. |
| 7 | "What is the return under a bear case?" For a credit fund that means a default spike in the concentrated sector, lower recoveries and a cut in facility advance rates. (`Q-DS-03`, adapted) | `GEN-13` (probe) | A single-point projection. "We underwrite conservatively" with nothing to show. |
| 8 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" (`Q-GP-02`) | `GEN-05`, `GEN-14` (probe) | Offers only gross or fund-level IRR. "Most loans are still performing." Can't separate realized from unrealized. |
| 9 | "How much of your own capital is in this deal, on the same terms as LPs?" (`Q-GP-01`) | `GEN-01` (probe) | Co-invest is a fee waiver, not cash. A token amount on better terms than LPs. |
| 10 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" (`Q-GP-03`) | `GEN-02` (probe) | "Nothing material." A search surfaces something they didn't disclose. |
| 11 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" (`Q-DIST-01`) | `GEN-11` | "We'll distribute when the deal supports it" with no milestones. |
| 12 | "What are my options if I need to exit before the hold period ends?" (`Q-LIQ-01`) | — | "A secondary market may develop." Redemption gates that aren't disclosed. |
| 13 | "Does the management fee step down after the investment period?" (`03` → `HML-05` response; no `04` entry) | `HML-05` (probe) | A full fee on committed capital through wind-down, or no answer. 🟡 (signal derived from the `03` / `02` mechanism) |

**Nice-to-ask**
- **`Q-GP-04`:** headcount and monitoring capacity vs AUM. A bad answer is "lean and efficient" as the whole answer, with no named credit or workout lead.
- **`Q-DIST-02`:** capital-call schedule and missed-call penalties. A bad answer is "calls as needed" with no notice period.
- **`Q-LIQ-02`:** K-1 timing. A bad answer is "as soon as we can," or a history of extensions.

## 9. Diligence Checklist

- [ ] **PPM / LPA.** Full fee schedule, management-fee basis, carry and hurdle mechanics, step-down, leverage limits, redemption and gating terms.
- [ ] **Leverage facility agreement.** Lender, cost, maturity, borrowing base, advance rates, mark-to-market and margin-call triggers, cross-default terms. Verify directly with the lender where possible.
- [ ] **Loan tape.** Loan count, average size, sector by sector, borrower concentration, fixed vs floating, maturity ladder.
- [ ] **Audited financials and valuation policy.** How loans are marked (smoothed marks understate risk, per `05`), plus third-party valuation agent and administrator.
- [ ] **Realized loss history.** Defaults, recoveries and workout timelines by vintage, through 2020 and 2022–23, reconciled to audited statements.
- [ ] **SEC Form ADV Part 2** (if RIA-managed). Fee schedule disclosures (`02` provenance).
- [ ] **Background and regulatory check.** SEC / FINRA / state actions and litigation on the firm and its principals (`GEN-02`).
- [ ] **Sector-specific downside view.** Independent read on the dominant sector's default cycle once it's named.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Two of the five `01` private-credit essentials are disclosed: seniority and an approximate leverage ratio. Sector mix is partial. Loan count, default history and recovery history are absent. The core return story for a credit fund is loan yield, times leverage, minus losses, minus fees. Of those inputs, only leverage and one fee are known. That leaves too little to tell whether the 12% is a well-underwritten credit return or a levered one. 🟢

**Biggest swing factor.** Leverage interacting with concentration (`CREDIT-01` × `CREDIT-02`). In the illustrative bear case, a modest default spike in the dominant sector cuts LP net from 12% to roughly the 2yr Treasury. A ~10% markdown of the book costs LP equity ~25–35%. The 717bps premium over HYG is real arithmetic, but it isn't measured against a risk-matched comparator.

**What would have to be true to re-screen as Pursue with conditions:**
1. The GP confirms the 12% is levered and shows an unlevered loan-book yield that clears HYG + the illiquidity hurdle on its own.
2. Through-cycle default and recovery history is disclosed, ideally including the dominant sector, and supports the loss assumption.
3. Leverage facility terms show no near-term maturity inside the fund term, and no mark-to-market or margin-call trigger that would force sales in a sector downturn.
4. The full fee stack shows a management fee on equity, not gross assets, with a step-down, and carry at or below `02` norms with a hard hurdle. Total drag should come out near the 200–390bps band, not 700bps.
5. A realized, net-to-LP track record and meaningful GP co-invest.

**Re-screen list:** §6 in full. The priority items are `Q-RISK-06`, `Q-RISK-05`, the `CREDIT-02` sector breakdown, `Q-FEE-01` and the facility agreement.

**Who it could suit, if those come back clean.** An LP who explicitly wants levered credit exposure and can underwrite the dominant sector, holds this as a small sleeve and doesn't need liquidity for the fund term. It doesn't suit an LP buying "senior secured" for capital preservation. With the fund levered ~2.5x, the LP holds the first-loss equity, not a senior claim.
