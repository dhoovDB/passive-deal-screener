# Eval fixture 05
*Iteration-19 run 1, 2026-11-29, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 40c2e33bfd62 (LF).*

**Verdict: Pursue with conditions.** The 12% headline clears its public hurdle on paper, but most of that clearance looks like it comes from 2.5x fund leverage on a loan book with 60% in one sector. Leverage multiplies a sector shock. The fund earns more diligence only if the unlevered book and the credit-facility terms hold up.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private credit (fund) 🟢 |
| Deal type | Private credit fund, debt (routes to `02` Private credit funds; `GEN-`, `CREDIT-`, `HML-` flags; HYG / PRIV + 2yr Treasury comparator) |
| Position | "Senior secured" loans 🟢. Lien type (first-lien vs unitranche vs second-lien) not stated |
| Sponsor / GP | Not stated |
| Geography | Not stated |
| Minimum | Not stated |
| Hold / fund term | Not stated (class norm 3–7 yrs, `01`) |
| Raise / fund size | Not stated |
| Claimed return | 12% net IRR to investors 🟢. Not stated whether this is a target or a realized figure, or whether it is levered or unlevered |
| Fund-level leverage | ~2.5x 🟢. Basis not stated (debt-to-equity or assets-to-equity) |
| Concentration | ~60% of the loan book in one sector 🟢. Sector not named |
| Management fee | 2% 🟢. Basis (committed, invested, or gross assets) and step-down not stated |
| Performance fee / hurdle | Not stated |
| Loan count / avg size | Not stated |
| Default / recovery history | Not stated |

## 2. Return Stress-Test

**Benchmark (`scripts/benchmark_comparator.py`, private-credit → HYG):** 12.00% net vs HYG's 4.83% 10yr = **≈717 bps over comparator**. The illiquidity hurdle is ~300–400 bps for a 3–5 yr lock-up and ~400–600 bps at 7 yrs. Hold is not stated, so I ran 3, 5 and 7 years 🔴, and the headline **clears comfortably** at all three. Over the 2yr Treasury (4.87%) the headline spread is ≈713 bps 🟢.

**The comparison is not risk-matched.** HYG is an unlevered basket of hundreds of issuers. This fund is a 2.5x-levered, sector-concentrated book. `05` says explicitly for this row: check that fund leverage isn't manufacturing the spread (`CREDIT-01`). PRIV is the conceptually closer proxy, but it is unseasoned (≈4.57% annualized since its 2025-02 launch) and can't anchor a hurdle yet. `05` also warns that private-credit vehicles report smoothed marks, so any "low volatility" in the fund's reporting understates true risk.

**Unlevered read 🟡 (derived from the stated terms; fee basis and borrowing cost 🔴 assumed).** Assume the 12% is net of only the 2% fee charged on LP equity, so gross equity return is ~14%, and assume ~2.5x means debt-to-equity (assets = 3.5x equity). Then:

| Fund borrowing cost (🔴) | Implied loan-book yield | Unlevered net to LP (same 2% fee) | Unlevered premium over HYG | Share of the 717 bps premium supplied by leverage |
|---|---|---|---|---|
| 6% | ≈8.3% | ≈6.3% | ≈146 bps | ≈80% |
| 7% | ≈9.0% | ≈7.0% | ≈217 bps | ≈70% |
| 8% | ≈9.7% | ≈7.7% | ≈288 bps | ≈60% |

For the unlevered loan book to clear HYG + 300 bps on its own, the fund's borrowing would have to cost about **8.2% or more**. At any cheaper borrowing cost, leverage is what turns a thin credit premium into a "clears comfortably." On the gentler reading of 2.5x as assets-to-equity, the 7% case puts the unlevered book near HYG + 300 bps, right at the bottom of the hurdle.

**Scenarios (illustrative; swing assumptions 🔴):**

| Case | Swing assumptions | Approx. LP net IRR (5-yr hold assumed) |
|---|---|---|
| Bull | Fund borrowing cost falls ~100 bps; no credit losses | ≈14.5% (each 100 bps of funding cost moves LP equity ~250 bps at 2.5x debt-to-equity) |
| Base | As quoted | 12% 🟢 (claimed; unverified) |
| Bear | Concentrated sector (60% of book) sees 15% of loans default at 60% recovery (the low end of `01`'s 60–80%), and funding cost rises ~100 bps | ≈7%. The credit loss is ~3.6% of assets, which is **~12.6% of LP equity at 3.5x assets** (~9% at 2.5x). That erases about a year of the quoted return. With the funding cost rise, the IRR lands below the ~7.8–8.8% hurdle (HYG + 300–400 bps) |

The three swing assumptions:
1. Default and recovery in the concentrated sector.
2. The fund's borrowing cost.
3. Whether the credit facility can force deleveraging. If the facility marks its borrowing base to market, a sector selloff shrinks the borrowing base and forces loan sales at distressed prices or a halt to LP distributions, at the worst point in the cycle. That turns the recovery band into realized losses below it. I can't size this from the disclosure; it's the biggest unknown.

The same bear-case loss on an unlevered book would cost the LP about 0.7 points a year. Leverage turns it into about 2.5 points a year.

## 3. Where LP Returns Come From

- **Exit / terminal value:** largely not applicable. A credit fund's return is interest income plus return of principal, not a sale-price bet, so `GEN-08` doesn't fire. That is only true if distributions track income, and no distribution schedule was given (`GEN-11`).
- **Cash flow:** contractual interest on senior secured loans. That's the asset story, ≈8.3–9.7% implied loan yield at the assumed borrowing costs above 🔴.
- **Leverage:** **flagged.** On the illustrative math, leverage supplies ~40–50% of the 12% headline and **~60–80% of the premium over HYG** 🟡/🔴. That is above the >60% line for the premium at every assumed borrowing cost at or below 8%. The stated fact is 2.5x fund leverage (`CREDIT-01`, fired). Whether the return is a financing story in the full sense depends on the facility cost, which is not disclosed. `GEN-07` is therefore cited as the family `CREDIT-01` belongs to, not fired on an assumed number. Must-ask: Q-DS-02, Q-RISK-06.
- **Structural point 🟡:** with fund-level debt, the fund's lender has first claim on the loan book. "Senior secured" describes the loans, not the LP's position. The LP holds the levered equity slice beneath the facility, so `01`'s Low-Med risk tier for senior secured private credit doesn't carry over at 2.5x.

## 4. Fee Stack Summary

| Fee (`02` private credit) | Typical | This deal | Status |
|---|---|---|---|
| Management fee | 1–2% of committed (investment period), 1–1.5% of invested after | 2% 🟢 | Top of range. Basis and step-down not stated (no step-down is `02`'s aggressive marker) |
| Performance fee / carry | 10–20% above 5–7% hurdle | Not stated | Gap |
| Hurdle structure | Hard hurdle LP-favorable; soft + 100% catch-up aggressive | Not stated | Gap |
| Servicing | 0.25–0.5% of loan balance | Not stated | Gap |
| Fund-level leverage costs | *Variable* | 2.5x leverage stated; cost not stated | Gap. Above `02`'s 1.5x "compounded credit risk" line |
| Admin / IR | $1–3k/LP or 0.1–0.3% | Not stated | Gap |

**Gross-to-net drag on disclosed terms: 200 bps/yr** (`scripts/fee_drag_calculator.py`: gross 14% → net 12%, management fee 2% annual, all undisclosed fees passed as 0, hold 5 yrs ASSUMED 🔴; for a recurring-only fee the hold doesn't change the bps figure). **That is a floor, not the drag.** The true total isn't computable from this disclosure, and that is the finding. Two illustrative cases 🔴:

- **Market-norm carry added** (15% over a 6% hurdle, 100% catch-up): drag ≈ **388 bps/yr**. The portfolio would need ≈16% gross equity return to deliver the quoted 12% net.
- **2% charged on gross assets including leverage** (3.5x equity): drag ≈ **700 bps/yr** on LP equity. That requires ≈19% gross equity return for 12% net. The fee basis matters far more than usual here because of the leverage.

Both cases are a §6 gap, not a finding against the deal. If the 12% is already net of all fees and carry, these don't reduce it. They show how much has to be true underneath.

## 5. Red Flags

**RED**
- **`CREDIT-01` — fund-level leverage stacked on loan leverage (fired, stated 🟢).** ~2.5x is above `02`'s 1.5x threshold on either reading of the multiple. Mechanism: each 1% of loan-book loss costs the LP ~3.5% of equity (2.5% on the assets-to-equity reading). The quoted 12% is likely a levered figure presented without an unlevered counterpart. LP exposure: equity-like downside under a senior-secured label, plus forced-deleveraging risk if the facility marks to market. (Financing-story family `GEN-07` cited; not fired independently because the facility cost is 🔴.) → Q-RISK-06, Q-DS-02.

**YELLOW–RED**
- **`HML-03` — default rate not disclosed (fired on absence).** No credit-loss history for a fund whose leverage multiplies every loss. → Q-RISK-05.
- **`HML-04` — recovery rate not disclosed (fired on absence).** `01` puts the historical recovery band at ~60–80% with wide dispersion. At 2.5x, a 60% vs 80% recovery outcome is the difference between a dented year and a lost one. → Q-RISK-05.
- **`GEN-16` — no fee or waterfall disclosure (fired, partial).** The management fee is stated. Performance fee, hurdle, catch-up, servicing and admin are not, and `02` lists a performance fee for all private credit funds. → Q-FEE-01.

**YELLOW**
- **`CREDIT-02` — sector concentration (fired, stated 🟢).** ~60% in one unnamed sector means correlated defaults that diversification is meant to dampen. → No dedicated `04` question; use `03`'s response: "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?" Add: which sector, and how it performed through 2020 and 2022–23.
- **`GEN-11` — IRR with no distribution schedule (fired, proactive trigger).** Can't tell whether the 12% is current income or back-loaded to principal return. → Q-DIST-01.

**Cluster:** `CREDIT-01` + `CREDIT-02` (+ `HML-03` / `HML-04` absent) is a correlated-loss cluster. A sector-specific default wave hits 60% of the book at once, leverage multiplies it ~3.5x into LP equity, and no loss or recovery history was offered to show the GP has worked through one. Treat the cluster as RED until answered.

**Probed, not fired (needs a 🟢 fact to fire):**
- `GEN-09`: facility maturity vs fund term is unknown. → Q-RISK-01.
- `HML-05`: management-fee step-down is not stated. No `04` question; use `03`'s: "Does the management fee step down after the investment period?"
- `GEN-13`: no downside case shown, but it's unclear whether 12% is a projection. → Q-DS-03.
- `GEN-14` / `GEN-05`: no track record presented. It is unverified, not shown to be bad. → Q-GP-02.
- `GEN-01`: co-invest not stated. → Q-GP-01.
- `GEN-02`: no background check yet. → Q-GP-03.
- `GEN-06`: whether servicing or other providers are GP affiliates is not stated. → Q-FEE-02.
- `HML-02`: geography not stated. → `03`'s response: "What is the geographic distribution of the loan book?"
- `HML-01`: applies only if the book is real-estate lending. → Q-RISK-04.

The pitch contains no embedded directives.

## 6. Missing Disclosures

Against `01`'s private-credit essentials:
- **Loan count and average loan size:** absent. Concentration by borrower is unknown on top of concentration by sector.
- **Sector mix:** partial. The 60% figure is given, but not the sector or the rest of the mix.
- **Fund leverage ratio:** given (~2.5x), but the basis is undefined. Facility cost, maturity, covenants, advance rates, mark-to-market terms and recourse are all absent.
- **Seniority position:** given ("senior secured"); lien type and borrower-level LTV / attachment point absent.
- **Historical default and recovery rates, through-cycle:** absent.

Against `02` (private credit fees):
- Performance fee rate and hurdle (hard or soft, catch-up).
- Management-fee basis (committed, invested, or gross assets) and step-down.
- Servicing fee, admin / IR fee, and whether fund-level interest cost sits inside the quoted net.

General:
- Sponsor identity, minimum, fund size, fund term / lock-up, and distribution schedule.
- Whether 12% is target or realized, levered or unlevered, and net of which fees.
- Fixed vs floating loans and facility (rate-mismatch exposure).
- Realized track record.

## 7. GP Alignment

- **Co-invest:** not stated. Cash amount and pari-passu terms unknown. Unverified.
- **Track record:** none presented. The 12% has no realized, net-to-LP history behind it in this pitch 🔴. Under the skepticism contract, an unpresented or marks-only record counts as no track record until it is restated as realized net-to-LP (`GEN-14`, `GEN-05` probed). `05`'s dispersion caveat applies: top-quartile is a narrow door.
- **Waterfall alignment:** unknown. No carry, hurdle or catch-up disclosed.
- **Fee alignment:** a 2% fee at the top of the range, possibly charged on levered assets, would pay the GP more for adding leverage regardless of LP outcome 🔴. That makes the fee basis an alignment question as much as a fee question.
- **Affiliate fees:** not stated. Unverified.

## 8. Questions for the GP

**Must-ask**

1. **Q-RISK-06 (`CREDIT-01`)**: "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" Add: define 2.5x (debt-to-equity or assets-to-equity), and give the facility's cost, maturity, advance rates, covenants, and whether the borrowing base is marked to market.
   - **Bad answer:** won't give the unlevered figure; "leverage is conservative" with no number; presents the 12% as if unlevered.
2. **Q-DS-02 (`GEN-07`)**: "Strip out leverage — what is the unlevered, in-place return?"
   - **Bad answer:** treats the levered IRR as the only relevant figure; "leverage is just how the fund works."
3. **`CREDIT-02` (03 response; no `04` question)**: "What is the sector breakdown of the portfolio, and your single-largest-sector exposure?" Add: name the sector and its performance in 2020 and 2022–23.
   - **Bad answer:** "we have deep expertise in the sector" in place of a breakdown; no stress history for that sector.
4. **Q-RISK-05 (`HML-03`, `HML-04`)**: "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?"
   - **Bad answer:** default rate without recovery (or vice versa); "we've never had a loss"; silence on 2022–23.
5. **Q-FEE-01 (`GEN-16`)**: "Can you provide the complete fee schedule and the full distribution waterfall?" Add: what the 2% is charged on, and whether it steps down after the investment period (`HML-05`, `03` response).
   - **Bad answer:** "standard market fees"; "the PPM has it" without producing it; fee basis left vague.
6. **Q-FEE-04 (adapted to the performance-fee hurdle)**: "What hurdle do LPs receive before the GP earns a performance fee, and is it hard or soft?"
   - **Bad answer:** no hurdle, a hurdle below `02`'s 5% marker, or a soft hurdle with 100% catch-up.
7. **Q-GP-02 (`GEN-05`, `GEN-14`)**: "Can you restate your track record as net-to-LP IRR on fully-realized funds only?"
   - **Bad answer:** offers only gross or marked figures; "most loans are still performing"; can't separate realized from unrealized.
8. **Q-DIST-01 (`GEN-11`)**: "What is the projected distribution schedule, and at what milestones does LP capital start returning?"
   - **Bad answer:** "we'll distribute when the portfolio supports it" with no milestones.
9. **Q-RISK-01 (`GEN-09`)**: "When does the facility mature relative to the fund term, and what's the refinance or extension plan?"
   - **Bad answer:** facility matures inside the fund term; "we'll refinance" with no terms.
10. **Q-DS-03 (`GEN-13`)**: "What is the LP return under a bear case — a default wave in your largest sector, recoveries at the low end, higher funding cost?"
    - **Bad answer:** a single-point projection; "we underwrite conservatively" with nothing to show.
11. **Q-GP-01 (`GEN-01`)**: "How much of your own capital is in this fund, on the same terms as LPs?"
    - **Bad answer:** a fee waiver presented as co-invest; a token amount on better terms.
12. **Q-GP-03 (`GEN-02`)**: "Have you or your principals faced any regulatory action, enforcement, or investor litigation?"
    - **Bad answer:** "nothing material"; a search surfaces something undisclosed.
13. **Q-FEE-02 (`GEN-06`)**: "Which service providers are GP-affiliated (servicing, administration), what do they charge, and are those rates benchmarked?"
    - **Bad answer:** "all arm's-length" without naming providers.
14. **Q-LIQ-01**: "What are my options if I need to exit before the fund term ends?"
    - **Bad answer:** "a secondary market may develop"; lock-up length left undisclosed.

**Nice-to-ask**
- **Q-RISK-04 (`HML-01`)**, escalate to must-ask if the book is real-estate lending: "What is the average portfolio LTV on as-is value, not just ARV?"
  - **Bad answer:** LTV-on-ARV only.
- **`HML-02` (03 response)**: "What is the geographic distribution of the loan book?"
  - **Bad answer:** no breakdown offered.
- **Q-RISK-02 (`GEN-10`)**, only if the facility floats with a rate cap: "When does the cap expire relative to facility maturity, and what does extending it cost?"
  - **Bad answer:** "rates should be lower by then."
- **Q-DIST-02**: "When are capital calls expected, and what's the consequence of a missed call?"
  - **Bad answer:** "calls as needed"; punitive dilution buried in the docs.
- **Q-GP-04 (`GEN-04`)**: "How have headcount and credit-monitoring capacity grown alongside AUM?"
  - **Bad answer:** AUM multiplied while the team stayed flat.
- **Q-LIQ-02**: "When are K-1s delivered, and have they historically met the filing deadline?"
  - **Bad answer:** a history of extensions.

## 9. Diligence Checklist

- **PPM / LPA:** fee basis, step-down, performance fee, hurdle, catch-up, fund term, distribution policy, key-person and removal terms.
- **Credit facility agreement:** lender, cost, maturity, advance rates, borrowing-base marking method, covenants, cure rights, recourse. This document settles the forced-deleveraging question.
- **Loan tape (loan level):** sector, borrower, size, lien position, borrower LTV / leverage, coupon, fixed vs floating, maturity, non-accruals and watch-list names.
- **Audited financials for this and prior funds**, the valuation policy, and whether a third-party valuation agent marks the book (smoothed marks understate risk, per `05`).
- **Realized track record of prior funds**, verified from audited statements, not the pitch deck.
- **Background / regulatory:** SEC Form ADV Part 2 (fee schedule, disciplinary history) if RIA-managed; SEC / FINRA / state actions and litigation search on the principals.
- **Independent research on the concentrated sector:** default cycle history and current stress indicators.
- **Administrator and auditor confirmation**, and a check that the facility lender is an independent institution.

## 10. Verdict

**Pursue with conditions**

*Screening output only, not investment advice.*

**Reasoning.** The stated terms are senior secured loans, a 2% fee at the top of the normal range, and a 12% net at the top of `01`'s 8–12% private-credit band. On those terms the fund earns another look. No RED sits in `03`'s GP-behavior or Structural sections, and the essential disclosures are partly present (leverage, seniority, partial sector mix), so this is a merits verdict, not "insufficient disclosure." The headline clears HYG by ≈717 bps against a ~300–600 bps hurdle 🟢.

That clearance is mostly borrowed. The fired RED (`CREDIT-01`) and the concentration flag (`CREDIT-02`) compound each other. On the stated structure, the unlevered loan book clears HYG + 300 bps only if the fund borrows at ~8.2% or more 🟡/🔴. A plausible sector-stress bear case pushes LP net to ≈7%, below the illiquidity hurdle 🔴.

**Biggest swing factor:** how the 2.5x leverage behaves in a downturn of the concentrated sector. That comes down to the facility's terms (mark-to-market borrowing base, covenants, maturity) and the sector's real default and recovery history.

**Conditions (all must clear):**
1. The GP provides the unlevered return and full facility terms. The unlevered book clears HYG + ~300–400 bps on its own, or the LP consciously accepts that the premium is a leverage bet.
2. The facility is term-matched to the fund and does not mark its borrowing base to market, or it carries cushion the GP can show survives the bear case above.
3. The concentrated sector is named, with through-cycle default and recovery data at or above `01`'s 60–80% recovery band.
4. A full fee schedule is provided: the 2% is charged on LP equity or invested capital, not gross levered assets, with a step-down and a hard (or at least non-100%-catch-up) hurdle.
5. A realized, net-to-LP track record is verified from audited prior-fund statements.

**Who it suits:** an LP who can hold through the (still unstated) fund term and has little existing exposure to the concentrated sector. The LP should size this as a high-yield satellite with equity-like downside, not as a "senior secured" ballast holding.

**What would turn it to Pass:**
- the unlevered book trails HYG + 300 bps;
- the facility is mark-to-market with thin cushion;
- the fee is charged on gross assets;
- the GP won't disclose default and recovery history.
