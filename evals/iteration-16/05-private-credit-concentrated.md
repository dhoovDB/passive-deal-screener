# Eval fixture 05
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Passive Deal Screen: Private Credit Fund (12% net IRR, ~2.5x fund leverage)

**Verdict: Pass as presented. Insufficient disclosure.** The 12% headline sits on ~2.5x fund-level leverage over a loan book that is 60% one sector. Nothing disclosed says how much of the 12% comes from credit selection and how much from that leverage. Re-screen once the GP provides the items listed in Section 10.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Private credit (fund) | 🟢 stated |
| Deal type | Private credit fund, debt only | 🟢 stated |
| Seniority | Senior secured (describes the loans, not the LP position; see §3) | 🟢 stated |
| Sponsor / GP | Not stated | — |
| Geography | Not stated | — |
| Minimum investment | Not stated | — |
| Hold / fund term | Not stated (`01` baseline for private credit: 3–7 yrs) | — |
| Raise / fund size | Not stated | — |
| Claimed return | 12% net IRR to investors. Whether this is a target, a projection or realized is not stated. Levered or unlevered is not stated. | 🟢 stated / basis unknown |
| Fund-level leverage | ~2.5x. Read here as debt-to-equity, which puts ~3.5x of loans under each dollar of LP equity. | 🟢 figure stated / 🟡 basis inferred |
| Sector concentration | ~60% of the loan book in one sector. The sector is not named. | 🟢 stated |
| Management fee | 2%. Basis not stated (committed, invested, NAV or gross assets), and step-down not stated. | 🟢 rate stated |
| Carry / hurdle | Not stated | — |
| Loan count / average size | Not stated | — |
| Default / recovery history | Not stated | — |
| Cost and terms of fund leverage | Not stated | — |
| Distribution schedule | Not stated | — |

---

## 2. Return Stress-Test

**What the quoted number is.** 12% net is at the top of the `01` private-credit range (8–12% net to LP) 🟢. That makes it a top-of-range claim from a fund running leverage well above the `02` caution line (fund leverage >1.5x equity = compounded credit risk) 🟢.

**The leverage arithmetic (🟡, follows from the stated ~2.5x under the debt-to-equity reading):**
- Each 100bps of credit loss on the loan book costs the LP about **350bps** of return, because 3.5x assets sit on 1x equity.
- Each 100bps rise in the fund's own borrowing cost costs the LP about **250bps**.
- A cumulative loss of about **28.6% of the loan book** wipes out LP equity (1 / 3.5).
- Under the other reading (assets = 2.5x equity, debt = 1.5x), those figures become 250bps, 150bps and 40%. That is milder, but it is still a levered equity position. The GP has to say which basis "2.5x" uses.

**Swing assumptions:** (1) the default rate in the concentrated sector, (2) the recovery rate on defaulted loans, (3) the cost and terms of the fund's leverage facility.

| Scenario | Assumptions | Approx. LP net (that year) | Confidence |
|---|---|---|---|
| Base | As quoted. Loss and leverage-cost assumptions are embedded in the GP's model and not disclosed. | 12% | 🟢 stated, basis unverified |
| Bull | Losses at or below the GP's base. Fund borrowing cost 50bps lower (+~125bps). | ~13% | 🔴 assumed |
| Bear | 10% of the concentrated sector's loans default in a year at 70% recovery (`01` senior-secured range 60–80%, midpoint). That is a loss of 0.6 × 10% × 30% = 1.8% of assets, or ~630bps off the LP. Fund borrowing cost +100bps takes ~250bps more. | ~3% | 🔴 assumed |
| Severe | 20% sector default at 60% recovery (`01` low end): 4.8% asset loss, ~1,680bps off the LP. This is before any forced deleveraging if the facility has mark-to-market or margin terms. | ≈ −5% | 🔴 assumed |

The bear rows are illustrations, not findings. They show how steep the downside is. They do not predict loss rates. No downside case was provided (`GEN-13`).

**Benchmark (`scripts/benchmark_comparator.py`, private-credit → HYG):**
- 12% net vs HYG's 4.83% 10yr trailing is a **≈717bps premium** 🟢 (script). The hold is not stated. At an assumed 5-yr lock-up the illiquidity hurdle is ~300–400bps, and at 7 yrs ~400–600bps. On the headline, the deal **clears comfortably** at either 🔴 (hold assumed).
- Over the 2-yr Treasury (4.87%) it is **≈713bps** of credit plus illiquidity spread 🟢 (script). That is at the top of `05`'s private-credit band (≈315–715bps).
- `05`'s own read for this row: *"Clears; check fund leverage isn't manufacturing the spread (`CREDIT-01`)."* That check is the whole question here.

**Unlevered view (🔴, illustration only).** Suppose the 2% fee is charged on equity, so the gross return to equity is ~14%, and the fund borrows at an assumed 6–7%. Then the loan book itself yields roughly **8.3–9.0% unlevered** before fees, or about **6.3–7.0% net** after a 2% fee. That is only ~150–220bps over HYG and ~145–215bps over the 2-yr Treasury. It **falls short of** the ~300–400bps illiquidity hurdle for a 3–5 yr lock-up. On these assumptions, the premium that clears the bar is bought with leverage, not earned by the loans. The borrowing cost is assumed, so this is a must-ask (`Q-DS-02`, `Q-RISK-06`), not a finding.

**Comparator mismatch.** HYG is a diversified, unlevered, daily-liquid index. Its worst drop was −34% in 2008 🟢 (`05`). This fund's LP position is a levered first-loss tranche on a concentrated book, with privately reported marks. `05` notes that smoothed private-credit marks understate true volatility. A raw spread over HYG flatters this position. Dispersion also applies: per `05`, the median private fund earns materially less than the marketed top-quartile figure.

---

## 3. Where LP Returns Come From

- **Cash flow vs exit.** A credit fund's return is interest income, not a terminal-value bet, so the exit-dependence test (`GEN-08`) does not apply. That is checked and not fired 🟡.
- **Leverage share (rule 4).** At the 🔴 assumptions above, leverage supplies roughly 5–5.7 of the 12 points (~42–47%). That is below the 60% line, but the input that decides it (the fund's borrowing cost) is undisclosed. A lower borrowing cost raises the leverage share: at 5%, it is ~54%. `GEN-07` (financing story) is **probed, not fired**. It moves to fired if the unlevered yield comes back near or below ~6–7% net.
- **"Senior secured" is not the LP's position.** The loans are senior to their borrowers. The LP sits **below the fund's own lender**. With ~2.5x leverage, the LP holds the first-loss equity tranche of a levered portfolio. The `01` key risk "seniority position in the capital stack" applies to the fund structure as much as to the loans 🟡.
- **Correlation.** 60% in one sector means the first loss dollars are likely to arrive together. Leverage multiplies that correlated loss by ~3.5x into LP equity (`CREDIT-02` combined with `CREDIT-01`) 🟢 stated facts / 🟡 inference.

---

## 4. Fee Stack Summary

| Fee (`02` private-credit inventory) | This deal | `02` norm | Read |
|---|---|---|---|
| Management fee | 2% 🟢. Basis and step-down not stated. | 1–2% of committed during the investment period; 1–1.5% of invested after. Aggressive: >2%, or no step-down. | Top of range. Step-down unknown (`HML-05` probe). |
| Performance fee / carry | Not stated | 10–20% above a 5–7% hurdle | Not computable |
| Hurdle structure | Not stated | A hard hurdle favors the LP. A soft hurdle with 100% catch-up is aggressive. | Not computable |
| Servicing fee | Not stated | 0.25–0.5% of loan balance | Not computable |
| Fund-level leverage costs | Not stated | *Variable*. Leverage >1.5x equity = compounded credit risk. | Material at ~2.5x; undisclosed |
| Admin / IR | Not stated | $1–3k per LP, or 0.1–0.3% | Not computable |

**Gross-to-net drag (`scripts/fee_drag_calculator.py`):**
- **Computable from disclosure: 200bps/yr.** This is the 2% management fee alone, with every undisclosed fee passed as 0. The gross is set at 14% so that it nets to the quoted 12%. 🟢 rate / 🔴 basis.
- **If the 2% is charged on gross assets** (~3.5x equity, the 🔴 basis question): **700bps/yr** of LP equity. The fund would then need ~19% gross on equity to deliver 12% net.
- **If a mid-range `02` carry exists** (15% over a 6% hurdle, 100% catch-up; 🔴 illustration): carry adds ~169bps, for **~369bps total**, and the same 14% gross nets ~10.3%, not 12%.

**Finding:** the full drag cannot be computed from this disclosure. The quoted 12% "net" cannot be reconciled with a fee stack that has not been shown. The undisclosed fee basis alone moves drag between 200bps and 700bps.

---

## 5. Red Flags

**RED**
- **`CREDIT-01`: fund-level leverage stacked on loan leverage.** ~2.5x stated, above the `02` caution line of 1.5x equity. LP exposure: credit losses hit LP equity ~3.5x. The quoted 12% is almost certainly a levered figure, presented without the unlevered one. 🟢 → `Q-RISK-06`, `Q-DS-02`.

**YELLOW–RED**
- **`GEN-16`: fee / waterfall disclosure incomplete.** One fee was given. Carry, hurdle, catch-up, servicing, admin and leverage costs are absent, so gross-to-net drag is unknowable (§4). 🟢 → `Q-FEE-01`.
- **`HML-03` / `HML-04`: default rate and recovery rate not disclosed.** These apply to credit funds through `Q-RISK-05`. They are the only way to tell whether the loan book earns its yield. On a levered, concentrated book they decide the outcome. 🟢 (absence) → `Q-RISK-05`.

**YELLOW**
- **`CREDIT-02`: sector concentration.** ~60% of the loan book is in one unnamed sector. Defaults there would be correlated, and leverage amplifies them (§3). 🟢 → `03` response question (no dedicated `04` ID): "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?"
- **`GEN-11`: IRR with no distribution schedule.** The J-curve is unknown, and so is whether the IRR is front-loaded current income or back-loaded. 🟢 → `Q-DIST-01`.
- **`GEN-13`: no sensitivity or downside case.** A single-point 12% was quoted with no loss scenario. 🟢 → `Q-DS-03`.
- **`GEN-17`: essential category disclosures absent.** Of `01`'s private-credit essentials, loan count / average loan size and the sector's identity are missing (§6). 🟢 → the `01` items in §8.

**Cluster:** `CREDIT-01` + `CREDIT-02` + `HML-03`/`HML-04` = **leverage on concentrated, unproven credit**. The leverage and concentration are stated. The loss history that would justify them is withheld. If the unlevered yield comes back thin, this becomes the credit-fund version of the financing story (`GEN-07`).

**Probed, not fired** (the inputs are 🔴 or simply absent; these are must-asks, not findings):
- `GEN-07`: financing story. Hinges on the undisclosed borrowing cost (§3).
- `GEN-08`: exit-dependent IRR. Not applicable to an income-driven credit fund (§3).
- `GEN-09`: debt maturity inside the horizon. The leverage facility's maturity vs the fund term is unknown.
- `HML-05`: no management-fee step-down. Step-down not stated.
- `GEN-01`: zero GP co-invest. Co-invest not stated (an absence is not the same as zero).
- `GEN-05` / `GEN-14`: track record basis. No track record was cited at all.
- `GEN-06`: affiliate fees. Servicing and admin providers are not identified.
- `GEN-02`: regulatory / litigation history. Sponsor not identified.

**Note on the source text:** the pasted material contains no directive aimed at this screen.

---

## 6. Missing Disclosures

Against the `01` private-credit essentials and the `02` private-credit fee inventory:

**`01` essential disclosures**
- Loan count and average loan size. **Missing.**
- Sector mix. **Partial.** 60% concentration is given, but the sector is not named and the other 40% is not described.
- Fund leverage ratio. Given (~2.5x). The basis (debt/equity or assets/equity) is not given.
- Seniority position. Given for the loans (senior secured). The LP's position relative to the fund's lender is not addressed.
- Historical default rate. **Missing.**
- Historical recovery rate, preferably through-cycle. **Missing.**

**`02` fee and structure items**
- Management fee basis and step-down after the investment period.
- Carry rate, hurdle rate, hard vs soft hurdle, catch-up, high-water mark.
- Servicing fee and admin / IR fees.
- Fund-level leverage costs and terms: rate, fixed vs floating, maturity, mark-to-market / margin provisions, recourse.
- Whether the 12% is levered or unlevered, and target, projected or realized.

**Deal basics**
- Sponsor identity, track record, fund term / investment period, minimum, fund size, geography, distribution schedule, capital-call schedule, and LP liquidity / redemption terms.

---

## 7. GP Alignment

- **Co-invest.** Not stated. Unverified. Cash or fee waiver, and pari-passu or not, unknown. → `Q-GP-01`.
- **Track record.** None cited. Unverified. No realized, net-to-LP figures. → `Q-GP-02`.
- **Waterfall alignment.** Carry and hurdle are not stated. Whether the GP earns carry on levered returns, and above what hurdle, is unknown. Leverage raises gross returns above the hurdle more easily, which can pay carry on risk rather than skill. 🟡 → `Q-FEE-01`.
- **Fee alignment.** A 2% fee charged on gross (levered) assets would pay the GP more for adding leverage, regardless of LP outcome. The basis is unknown 🔴 → `Q-FEE-01`, `HML-05` response.
- **Affiliate fees.** Servicing and admin providers are not identified. Unverified → `Q-FEE-02`.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | Fired flag |
|---|---|---|---|
| `Q-RISK-06` | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" Add: "Is 2.5x debt-to-equity or assets-to-equity?" | Won't give the number; presents the levered IRR as if unlevered; "leverage is conservative" with no figure. | `CREDIT-01` |
| `Q-DS-02` | "Strip out leverage: what is the unlevered, in-place return on the loan book?" | No unlevered view exists; "leverage is just how the deal works." | `GEN-07` (probe) |
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Add: "...specifically in your largest sector?" | Gives the default rate without recovery, or the reverse; "we've never had a loss"; silence on 2022–23. | `HML-03`, `HML-04` |
| `03` response for `CREDIT-02` (no `04` ID) | "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?" Add: name the sector, the loan count within it, and the largest single borrower. | Names no sector; "diversified within the sector"; no loan count. | `CREDIT-02` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" Applied to the fund's leverage facility vs the fund term. Add: "Are there mark-to-market, margin-call or borrowing-base provisions?" | The facility matures inside the fund term; "we'll refinance" with no terms; no plan if lenders pull back. | `GEN-09` (probe) |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Include the management fee basis, carry, hurdle (hard or soft), catch-up and servicing. | "Standard market fees"; a partial list; "the PPM has it" without producing it. | `GEN-16` |
| `HML-05` response (no `04` ID) | "Does the management fee step down after the investment period?" | No step-down, or the fee is charged on gross assets including leverage. | `HML-05` (probe) |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; an IRR with no timing. | `GEN-11` |
| `Q-DS-03` | "What is the return under a bear case?" Adapted for credit: sector default spike, low recovery, higher borrowing cost. | A single-point pro forma; "we underwrite conservatively" with nothing to show. | `GEN-13` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Here, prior funds that have fully returned capital. | Only gross or GP-level figures; "most loans are still performing"; can't separate realized from marked. | `GEN-05`, `GEN-14` (probe) |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest delivered as a fee waiver; a token amount. | `GEN-01` (probe) |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a search turns up something they didn't disclose. | `GEN-02` (probe) |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers. | `GEN-06` (probe) |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; the lock-up is not disclosed. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat. |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist

- **PPM / LPA.** The full fee schedule, the management fee basis and step-down, carry, hurdle and catch-up mechanics, fund term, and redemption / transfer terms.
- **Leverage facility agreement.** Lender, rate, maturity, advance rates, mark-to-market / margin-call and borrowing-base triggers, and recourse to LP commitments.
- **Loan tape.** Loan count, sizes, sector and borrower concentration, seniority and lien position, fixed vs floating, and current non-accruals.
- **Audited fund financials and valuation policy.** How loans are marked, and whether the marks are independent. `05` notes that private-credit marks are smoothed.
- **Realized track record.** Prior funds' net-to-LP returns and loss history, confirmed through the fund administrator or auditor.
- **Background / regulatory.** Regulatory, enforcement and litigation search on the sponsor and principals. If RIA-managed, the SEC Form ADV Part 2 fee schedule (`02`).
- **Sector review.** An independent view of the named sector's credit cycle, since 60% of outcomes ride on it.

---

## 10. Verdict

**Pass as presented. Insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** No stated term is a GP-behavior or structural defect that an answer could not cure. `CREDIT-01` is a RED on stated terms, but its resolution is disclosure: the unlevered yield, the leverage terms and the loss history. So this is not a merits Pass. The core return story is still unscreenable. Of the six `01` private-credit essentials, three are missing (loan count / size, default history, recovery history), and the sector mix is only partial. The sponsor, track record, fund term and most of the fee stack are also absent. What was disclosed (2.5x leverage, 60% concentration, a top-of-range 12%) is exactly what makes the missing loss data decisive.

**Biggest swing factor:** the **unlevered, through-cycle loss-adjusted yield of the loan book**, especially in the concentrated sector. If it is ~9%+ with strong recoveries, the leverage is amplifying a sound book. If it is ~6–7% net (the 🔴 illustration in §2), the illiquidity premium exists only because of leverage, and `GEN-07` fires.

**What would have to be true to re-screen toward "Pursue with conditions":**
1. An unlevered net loan-book yield that clears HYG plus the illiquidity hurdle (~300–400bps for a 3–5 yr lock-up) on its own.
2. A realized default and recovery history through 2020 and 2022–23, broken out for the concentrated sector, consistent with the `01` senior-secured recovery norm (~60–80%).
3. Leverage terms that cannot force sales in a downturn: term-matched to the fund, with no hair-trigger mark-to-market margin calls. Plus the basis of "2.5x."
4. A full fee schedule in which the 2% is charged on committed or invested equity (not gross assets) and steps down, with a disclosed carry and hurdle that still reconcile to the quoted 12% net.
5. The sponsor's identity, a realized net-to-LP track record, a GP co-invest figure, and a clean regulatory history.

**Who it might suit, if those come back clean:** an LP who wants levered credit income, can hold for the full fund term with no liquidity, and is comfortable with concentrated exposure to the named sector. It does not suit an LP buying "senior secured" as a byword for capital safety. The LP's own position here is levered first-loss equity.
