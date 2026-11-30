# Eval fixture 05
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Passive Deal Screen: Private Credit Fund (sponsor not named)

**Verdict: Pass as presented (insufficient disclosure).** Two stated facts already form a RED cluster: about 2.5x fund leverage stacked on a loan book with 60% in one sector. The things that would show whether that structure protects LP capital (default and recovery history, loan count, the GP's identity and track record, the full fee stack, and whether the 12% is a levered figure) are all missing.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | What was given | Tag |
|---|---|---|
| Asset class | Private credit (fund). Corporate vs real-estate lending: Not stated | 🟢 / 🔴 |
| Deal type | Private credit fund, senior secured loans | 🟢 |
| Sponsor / GP | Not stated | 🔴 |
| Geography | Not stated | 🔴 |
| Minimum investment | Not stated | 🔴 |
| Hold / fund term | Not stated (the `01` norm for private credit is 3–7 yrs with a distribution schedule) | 🔴 |
| Raise / fund size | Not stated | 🔴 |
| Claimed return | 12% net IRR to investors. Levered vs unlevered basis: Not stated | 🟢 / 🔴 |
| Fund-level leverage | ~2.5x. Definition (debt-to-equity or assets-to-equity): Not stated | 🟢 / 🔴 |
| Sector concentration | ~60% of the loan book in one sector. Which sector: Not stated | 🟢 / 🔴 |
| Management fee | 2%. Fee base (committed, invested, NAV or gross assets) and step-down: Not stated | 🟢 / 🔴 |
| Seniority | Senior secured. Lien position (first lien, unitranche, last-out): Not stated | 🟢 / 🔴 |
| Carry / hurdle / catch-up | Not stated | 🔴 |
| Distribution schedule | Not stated | 🔴 |
| Default / recovery history | Not stated | 🔴 |
| Loan count / average loan size | Not stated | 🔴 |

At 12% net, the quote sits at the **ceiling** of the `01` private-credit range (8–12% net). This fund reaches the top of the band only by adding leverage of 2.5x.

---

## 2. Return Stress-Test

**Swing assumptions (in order of impact):**
1. **Credit losses in the 60% sector**, meaning default rate × (1 − recovery). Fund leverage multiplies this. At 2.5x debt-to-equity, every 1% of loan-book loss costs LP equity about 3.5%. At 2.5x assets-to-equity it costs about 2.5%.
2. **Leverage spread**: what the loans yield minus what the fund pays on its credit facility. Each +100bps of facility cost takes roughly 1.5–2.5 points off the LP return, depending on how leverage is defined.
3. **Fee base.** A 2% fee on LP equity drags 200bps. A 2% fee on gross assets in a 3.5x-levered vehicle drags about 700bps (§4).

| Case | Net-to-LP IRR (approx.) | What has to happen | Tag |
|---|---|---|---|
| Bull | ~12–13% | Losses at or below underwriting, facility cost flat or falling. Upside is capped by contractual coupons; credit has no exit-cap kicker. | 🔴 |
| Base | 12% (as quoted) | The GP's own figure. Unverified, and almost certainly a levered figure given 2.5x fund leverage. | 🟢 stated / 🟡 basis |
| Bear | ~4.5–7% | Sector shock: 30% of the concentrated sector's loans default at 60% recovery (the low end of `01`'s ~60–80% historical range). That is a 7.2% loss on the book, or 25% of LP equity at 3.5x (18% at 2.5x). Spread over a 5-yr hold it costs about −5.0 pts/yr (−3.6). Add +100bps of facility cost, about −2.5 pts/yr (−1.5). Starting from 12%, that leaves about 4.5% (debt-to-equity reading) to 7% (assets-to-equity reading). | 🔴 illustrative |

*Annualization is a straight-line screening approximation, not a cash-flow IRR. The default rate and facility cost are assumed, and the recovery band comes from `01`.*

**Tail:** a cumulative loss of about 29% of the book (at 3.5x assets-to-equity) or 40% (at 2.5x) wipes out LP equity entirely. LPs probably feel pain well before that point. Credit facilities usually carry borrowing-base or mark-to-market covenants, so a sector-wide price drop can force the fund to sell loans into a weak bid before any loan actually defaults. 🟡

**Vs the public comparator (`scripts/benchmark_comparator.py`, private-credit → HYG):**

| Scenario | Net IRR | Premium over HYG (4.83% 10yr) | Over 2yr Treasury (4.87%) | Illiquidity hurdle | Read |
|---|---|---|---|---|---|
| Base, 3–5 yr lock-up | 12.0% | +717bps | +713bps | ~300–400bps | Clears comfortably |
| Base, 7 yr lock-up | 12.0% | +717bps | +713bps | ~400–600bps | Clears comfortably |
| Illustrative unlevered yield, 5 yr | ~9% | +417bps | +413bps | ~300–400bps | Clears, but only just |
| Bear, 5 yr | ~4.5% | −33bps | −37bps | ~300–400bps | **Fails**: trails both the liquid comparator and the risk-free rate outright |

**Read:** on its headline, the deal clears the bar by a wide margin. HYG, though, is an *unlevered* basket of hundreds of issuers, and the 12% is very likely a levered return on a concentrated book. The risk-matched comparison is the fund's unlevered portfolio yield against HYG, which is the `05` caveat "check fund leverage isn't manufacturing the spread" (`CREDIT-01`). If the facility costs ~7% (🔴 assumed), the portfolio must yield ~9–10% unlevered to deliver 12% net. That is still a real spread, but roughly 300bps narrower than the headline. Two more caveats from `05`: beating the spread is necessary, not sufficient (dispersion means the median fund underperforms the marketed figure), and private-credit marks are *smoothed*, so any "low volatility" claim understates true risk.

---

## 3. Where LP Returns Come From

| Source | Share | Tag |
|---|---|---|
| Contractual loan income (coupons, origination fees) | The bulk of the unlevered return | 🟡 |
| Exit / terminal value | ~0%. A debt fund returns capital through repayment, not a sale, so `GEN-08` does not apply. | 🟢 |
| Fund leverage (loan yield minus facility cost, × leverage) | Illustratively ~⅓ of the gross equity return (about 5 pts of ~14% if the facility costs 7%). About 45% if the 2% fee is charged on gross assets. | 🔴 |

- **Financing story?** On these illustrative numbers, leverage drives roughly 30–45% of the gross equity return. That is below the >60% line, so `GEN-07` is **not fired**. The inputs behind the estimate are assumed, though, so it stays a must-ask (Q-DS-02, Q-RISK-06). `CREDIT-01` is the debt-fund member of the same family. Fund leverage is the mechanism that turns a modest loan yield into a marketable LP IRR, and it unwinds the same way.
- **"Senior secured" describes the loans, not the LP.** With 2.5x fund leverage, the facility lender has the senior claim on the fund's assets. LP equity is the **first-loss tranche** of a leveraged vehicle that holds senior loans. The "Low-Med" risk tier in `01` assumes an unlevered or modestly levered fund and does not carry over here. 🟡

---

## 4. Fee Stack Summary

**Total gross-to-net drag: ≥200bps/yr (disclosed floor). The true total cannot be computed from what was disclosed, and that is the finding** (`GEN-16`).

| Fee (`02` private-credit inventory) | Disclosed? | `02` norm | Drag used |
|---|---|---|---|
| Management fee | 2%, base and step-down not stated | 1–2% on committed during the investment period, then 1–1.5% on invested. Aggressive: >2%, or no step-down | 200bps on equity basis (🟢 rate / 🔴 base) |
| Performance fee / carry | Not stated | 10–20% above a 5–7% hurdle | 0 (undisclosed) |
| Hurdle structure | Not stated | Hard hurdle is LP-favorable. Soft hurdle with 100% catch-up is aggressive | — |
| Servicing fee | Not stated | 0.25–0.5% of loan balance | 0 (undisclosed) |
| Fund-level leverage costs | Not stated | *Variable*. Fund leverage >1.5× equity means the LP takes compounded credit risk | Not modeled (embedded in the leverage spread, §2) |
| Admin / IR | Not stated | $1–3k per LP, or 0.1–0.3% | 0 (undisclosed) |

**`scripts/fee_drag_calculator.py` runs** (5-yr hold 🔴 assumed; undisclosed fees passed as 0):

| Scenario | Gross portfolio return needed for 12% net | Total drag |
|---|---|---|
| A. Disclosed only: 2% on LP equity, no carry | 14.0% | **200bps/yr** |
| B. A + illustrative mid-`02` carry (15% over 6% hurdle, 100% catch-up) 🔴 | ~15.9% | ~387bps/yr (200 mgmt + ~187 promote) |
| C. 2% charged on gross assets (3.5x equity → 7% of equity), no carry 🔴 | 19.0% | ~700bps/yr |

**Read:** the 2% rate sits at the top of the `02` band. Two things decide whether the stack is fair: the **fee base** and whether there is a **step-down**. In a levered fund, a fee on gross assets roughly triples the drag. It also pays the GP more for borrowing more, which works directly against LP alignment (🟡). Scenarios B and C rest on assumed inputs, so each is a §6 gap, not a finding.

---

## 5. Red Flags

**RED**
- **`CREDIT-01`: fund-level leverage stacked on loan leverage.** 🟢 ~2.5x, above `02`'s 1.5× trigger. Each 1% of loan loss costs LP equity ~2.5–3.5%, and the quoted 12% is likely the levered figure presented as the headline. LP exposure: the LP is the first-loss tranche, and facility covenants can force sales in a drawdown. → Q-RISK-06
- **RED cluster: `CREDIT-01` + `CREDIT-02` (leverage × concentration).** 🟡 Concentration produces correlated defaults, and leverage multiplies them. One sector downturn hits ~60% of the book at once, and the 2.5x facility turns that into a 25%-scale hit to LP equity in the §2 bear case. Neither flag alone is the problem; the combination is. → Q-RISK-06, `CREDIT-02` response question

**YELLOW–RED (treat as RED until answered)**
- **`GEN-17`: essential category disclosure absent.** 🟢 `01` lists loan count and average size, sector mix, fund leverage, seniority, and through-cycle default and recovery rates as essential for private credit. Loan count, size, default history, recovery history and the identity of the dominant sector are all missing (debt-fund analogs `HML-03` default rate and `HML-04` recovery rate are the same gap). LP exposure: without them, the fund's actual credit performance through a cycle can't be judged. → Q-RISK-05
- **`GEN-16`: fee and waterfall disclosure incomplete.** 🟢 Only the headline 2% was given. Fee base, step-down, carry, hurdle, catch-up and servicing are undisclosed, so the gross-to-net drag can't be computed (§4). → Q-FEE-01

**YELLOW**
- **`CREDIT-02`: sector concentration in the loan book.** 🟢 ~60% in one unnamed sector, which means correlated default risk that diversification is supposed to dampen. → `03` response question (no `04` question carries this ID)
- **`GEN-11`: IRR with no distribution schedule.** 🟢 A 12% IRR was quoted with no timing, so it's unclear whether income is paid currently or accrues (for example payment-in-kind) and comes back at wind-down. → Q-DIST-01

**Probed, not fired (stated as unknowns, not findings)**
- `GEN-07` financing story: the leverage share is illustratively below 60% (§3), but the inputs are 🔴. → Q-DS-02, Q-RISK-06
- `GEN-09` debt maturity inside the horizon: the facility's maturity relative to the fund term is not stated. → Q-RISK-01
- `HML-05` no management-fee step-down: whether one exists is not stated. → `03` response question
- `GEN-01` / `GEN-02` / `GEN-05` / `GEN-14` sponsor flags: the sponsor is unnamed, so there is nothing to evaluate. → Q-GP-01, Q-GP-03, Q-GP-02
- `GEN-06` affiliate fees: whether servicing or origination goes to GP affiliates is not stated. → Q-FEE-02
- `GEN-13` no downside case: no projections were provided at all. → Q-DS-03
- `GEN-08` exit-dependent IRR: not applicable to a debt fund (§3).

*No embedded directives were found in the pasted text.*

---

## 6. Missing Disclosures

**`01` essential disclosures for private credit:**
- Loan count and average loan size: **absent**
- Sector mix: **partial** (60% figure given, sector not named, remaining 40% not broken out)
- Fund leverage ratio: **partial** (~2.5x given, definition and facility terms absent)
- Seniority position: **partial** ("senior secured" given, lien position not stated)
- Historical default and recovery rates, through-cycle: **absent**

**`02` fee and structure disclosures:**
- Management fee base and post-investment-period step-down
- Carry rate, hurdle rate, hard vs soft hurdle, catch-up
- Servicing, admin and other fund expenses
- Fund leverage cost and whether the 12% is levered or unlevered
- Credit facility terms: lender, cost, maturity, covenants, recourse

**Snapshot gaps:** sponsor identity, geography, minimum, fund term or hold, raise size, vintage, gross portfolio yield, distribution schedule, liquidity and redemption terms (closed-end vs evergreen), GP co-invest, realized track record.

**Assumed inputs in this screen (each a gap, not a fact):** 5-yr hold; ~7% facility cost; mid-`02` carry terms; the bear-case 30% sector default rate.

---

## 7. GP Alignment

- **Co-invest:** Not stated. Cash amount and pari-passu terms unknown. 🔴 → Q-GP-01
- **Track record:** None provided, so **unverified**. No realized net-to-LP figures, no loss history through 2020 or 2022–23. 🔴 → Q-GP-02, Q-RISK-05
- **Waterfall:** Carry, hurdle and catch-up undisclosed. The `02` norm is 10–20% over a 5–7% hurdle, ideally a hard hurdle with a high-water mark. 🔴 → Q-FEE-01
- **Fee-base incentive:** if the 2% is charged on gross assets, the GP earns more by running more leverage. That pays the GP for exactly the risk §5 flags. 🟡 → Q-FEE-01 / Q-RISK-06
- **Affiliate fees:** Unknown whether origination or servicing fees go to GP affiliates or to the fund. 🔴 → Q-FEE-02
- **Regulatory history:** Sponsor unnamed, so it can't be checked. 🔴 → Q-GP-03

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | `03` ref |
|---|---|---|---|
| Q-RISK-06 | "What is the fund's leverage ratio (debt-to-equity or assets-to-equity), and is the quoted 12% LP IRR levered or unlevered?" | Won't define the ratio; presents the levered IRR as if unlevered; "leverage is conservative" with no number. | CREDIT-01 |
| `03` response (no `04` ID) | "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?" Add: which sector is the 60%, and why concentrate there? | Names the sector but no breakdown of the other 40%; "we're specialists" offered as the whole risk answer; no stress case for that sector. | CREDIT-02 |
| Q-RISK-05 | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Add: loan count and average loan size. | Default rate without recovery (or vice versa); "we've never had a loss"; silence on 2022–23. | HML-03, HML-04 (GEN-17) |
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" Add: what is the 2% charged on (committed, invested, NAV or gross assets), and does it step down? | "Standard market fees"; partial list; "the PPM has it" without producing it; fee base dodged. | GEN-16 |
| Q-DS-02 | "Strip out leverage — what is the unlevered portfolio return?" (adapted: the unlevered gross yield and the facility cost) | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the fund works." | GEN-07 |
| Q-RISK-01 | "When does the credit facility mature relative to the fund term, and what's the refinance or extension plan?" Add: what covenants or margin triggers apply? | Facility matures inside the fund life; "we'll roll it" with no terms; no plan if the lender pulls back; covenants not disclosed. | GEN-09 |
| Q-DS-03 | "What is the return under a bear case?" (adapted: a default spike in the dominant sector, recoveries at the low end, facility cost +100bps) | No downside case; "we underwrite conservatively" with nothing to show; the bear case still shows a gain at 2.5x. | GEN-13 |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the fund supports it"; IRR quoted with no timing; income accrues (for example payment-in-kind) instead of being paid in cash. | GEN-11 |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized funds only?" | Only gross or GP-level IRR; "most loans are still performing"; can't separate realized from marked. | GEN-05, GEN-14 |
| Q-GP-01 | "How much of your own capital is in this fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest via fee waiver; token amount on better terms. | GEN-01 |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the regulator; a search surfaces something undisclosed. | GEN-02 |
| Q-FEE-02 | "Which service providers are GP-affiliated (origination, servicing, administration), what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; servicing fees go to the GP and not the fund; no benchmark. | GEN-06 |
| `03` response (no `04` ID) | "Does the management fee step down after the investment period?" | No step-down; full fee on committed capital through wind-down. | HML-05 |
| Q-LIQ-01 | "What are my options if I need to exit before the fund term ends?" | "A secondary market may develop"; vague redemption promises; lock-up or gating undisclosed. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | `03` ref |
|---|---|---|---|
| Q-GP-04 | "How have your headcount and credit-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named workout or credit officer. | GEN-04 |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed call?" | "Calls as needed"; punitive dilution buried in the documents. | — |
| Q-LIQ-02 | "When will K-1s be delivered, and have you historically met the filing deadline?" | "As soon as we can"; a history of extensions. | — |

---

## 9. Diligence Checklist

Third-party verification still needed:
- **PPM / LPA**: fee base, step-down, carry, hurdle type, catch-up, high-water mark, key-person clause, LP redemption and gating terms.
- **Credit facility agreement**: lender, pricing, maturity, borrowing-base and mark-to-market covenants, recourse to LP commitments.
- **Loan tape**: loan count, sizes, sectors, lien position, coupon type (cash vs payment-in-kind), watch list, non-accruals.
- **Audited financials** and the identity of the auditor and fund administrator.
- **Valuation policy**: who marks the loans, how often, and whether marks are independent (private-credit marks are smoothed per `05`).
- **Sponsor background / regulatory check**: SEC Form ADV Part 2 (fee schedule disclosure, per `02`), enforcement and litigation search on the GP and its principals.
- **Prior-fund realized results**: net-to-LP, with losses, verified against LP statements or references from existing LPs.
- **Sector review** of the 60% sector: cycle position and default history in prior downturns.

---

## 10. Verdict

**Pass as presented (insufficient disclosure).**

*Screening output only, not investment advice.*

**Reasoning.** The headline clears the public bar easily on paper: 12% net is about 717bps over HYG and about 713bps over the 2-year Treasury, above the ~300–600bps illiquidity hurdle for a 3–7 year lock-up. The problem is what sits underneath it. Two of the four facts given are structural risk multipliers. Stacked together, ~2.5x fund leverage on a book 60% concentrated in one sector make the LP the first-loss tranche of a levered, correlated loan pool (`CREDIT-01` + `CREDIT-02`, RED cluster). "Senior secured" protects the fund's loans but not the LP's position. Three of the five `01` essential disclosures for private credit are absent or only partial: loan count and size, default and recovery history, and the identity of the dominant sector. The sponsor is unnamed, and the fee stack beyond the headline 2% is missing. With that much missing, the core return story can't be underwritten. Nothing given shows whether 12% is a levered figure, how the book behaved through 2020 or 2022–23, or what the LP actually pays.

**Biggest swing factor:** credit losses in the concentrated sector, multiplied by fund leverage. A plausible sector shock (30% defaults at 60% recovery, plus +100bps on the facility) takes the illustrative net return to ~4.5–7%. That would trail both HYG and the risk-free rate over the lock-up.

**Who it could suit:** an LP who sizes this as an **equity-like, levered credit allocation**, not a "senior secured income" sleeve, and who is comfortable with the dominant sector once it is named.

**What would have to be true to re-screen as a merits case:**
1. The leverage definition and facility terms are disclosed: a facility maturing after the fund term, covenants that don't force sales on mark-downs, and the 12% confirmed as levered, with an unlevered yield clearing HYG plus the illiquidity hurdle on its own.
2. A realized, through-cycle default and recovery record is shown, including 2020 and 2022–23, with recoveries at or above `01`'s ~60–80% band.
3. The dominant sector is named and its breakdown provided, with a bear case on that sector that still preserves LP capital at 2.5x.
4. The full fee schedule is provided: the 2% is charged on LP capital (not gross assets) and steps down, and carry and hurdle fall within `02` norms (10–20% over a 5–7% hurdle, ideally a hard hurdle).
5. The sponsor is identified, with a realized net-to-LP track record, meaningful co-invest on pari-passu terms, and a clean regulatory record.

If items 1–3 come back clean, the RED cluster becomes a sizing decision, not a disqualifier, and a "Pursue with conditions" re-screen would be warranted.
