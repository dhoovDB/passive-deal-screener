# Eval fixture 05
*Iteration-18 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal Screen: Private Credit Fund (12% net IRR, ~2.5x fund leverage, ~60% single-sector)

**Verdict: Pursue with conditions.** The headline clears its public hurdle by a wide margin, but the 12% is a levered figure on a concentrated book: roughly 2.5x fund leverage (`CREDIT-01`, RED) stacked on ~60% single-sector exposure (`CREDIT-02`, YELLOW). Proceed to diligence only if the GP can show the unlevered loan-book yield, the leverage facility terms, and through-cycle default and recovery history.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated / from a reference, 🟡 inferred, 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Private credit (fund) 🟢 |
| Deal type | Private credit fund (debt), senior secured 🟢 |
| Sponsor / GP | Not stated |
| Geography | Not stated |
| Minimum investment | Not stated |
| Hold / fund term | Not stated (`01` norm for private credit: 3–7 yrs, committed capital) |
| Raise / fund size | Not stated |
| Claimed return | 12% net IRR to investors 🟢. Not stated whether this is a target, a projection, or realized history |
| Fund-level leverage | "~2.5x" 🟢. Basis not stated: debt-to-equity (loan book ≈ 3.5x equity) or assets-to-equity (loan book ≈ 2.5x equity) |
| Sector concentration | ~60% of the loan book in one sector 🟢. The sector is not named |
| Seniority | Senior secured 🟢. Lien position (first-lien, unitranche, etc.) not stated |
| Management fee | 2% 🟢. Base (committed, invested, or gross assets) and step-down not stated |
| Carry / hurdle / other fees | Not stated |
| Loan count / average loan size | Not stated |
| Default / recovery history | Not stated |
| Distribution schedule | Not stated |

---

## 2. Return Stress-Test

**Public benchmark (from `scripts/benchmark_comparator.py`, private-credit → HYG):**

- 12.00% claimed net vs HYG 4.83% 10yr trailing → **≈717 bps premium** 🟢.
- Illiquidity hurdle: ~300–400 bps for a 3–5 yr lock-up, ~400–600 bps at 7 yrs. **Clears comfortably at every point in the 3–7 yr range** 🟢. (The hold is not stated. The script defaulted to 5 yrs, and I re-ran it at 3 and 7 yrs. Same verdict.)
- Over the duration-matched Treasury floor (2yr, 4.87%): **≈713 bps** of credit plus illiquidity spread 🟢. `05` puts private credit at ≈315–715 bps over the 2yr, so this fund is at the very top of the band.

**Why "clears" isn't the end of it:**

- 12% net is at the **ceiling** of `01`'s 8–12% private-credit range 🟢, and it's reached *with* 2.5x leverage. `05`'s private-credit row says explicitly to check that fund leverage isn't manufacturing the spread (`CREDIT-01`). HYG is an unlevered, diversified basket of hundreds of issuers. A 2.5x-levered, 60%-one-sector book is not a risk-matched swap for it, so part of the ≈717 bps is pay for leverage and concentration, not for illiquidity 🟡.
- `05` notes that private-credit vehicles report *smoothed* marks, so their apparent low volatility understates true risk 🟢. That matters more at 2.5x, because the marks being smoothed are levered.
- The 12% is unverified as stated. A quote with no track record, no distribution schedule, and no downside case is a single point (`GEN-13`, `GEN-11`).

**The 2–3 swing assumptions:**

1. **Credit losses in the concentrated sector, multiplied by leverage.** Every 1% of loss on the loan book is ≈3.5% of LP equity if "2.5x" means debt-to-equity, or ≈2.5% if it means assets-to-equity 🟡 (arithmetic on the stated leverage). A ~29% loss on assets (D/E reading) or ~40% (A/E reading) wipes out equity entirely.
2. **Leverage facility terms**: cost, fixed vs floating, maturity vs fund life, and whether it's mark-to-market with margin calls. All unstated. The specific failure mode is a facility that marks the collateral and forces deleveraging (selling loans at distressed prices) at the moment the concentrated sector is under stress. That locks in the loss the leverage just multiplied 🔴 (terms unknown).
3. **Management fee base.** 2% of equity is 200 bps of drag. 2% of *gross assets* on a levered book is 500–700 bps of equity drag (2% × 2.5 or × 3.5) 🟡 (arithmetic). The second reading would imply a ~17–19% gross equity return to net 12%, which is hard to reconcile with a senior secured book. Either the fee is on equity/committed capital or the 12% needs scrutiny.

**Scenarios** (illustrative, 5-yr hold assumed, loss taken at exit, ignores lost coupon on defaulted loans and any facility-driven forced sales, so these flatter the bear case). Default rates are 🔴 assumed. Loss-given-default uses `01`'s ~60–80% historical recovery (LGD 20–40%) 🟢.

| Case | Assumption | Loss on loan book | LP equity loss (3.5x / 2.5x) | Approx. LP net IRR (3.5x / 2.5x) |
|---|---|---|---|---|
| Bull | Clean credit, cheap and stable facility | ~0% | ~0% | ~12%, as quoted |
| Base (mild stress) | 15% of the concentrated sector defaults, 30% LGD | 2.7% | 9.4% / 6.8% | ≈10.8% / 11.1% |
| Bear | 30% of the concentrated sector defaults, 40% LGD | 7.2% | 25.2% / 18.0% | ≈8.6% / 9.6% |
| Tail | 50% of the concentrated sector defaults, 40% LGD | 12.0% | 42.0% / 30.0% | ≈6.1% / 7.9% |

**Read:** in a sector downturn the IRR falls from top-of-band to mid- or low-band. Add forced deleveraging or lost coupon income and the tail moves toward HYG-like returns, while the LP still carries the illiquidity. Because 60% of the book is in one sector, the bear case only needs one sector to go wrong.

---

## 3. Where LP Returns Come From

- **Cash flow vs exit:** private credit returns are contractual coupon income, not terminal value. **Not exit-dependent** 🟡. `GEN-08` does not fire.
- **Leverage:** this is the real question. With 2.5x fund leverage, the LP's 12% is (unlevered loan yield) + 2.5x the spread between that yield and the facility's cost, minus fees. A meaningful share of the 12% is almost certainly leverage 🟡. Whether it's **>60%** can't be measured, because neither the unlevered book yield nor the borrowing cost is disclosed 🔴. That makes it a must-ask (`Q-DS-02`, `Q-RISK-06`), not a fired flag.
- **Financing-story family:** `03` links `CREDIT-01` to `GEN-07`. Fund leverage is how a modest loan-book yield is levered into a marketable LP IRR, and it unwinds the same way. `GEN-07` is cited here as subsumed by `CREDIT-01` and isn't fired on its own: the "return driven by leverage, not the asset" share needs the unlevered yield to confirm.
- **Practical test:** if the unlevered, after-loss yield on the book sits low in or below `01`'s 8–12% band, the fund is a normal senior-credit book levered up to look top-of-range. If the GP can't produce that number, treat the 12% as a leverage product.

---

## 4. Fee Stack Summary

| Fee (`02` private credit inventory) | Disclosed? | Typical range (`02`) | This deal |
|---|---|---|---|
| Management fee | Yes, partially | 1–2% of committed during investment period; 1–1.5% of invested after. Aggressive: >2% or no step-down | **2%, at the ceiling.** Base and step-down not stated |
| Performance fee / carry | No | 10–20% above 5–7% hurdle | Not stated |
| Hurdle structure | No | Hard hurdle is LP-favorable; soft hurdle with 100% catch-up is aggressive | Not stated |
| Servicing fee | No | 0.25–0.5% of loan balance | Not stated |
| Fund-level leverage costs | No | *Variable*. Fund leverage >1.5x equity means compounded credit risk for the LP | Leverage ~2.5x stated. Its cost is not |
| Admin / IR | No | $1–3k per LP or 0.1–0.3% | Not stated |

**Gross-to-net drag (from `scripts/fee_drag_calculator.py`):**

- **Disclosed fees only:** 2% annual management fee → **200 bps/yr total drag.** Undisclosed fees were passed as 0, and gross was set at 14% as the implied figure (12% net + 200 bps) 🟡. The script flagged hold-years as ASSUMED (7), which doesn't affect a recurring-only stack.
- **Illustrative full stack** (🔴 assumed, typical `02` mid-range: 15% carry over a 6% hurdle with 100% catch-up, 0.35% servicing, 0.2% admin, 2% management, 5 yrs): **≈443 bps/yr** (255 recurring + 188 promote). On that stack the fund would need **~16% gross** to deliver 11.6% net.
- **If the 2% is on gross assets:** 500–700 bps/yr of management-fee drag alone 🟡.

**The finding:** total drag is **not computable from this disclosure**. The only disclosed figure (200 bps) is a floor, and plausible readings run from ~200 bps to well over 500 bps. Fund-level leverage costs are a further drag sitting inside the "net" figure (`02`). That makes `GEN-16` a fired flag.

---

## 5. Red Flags

**RED**

- **`CREDIT-01` — Fund-level leverage stacked on loan leverage (RED) 🟢.** Stated ~2.5x is well above `02`/`03`'s 1.5x-equity threshold. LP exposure: credit losses are multiplied ~2.5–3.5x at the equity level, and the quoted 12% is very likely a levered figure presented without its unlevered counterpart 🟡. Subsumes **`GEN-07`** (financing-story family, cited parenthetically; the leverage share isn't measurable without the unlevered yield). → `Q-RISK-06`, `Q-DS-02`.

**YELLOW–RED**

- **`GEN-16` — Incomplete fee and waterfall disclosure (treat as RED until answered) 🟢.** Only the management-fee rate is given. Its base, step-down, carry, hurdle, catch-up, servicing, and leverage costs are absent, so gross-to-net drag can't be known (§4). LP exposure: anywhere from ~200 to 500+ bps/yr of drag. → `Q-FEE-01`.

**YELLOW**

- **`CREDIT-02` — Sector concentration in the loan book 🟢.** ~60% in a single, unnamed sector. LP exposure: correlated defaults that diversification is supposed to dampen, so one sector's downturn drives the whole fund outcome. → `Q-RISK-05` (sector breakdown is `CREDIT-02`'s own response question; asked alongside under Q-RISK-05 / diligence).
- **`GEN-17` — Essential category-specific disclosures absent 🟢.** `01` private-credit essentials missing: loan count, average loan size, historical default rate, recovery rate (through-cycle), precise lien position, and the name of the concentrated sector. Per `03`/`04`, an undisclosed default or recovery history on a private-credit fund is `GEN-17` (not `HML-03`/`HML-04`). → `Q-RISK-05`.
- **`GEN-11` — Cash-flow timing / J-curve not disclosed 🟢.** An IRR with no distribution schedule, so you can't tell whether income distributes quarterly or is reinvested and back-loaded. → `Q-DIST-01`.
- **`GEN-13` — No sensitivity or downside case 🟢.** A single-point 12% on a levered, concentrated book. §2 shows how wide the real range is. → `Q-DS-03`.

**Cluster:** `CREDIT-01` + `CREDIT-02` is the core of this screen. Concentration makes defaults correlated and leverage multiplies them, so together they are a sharper exposure than either alone. Treat the pair as a RED cluster. Add `GEN-13` (no downside case) and the fund has given you no view of the scenario that matters.

**Probed, not fired** (no fact to fire on; routed to must-asks):

- `GEN-09`: the fund's leverage facility is debt with no stated maturity, and the fund term isn't stated either → `Q-RISK-01`.
- `GEN-14` / `GEN-05`: no track record was presented at all, realized or otherwise → `Q-GP-02`, §7.
- `GEN-01`: GP co-invest not stated → `Q-GP-01`.
- `GEN-02`: background not yet checked → `Q-GP-03`.

**Not applicable:** `GEN-08` / `EQUITY-06` (credit income, not an exit-cap bet), `EQUITY-` and `PREF-` families, and `HML-` flags (hard-money only per `03`; that includes `HML-05`, so the missing step-down is captured under `GEN-16`).

---

## 6. Missing Disclosures

Against `01` (private-credit essentials) and `02` (private-credit fee inventory):

1. **Loan count and average loan size**: diversification can't be judged beyond the sector figure (`01`).
2. **The concentrated sector's name**, and the full sector breakdown (`01`).
3. **Leverage basis and facility terms**: whether 2.5x is debt-to-equity or assets-to-equity; facility cost, fixed or floating, maturity, mark-to-market or margin-call provisions, covenants (`01`, `02`).
4. **Levered vs unlevered IRR**: whether the 12% is levered, and the unlevered figure (`02` fund-level leverage row).
5. **Historical default and recovery rates**, preferably through 2020 and 2022–23 (`01`).
6. **Precise seniority**: first-lien, unitranche, or other within "senior secured" (`01`).
7. **Full fee stack**: management fee base and step-down, carry, hurdle type (hard vs soft) and catch-up, servicing, admin/IR, leverage costs (`02`).
8. **Fund term / hold and distribution schedule** (`01`: 3–7 yrs with distribution schedule).
9. **Nature of the 12%**: target, projection, or realized; net of what, exactly.
10. **GP identity, track record (realized, net-to-LP), and co-invest.**
11. **Liquidity / redemption terms** for an LP who needs out early.

Inputs I had to assume (and so are gaps here): hold period (3/5/7 yr runs), default rates and LGD in the §2 scenarios, and the carry/hurdle/servicing/admin figures in the §4 illustrative stack.

---

## 7. GP Alignment

- **Co-investment:** not stated. Unverified 🔴 → `Q-GP-01`.
- **Track record:** none presented. There is no realized, net-to-LP history on the page. The "12% net IRR quoted" can't be told apart from a marketing target 🔴. Per the skill's rule, unrealized or absent history is *no* track record. Verify with `Q-GP-02`; a marks-only answer fires `GEN-14`, and a project/GP-level answer fires `GEN-05`.
- **Fee alignment:** a 2% management fee at the ceiling of the `02` range, with no step-down disclosed, pays the GP on assets regardless of credit outcomes 🟡. If the fee is on gross assets, the GP is also paid more for adding leverage, which misaligns the leverage decision itself 🟡. Carry structure (hurdle, catch-up, high-water mark) is unknown.
- **Affiliate arrangements:** not stated (servicing, origination, or leverage-arranging affiliates) → `Q-FEE-02`.
- **Regulatory background:** unchecked → `Q-GP-03`.

All alignment points are **unverified as stated**.

---

## 8. Questions for the GP

**Must-ask**

| # | ID | Question | Bad-answer signal (the specific dodge) | Fired flag |
|---|---|---|---|---|
| 1 | `Q-RISK-06` | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" Also ask: is 2.5x debt-to-equity or assets-to-equity? | Won't disclose the ratio basis; presents the levered 12% as if unlevered; "leverage is conservative" with no number. | `CREDIT-01` |
| 2 | `Q-DS-02` | "Strip out leverage, so what is the unlevered, after-loss yield on the loan book?" | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the fund works." | `GEN-07` (via `CREDIT-01`) |
| 3 | `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Also ask: what is the sector breakdown, which sector is the 60%, and what is your loan count and average loan size? | Default rate without recovery (or vice versa); "we've never had a loss"; silence on 2022–23; won't name the sector. | `GEN-17`, `CREDIT-02` |
| 4 | `Q-RISK-01` | "When does the fund's leverage facility mature relative to the fund term, and what's the refinance or extension plan?" Also ask: is the facility mark-to-market with margin calls? Fixed or floating? | Facility matures inside the fund life; "we'll roll it" with no terms; no plan if lenders pull back; can't describe margin-call triggers. | `GEN-09` (probed) |
| 5 | `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Cover the management fee base and step-down, carry, hurdle (hard or soft), catch-up, servicing, admin, and leverage costs. | "Standard market fees"; partial list; "the PPM has it" without producing it; fee base left vague. | `GEN-16` |
| 6 | `Q-DS-03` | "What is the return under a bear case: a downturn in your largest sector, higher defaults, a tighter facility?" | Single-point 12% with no downside; "we underwrite conservatively" with nothing to show; the bear case is still ~12%. | `GEN-13` |
| 7 | `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We distribute when the fund supports it" with no schedule; income reinvested with no stated policy; silence. | `GEN-11` |
| 8 | `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited funds or loans only?" | Only project-level or GP-level IRR; "most loans are still performing"; can't separate realized from marked. | `GEN-14`, `GEN-05` (probed) |
| 9 | `Q-GP-01` | "How much of your own capital is in this fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. | `GEN-01` (probed) |
| 10 | `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed. | `GEN-02` (probed) |
| 11 | `Q-FEE-02` | "Which service providers are GP-affiliated (servicing, origination, leverage arranging), what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. | `GEN-06` (probed) |
| 12 | `Q-LIQ-01` | "What are my options if I need to exit before the fund term ends?" | "A secondary market may develop"; "we'll try to accommodate"; lock-up undisclosed. An honest "there is none" is a *good* answer. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-GP-04` | "How have your headcount and credit-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named credit/workout lead. |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically met the filing deadline?" | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist

- [ ] **PPM / LPA / side letters**: fee base, step-down, carry, hurdle, catch-up, high-water mark, leverage limits, redemption terms.
- [ ] **Leverage facility agreement**: lender, cost, maturity, advance rates, mark-to-market and margin-call triggers, covenants, recourse to fund.
- [ ] **Loan tape**: loan count, sizes, lien position, sector and borrower concentration, coupon, maturity, non-accruals, amendments/PIK toggles.
- [ ] **Default and recovery history**: realized, through 2020 and 2022–23, with workout timelines.
- [ ] **Audited financials and valuation policy**: who marks the loans, how often, third-party valuation agent (smoothed marks caveat, `05`).
- [ ] **Realized track record**: net-to-LP returns on prior funds, independently verified (auditor or fund administrator).
- [ ] **Background / regulatory checks**: SEC Form ADV (fees disclosed in Part 2), FINRA BrokerCheck, state actions, litigation search on principals.
- [ ] **Sector analysis** of the concentrated 60%: cyclicality, current credit conditions, the GP's specific underwriting experience in that sector.
- [ ] **Fund administrator / custodian**: independent third party confirmed.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The return clears its benchmark comfortably: ≈717 bps over HYG and ≈713 bps over the 2yr Treasury, above the 300–600 bps illiquidity hurdle for any 3–7 yr lock-up 🟢. Senior secured, credit-income returns are not an exit bet. But the 12% sits at the ceiling of the private-credit range *because of* stated ~2.5x fund leverage (`CREDIT-01`, RED), on a book with ~60% in one sector (`CREDIT-02`). That pairing is a RED cluster: correlated losses, multiplied 2.5–3.5x at the equity level. The RED is in `03`'s private-credit section, not GP-behavior or Structural, and it's resolvable with facts the GP should have. A levered senior-credit fund is a legitimate product *if* the unlevered book stands on its own and the facility can't force sales in a downturn. The core structural facts (leverage, seniority, concentration, fee rate) are disclosed, so this is a merits verdict, not an insufficient-disclosure pass. The remaining gaps become conditions.

**Biggest swing factor:** credit losses in the concentrated sector, run through 2.5x leverage. A 7% loss on the loan book costs LPs ~18–25% of equity, and a forced deleveraging under a mark-to-market facility would lock that loss in.

**Conditions (all must clear before committing):**

1. **Leverage:** the GP states the basis of the 2.5x and an **unlevered, after-loss book yield** that stands on its own within or near `01`'s 8–12% band. The facility is **term-matched to the fund life and not subject to margin calls** that could force sales in a sector downturn.
2. **Credit history:** realized **default and recovery rates through 2020 and 2022–23**, with recoveries in or above `01`'s ~60–80% range, plus loan count, average loan size, and the sector named.
3. **Fees:** the full schedule shows the 2% is on **committed or invested capital, not gross assets**, with a step-down after the investment period, and carry within `02` norms (≤20% over a ≥5% hurdle, preferably a hard hurdle).
4. **Track record and alignment:** realized, net-to-LP history on prior funds, and meaningful cash co-invest on LP terms.

**What would flip it to Pass:** the 12% only works levered (the unlevered yield is thin), the facility is mark-to-market, the 2% is on gross assets, or there's no realized default and recovery history.

**Who it suits:** an LP who wants levered senior-credit income, accepts a concentrated sector bet, can lock up capital for the fund term, and sizes this as a satellite position rather than a core fixed-income allocation. **It doesn't suit** an LP looking for bond-like stability: smoothed marks will make it *look* stable until the concentrated sector breaks.
