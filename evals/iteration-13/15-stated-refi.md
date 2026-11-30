# Eval fixture 15
*Iteration-13 run 1, 2026-11-13, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pursue with conditions.** This is a financing story, not an asset story. The deal carries four RED findings: exit-cap compression baked into the headline (EQUITY-06), returns that lean on capital events (GEN-08), a refi-dependent return of capital (EQUITY-07), and an unverified 30% track record (GEN-05). The fees and waterfall are market-standard. Diligence should continue only if the GP can show the deal clears the 8% pref at a flat exit cap with no year-2 refi.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovation plus rent increases) | 🟢 |
| Deal type | Equity syndication, single asset | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt". Metro and submarket not stated | 🟢 / gap |
| Units | 280 | 🟢 |
| Equity raise | $50M (≈$178.6k of LP equity per unit) | 🟢 |
| Purchase price / basis per unit | Not stated | — |
| Renovation budget / targeted rent premium | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. Gross or net-to-LP not stated | 🟢 / gap |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, clawback, and whether the pref is cumulative or compounding are not stated | 🟢 / gap |
| Going-in / exit cap | 5.5% / 5.0% | 🟢 |
| Debt | Floating-rate bridge. LTV, spread, maturity, extensions, and rate cap not stated | 🟢 / gap |
| Business-plan financing event | Refinance into agency debt at stabilization in year 2, returning 40% of equity | 🟢 |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. The base for each fee is not stated | 🟢 / gap |
| GP co-invest | Not stated | — |
| Track record | "30% IRR track record across prior deals." Basis, realized vs unrealized, and deal count not stated | 🟢 (claim) / 🔴 (unverified) |

---

## 2. Return Stress-Test

**Swing assumptions** (in order of impact): (1) the exit cap, (2) whether the year-2 agency refi happens on the assumed terms, (3) the post-renovation rent premium and rent growth.

**The headline numbers don't reconcile** 🟡. A 2.0x multiple over 5 years with no interim cash is a 14.9% IRR. If 0.4x comes back in year 2 and the remaining 1.6x arrives at year 5, the IRR is 17.6%, and that is the most back-loaded schedule a 2.0x deal with a 40% year-2 return can have. Any operating cash flow in between pushes the IRR higher (≈19% at 5% annual cash yield). A quoted 16% therefore sits below the minimum IRR the stated plan implies. Either the IRR and the multiple are on different bases (one gross, one net), or the 40% refi return isn't in the base case, or the hold runs past 5 years. The GP needs to provide the distribution schedule (GEN-11, Q-DIST-01) before anyone compares these numbers.

**The quoted IRR's basis is unstated.** The skepticism contract treats it as not yet net-to-LP. The fee model (§4) brackets it:

| Case | What has to happen | Net-to-LP IRR | vs VNQ (4.92% 10yr) | 5-yr illiquidity hurdle (~300–400 bps) |
|---|---|---|---|---|
| **Bull**: the sponsor case is already net | Exit at 5.0%, refi at year 2 as planned, rents hit pro forma | 16.0% 🔴 (basis unverified) | +1,108 bps | Clears comfortably |
| **Base**: 16% is gross deal IRR | Same plan, with the disclosed fees and 20% promote deducted | 11.4–12.3% 🟡 (464 bps drag with a 100% catch-up, 369 bps with none) | +644 to +739 bps | Clears comfortably |
| **Bear**: flat exit cap at 5.5%, no year-2 refi, flat rents | Cap compression reverses, the bridge is held or extended, the rent premium stalls | Not computable from this disclosure. Leverage, NOI, and debt terms are undisclosed. Direction: toward or below the 8% pref 🔴 | At 8% net: +308 bps | Thin, at the bottom of the band |

What drives the bear case, using stated figures only:
- **Exit cap.** Exiting at the 5.5% going-in cap instead of 5.0% cuts the underwritten sale value by **9.1%** (🟢 arithmetic). At the equity line that loss is multiplied by 1 ÷ (1 − exit LTV): roughly 2x at 50% LTV and 3x at 67%. Exit leverage is not disclosed (🔴), so the equity-level hit can't be pinned down. It is several times the asset-level 9.1%.
- **Refi.** On the same 2.0x multiple, returning 0.4x at year 2 adds ≈**270 bps** of IRR over a bullet exit (17.6% vs 14.9%; 🟢 arithmetic). That gain comes from distribution timing funded by new debt, not from extra profit. If the refi doesn't happen, the IRR loses that boost even when the property performs.
- **Rate floor.** The 10-yr Treasury is 5.18% (`05`, 2026-09-24 snapshot) and the going-in cap is 5.5%. The asset's unlevered in-place yield is only ~32 bps above the risk-free rate 🟢. Agency coupons price as a spread over Treasuries, so the year-2 refi coupon will likely sit at or above the cap rate 🟡. That means negative leverage, and loan proceeds sized on DSCR may fall short of the amount needed to return 40% of equity.

**Benchmark read** (`scripts/benchmark_comparator.py`, multifamily-value-add, 5-yr lock-up). Even the base case clears VNQ by ≈640–740 bps and the 10-yr Treasury by ≈620–710 bps against a ~300–400 bps hurdle 🟢. The premium is real if the plan is delivered. Two caveats:
- **Category realized range.** Value-add multifamily has realized **12–15% net** blended (`01`). The base-case net of 11.4–12.3% sits at or below the bottom of that range, so this deal's own model, after fees, lands at a median outcome, not a top-quartile one. Clearing the hurdle is *necessary, not sufficient*: private-RE dispersion is wide (`05` / Preqin, opportunistic IQR ~13 pts).
- **Equity anchor.** The bull case (16% net) barely beats SPY's 15.39% trailing 10-yr (`05`) on a single, illiquid, levered asset. SPY's decade was exceptional and isn't a forward promise. Still, the deal needs a diversification rationale, not just a return one.

---

## 3. Where LP Returns Come From

**Verdict on return source: >60% of the profit comes from leverage and capital events (exit plus refi), not from operating cash flow. GEN-07, GEN-08, and EQUITY-06 fire together, which makes this a financing story** 🟡.

| Source | Evidence | Tag |
|---|---|---|
| **In-place cash flow** | The going-in cap of 5.5% is the unlevered in-place yield, close to the NCREIF NPI unlevered baseline (5.00% trailing four quarters; residential 5.3% in 2025, almost all income; `05`). Value-add cash-on-cash norms are 5–8% *after stabilization* (`01`). Years 1–2 are renovation years, and floating bridge debt priced above a 5.5% asset yield squeezes cash flow further (negative leverage 🟡). | 🟢 / 🟡 |
| **Leverage / refi** | 40% of equity comes back in year 2 from new agency debt. That is borrowed money, not earnings. It adds ≈270 bps of IRR with no added profit (§2). Post-refi debt service rises, which lowers the cash flow left for years 3–5. | 🟢 |
| **Exit / cap compression** | Exiting at 5.0% vs 5.5% going-in is a **+10% asset-value uplift from the cap assumption alone** (5.5 ÷ 5.0), before any rent growth. Leverage amplifies it at the equity line. | 🟢 |

**Share of return from exit and refi** 🟡. The 2.0x multiple means $1.00 of profit per $1.00 invested. Assume cash flow runs at the *top* of the post-stabilization norm (8%) for all five years, which is generous because it ignores the renovation years. Cumulative cash flow is then ≤0.40x, so **≥60% of the profit comes from capital events**. At the 6.5% midpoint the share is ≈68%. That crosses the GEN-08 threshold even on generous inputs.

**Unlevered overlay** (`05`). The unlevered baseline for this asset is ~5–5.5%. A 16% levered IRR means **~10.5–11 points come from leverage, rent growth, and cap compression**, and this deal adds a refi on top. That isn't disqualifying by itself, because leverage is how RE equity works. But the LP is mainly making a *financing bet* (rate path, refi availability, exit-cap market). The *asset bet* (renovation-driven rent premium) is the smaller share of the return.

---

## 4. Fee Stack Summary

**Total gross-to-net drag: ≈369 bps/yr on disclosed terms**. This is a floor. It rises to **≈464 bps/yr** if the waterfall carries a 100% GP catch-up (not disclosed) 🟡. Source: `scripts/fee_drag_calculator.py`, 16% gross, 5-yr hold. Undisclosed fees were passed as 0 and no ASSUMED defaults were used.

| Fee | Stated | `02` market range | Read | Drag (bps/yr) |
|---|---|---|---|---|
| Acquisition | 2%, base not stated | 1–2% of equity, or 0.5–1.5% of purchase price | Top of range if on equity (≈$1.0M). If on purchase price, it is above the typical range but at the >2% aggressive line, not over it | 40 (one-time ÷ 5 yrs) |
| Asset management | 1.5% annual, base not stated | 1–2% of equity, annual | In range. **Basis risk:** if charged on equity *raised* ($50M, ≈$750k/yr) and not stepped down after the year-2 return of 40%, the effective rate on remaining capital is **2.5%**, right at the `02` aggressive threshold (>2.5%) | 150 |
| Disposition | 1%, base not stated | 0.5–1% of sale price | Top of range. On a levered asset, 1% of *sale price* is a multiple of 1% of equity, so the model's 20 bps understates it by sale price ÷ equity (🔴, leverage undisclosed). Check that it doesn't double-charge alongside the broker commission | 20 |
| Promote | 20% over 8% pref, American | 15–30% over 6–10% pref | In range. Not "high" by the `02` threshold (>30%) | 159 (no catch-up) to 254 (100% catch-up) |
| Loan placement (bridge) | **Not disclosed** | 0.5–1.5% of loan | Gap. Debt-financed deals usually carry one | 0 passed |
| Refinance fee (agency refi) | **Not disclosed** | 0.5–1% of new loan | Gap. The business plan *requires* a refi, so this fee is likely | 0 passed |
| Admin / IR / K-1 | **Not disclosed** | 0.1–0.5% of equity, or $1–3k/LP | Gap | 0 passed |
| Affiliate property management / construction management | **Not disclosed** | 3–5% of hard costs (construction management) | Gap. Value-add renovation programs commonly carry a construction-management fee | 0 passed |

Breakdown at no catch-up: recurring 150 + one-time 60 + promote 159 = **369 bps**. Net ≈12.31%; the LP keeps 87.3% of profit. With a 100% catch-up the GP takes exactly 20% of total profit and net is ≈11.36%.

**Model limits, all of which make the true drag higher:**
- The model treats every percentage as a share of equity; acquisition and disposition on price bases would be larger.
- The calculator models a single bullet exit, while this deal distributes a large refi in year 2. The promote paid on that distribution depends on waterfall terms not yet disclosed (§7).
- Four likely fee lines are undisclosed. Each one, once disclosed, adds to the 369 bps.

---

## 5. Red Flags

### RED

- **EQUITY-06: Exit cap below going-in** 🟢. 5.0% exit vs 5.5% going-in builds a 10% asset-value uplift into the headline before any operating gain. The 10-yr Treasury is 5.18% and the going-in cap is 5.5%, so the exit assumes cap rates compress in a rate environment that gives no support for compression. **LP exposure:** the headline IRR depends on a market call the sponsor doesn't control.
- **GEN-07: Financing story disguised as an asset story** 🟡. The return rests on bridge leverage, a year-2 refi, and cap compression. The unlevered baseline is ~5–5.5% (`05` NPI; going-in cap). **LP exposure:** if rates stay elevated or credit tightens, the return falls apart even if the renovations succeed.
- **GEN-08: Exit-dependent IRR (>60% from capital events)** 🟡. ≥60% of the 1.0x profit comes from refi plus sale even if cash flow runs at the top of the `01` norm all five years (§3). **LP exposure:** the LP holds a future-sale bet, not an income stream.
- **EQUITY-07: Refi-dependent business plan** (YELLOW–RED, treated as RED until answered) 🟢. Getting 40% of capital back in year 2 requires an agency refi. Agency proceeds are DSCR-sized, and with the coupon likely at or above a 5.5% cap (🟡), proceeds may fall short of the target. The 2022–24 pattern was a frozen refi market, a bridge loan nearing maturity, and the sponsor forced to sell, extend at punitive cost, or call capital. **LP exposure:** the return of capital slips, and the ≈270 bps timing boost to the IRR disappears.
- **GEN-05: GP-IRR vs LP-IRR divergence** 🟡. The "30% IRR track record across prior deals" doesn't state whether it is net-to-LP or project-level, realized or marked, or how many deals it covers. A 30% figure sits about twice the `01` realized value-add range (12–15% net). That gap fits project-level gross IRR, or marks from a cap-rate trough, much better than realized net-to-LP results. **LP exposure:** the main credibility claim is unverified. GEN-14 (unrealized-only record) is cited parenthetically: it fires if any of the prior deals are still held. With GEN-05, that pairing would be a RED cluster carrying no validated LP-outcome data.

**Cluster:** GEN-07 + GEN-08 + EQUITY-06, with EQUITY-07 on top, is the full **financing-story** pattern in `03`.

### YELLOW–RED

- **GEN-15: Missing financials** 🟢. No rent roll, T-12, or complete debt terms were provided. The NOI that the 5.5% and 5.0% caps apply to can't be checked. Treated as RED until the documents arrive; this is a condition for continuing, not grounds to pass.
- **GEN-16: Fee / waterfall disclosure incomplete** 🟢. Headline fees are given, but fee bases, catch-up, clawback, loan-placement, refinance, admin, and affiliate fees are not. At the low end of severity because the core fees are stated. Full drag can't be computed until these arrive (§4).

### YELLOW

- **GEN-11: Distribution schedule not disclosed** 🟢. An IRR is quoted with no cash-flow schedule, and the stated IRR, multiple, and refi return don't reconcile (§2).
- **GEN-13: No sensitivity or downside case shared** 🟡. A single-point pro forma on a deal whose two biggest swings (exit cap, refi) are both financing variables.
- **GEN-17: Category-essential disclosures absent** 🟢. `01` lists the essentials for value-add multifamily: exit-cap sensitivity, debt structure and maturity, refi assumptions, and a track record on prior *multifamily exits*. All are missing (§6).

### Probed, not fired (unresolved, routed to §8 questions)

- **GEN-10: Rate-cap expiry.** Floating bridge debt is stated; whether a cap exists, and when it expires, is not. Can't tell from this. Under the 2022–24 pattern a cap that expires before the refi or maturity is RED. → Q-RISK-02.
- **GEN-09: Debt maturity inside the hold.** A 5-yr hold is stated and the bridge maturity is not. A bridge loan's typical term is not this loan's maturity. → Q-RISK-01.
- **EQUITY-01 / EQUITY-02: Deal-by-deal waterfall and clawback.** The 20% promote is in range, so EQUITY-01 doesn't fire as RED. The specific risk here is the *interim capital event*. If the American waterfall runs the year-2 refi distribution through the pref and the 80/20 split before LP capital is fully returned, the GP collects promote on borrowed money. If the exit then disappoints, the GP keeps it unless a clawback exists, and clawback status is not disclosed. → Q-FEE-03.
- **EQUITY-03: Catch-up rate.** Not disclosed. It accounts for a 95 bps swing in drag (§4). → Q-FEE-03.
- **EQUITY-05: Whether the pref is cumulative or compounding.** Not disclosed. Renovation-year cash flow is thin, so unpaid pref in years 1–2 is likely. Whether it carries forward matters. → Q-FEE-04.
- **GEN-01: GP co-invest.** Not disclosed. → Q-GP-01.
- **GEN-02: Regulatory / litigation history.** Not disclosed. → Q-GP-03.
- **GEN-06: Affiliate fee stacking.** Property and construction management providers not disclosed. → Q-FEE-02.
- **GEN-18: Rent-growth assumption.** "Sun Belt" with no submarket and no stated rent-growth or premium figure. The submarket supply pipeline is what determines whether the rent increases happen. → Q-MKT-01.

**Not applicable:** EQUITY-04 (an 8% pref is ≥6%), GEN-12 (no financials of any length were provided, which falls under GEN-15), GEN-19 (not office), and the PREF-, HML-, and CREDIT- flags (wrong deal type).

No embedded directives were found in the deal text.

---

## 6. Missing Disclosures

Against the `01` value-add multifamily essentials and the `02` equity fee inventory:

**Return story**
- Whether the 16% IRR and the 2.0x multiple are gross or net-to-LP
- Year-by-year distribution schedule
- Sensitivity at a flat (5.5%) and expanding exit cap
- Downside case with no refi

**Asset**
- Rent roll
- T-12 actuals
- Purchase price and basis per unit
- Renovation budget and targeted rent premium
- Submarket (not just "Sun Belt") and its supply pipeline

**Debt**
- Bridge LTV, spread, maturity, and extension options
- Rate cap strike, term, expiry, and replacement-cost escrow
- Agency refi sizing assumptions (rate, DSCR, LTV) that produce the 40% return of equity

**Fees and waterfall**
- Basis for each fee (equity vs price; equity raised vs unreturned capital for the asset management fee, especially after the year-2 return)
- Loan placement, refinance, admin/K-1, and construction-management fees
- Catch-up rate
- Clawback
- Whether the pref is cumulative or compounding
- How the refi distribution moves through the waterfall

**GP**
- Sponsor identity
- GP co-invest (cash, pari-passu?)
- Realized net-to-LP track record on *prior multifamily exits*
- Regulatory and litigation history
- Affiliated service providers

**LP terms**
- Minimum investment
- Capital-call provisions
- Secondary-liquidity options

---

## 7. GP Alignment

- **Co-invest:** Not stated. **Unverified.** No evidence the GP has cash at risk on LP terms. Until disclosed, alignment comes only from the promote, and the GP collects 150 bps/yr of asset management fees plus acquisition and disposition fees whatever the LP outcome.
- **Track record:** "30% IRR across prior deals" is **unverified** 🔴. With no basis stated (net/gross, realized/marked, project/LP level, number of deals, vintages), it counts as no track record for screening purposes (GEN-05; GEN-14 if any prior deals are unrealized). At about twice the realized category range, it is far more likely a project-level gross figure or a 2021-trough mark than a net-to-LP realized result 🟡. Realized multifamily *exits* are the specific record `01` requires.
- **Waterfall alignment:** 8% pref and 20% promote are market (`02`) 🟢. Alignment depends on three undisclosed terms. First, the catch-up rate: a 100% catch-up moves the GP from ≈12.7% to 20% of total profit. Second, whether the year-2 refi distribution pays promote before LP capital is fully returned. Third, whether a clawback exists if it does. A single-asset American waterfall without clawback, paying promote on a debt-funded refi distribution, lets the GP lock in economics before the exit risk resolves.
- **Fee alignment:** If the asset management fee is charged on equity raised rather than unreturned capital, the GP's fee income holds steady after LPs get 40% back, so the effective rate on the remaining capital rises to 2.5%. Affiliate property and construction management are undisclosed (GEN-06).

---

## 8. Questions for the GP

### Must-ask

| ID | Question | Why (flag) | Bad-answer signal |
|---|---|---|---|
| Q-DS-01 | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | GEN-08, EQUITY-06 | Can't or won't break the IRR down; pivots to "real estate always appreciates"; the IRR falls below the 8% pref at a flat 5.5% exit cap. |
| Q-EXIT-01 | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | EQUITY-06 | "Cap rates will compress" offered as the thesis (with a 5.18% 10-yr); the IRR breaks at 5.5%; no sensitivity provided. |
| Q-DS-02 | "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | GEN-07 | Treats the levered IRR as the only relevant figure; "leverage is just how the deal works"; no unlevered view exists. |
| Q-EXIT-02 | "Does the plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | EQUITY-07 | The 40% return of capital requires the refi at a lower rate; no fallback; "the agency market will be there." |
| Q-RISK-01 | "When does the bridge debt mature relative to the projected hold, and what's the refinance or extension plan?" | GEN-09 | Maturity falls inside the 5-yr hold with extensions that depend on tests the deal may fail; "we'll refinance" with no terms. |
| Q-RISK-02 | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | GEN-10 | The cap expires before the year-2 refi or before maturity; extension cost not modeled; "rates should be lower by then." |
| Q-DS-03 | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | GEN-13 | A single-point pro forma; "we underwrite conservatively" with nothing to show; the "bear case" still assumes the refi. |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | GEN-11 | "We'll distribute when the deal supports it"; can't reconcile the 16% IRR, the 2.0x multiple, and the 40% year-2 return on one schedule. |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | GEN-05, GEN-14 | Repeats the 30% figure; offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked results. |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | GEN-01 | "Our sweat equity is our investment"; co-invest delivered as a fee waiver or rolled acquisition fee, not cash; a token amount on better terms. |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | GEN-02 | "Nothing material"; blames the LP or the regulator; a background search turns up something they didn't mention. |
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" | GEN-16 | "Standard market fees"; fee bases left unstated; "the PPM has it" without producing it; refinance or construction-management fees appear only after commitment. |
| Q-FEE-03 | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Ask also: "What is the catch-up rate, and does the year-2 refi distribution pay promote before LP capital is fully returned?" | EQUITY-01, EQUITY-02, EQUITY-03 | No clawback; promote paid on refi proceeds; can't explain the catch-up; "you get paid when we get paid." |
| Q-FEE-04 | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | EQUITY-04, EQUITY-05 | Non-cumulative (renovation-year shortfalls are lost); a vague answer on whether unpaid pref carries forward. |
| Q-FEE-02 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | GEN-06 | "All arm's-length" without naming providers; affiliated property or construction management fees undisclosed. |
| Q-RISK-03 | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | GEN-12, GEN-15 | T-3 or T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | GEN-18 | Sun Belt metro-level optimism instead of submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | (LP liquidity) | "A secondary market may develop"; "we'll try to accommodate." An honest "there is none" is the *good* answer. |

### Nice-to-ask

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-GP-04 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" (GEN-04; a $50M single-asset raise is large, so escalate if AUM grew quickly) | AUM multiplied while the team stayed flat; no named asset manager. |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" (This becomes important if the refi fails and a capital call follows.) | "Calls as needed" with no notice period; punitive dilution buried in the documents. |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | A history of extensions; "as soon as we can." |

---

## 9. Diligence Checklist (third-party verification still needed)

- [ ] **PPM / operating agreement:** waterfall mechanics, including how the year-2 refi distribution is treated, the catch-up, the clawback, whether the pref is cumulative, and the basis and step-down of every fee
- [ ] **Sponsor background check:** SEC / FINRA / state regulatory search and litigation search on the GP entity and principals
- [ ] **Track-record verification:** for prior multifamily deals, realized distribution statements or K-1s from prior LPs; exit dates; net-to-LP IRR on realized deals only
- [ ] **Lender documents:** bridge loan term sheet or agreement (LTV, spread, maturity, extension tests, rate cap terms and escrow)
- [ ] **Agency refi sizing:** an indicative agency quote or sizing analysis at current rates that shows the 40% return of equity is achievable
- [ ] **Independent appraisal and cap-rate comps:** to test the 5.5% going-in and 5.0% exit assumptions against submarket trades
- [ ] **Rent comps:** submarket evidence for the post-renovation rent premium, plus the supply pipeline
- [ ] **Rent roll and T-12 tie-out:** check that the NOI behind the 5.5% going-in cap matches the actuals
- [ ] **Distribution model:** a year-by-year LP cash-flow schedule that reconciles the 16% IRR, the 2.0x multiple, and the 40% year-2 return
- [ ] **Lender / property condition reports:** for a 280-unit value-add asset, to check that the capital plan assumed in the return matches the asset's condition

---

## 10. Verdict

**Pursue with conditions**

*Screening output only, not investment advice.*

**Reasoning.** The structure is ordinary for the category. An 8% pref, a 20% promote, and fees of 2% / 1.5% / 1% all sit within `02` market ranges. The quoted 16% falls inside the value-add target band, and even the base-case net (≈11.4–12.3%) clears VNQ plus a 5-yr illiquidity hurdle comfortably. Nothing disclosed is disqualifying on its own, and enough is disclosed to underwrite the core return story, so this is a merits verdict rather than an insufficient-disclosure Pass.

The merits verdict is that **the return is a financing story** (GEN-07, GEN-08, EQUITY-06, EQUITY-07). It rests on:
- buying at a 5.5% cap that sits ~32 bps over a 5.18% 10-yr Treasury,
- financing with floating bridge debt,
- refinancing into agency debt in year 2 to return 40% of capital,
- selling at a 5.0% cap.

Each step is a bet on rates and credit markets rather than on the renovation. The headline numbers also don't reconcile with each other, and the 30% track-record claim is unverified and implausible as net-to-LP realized.

**Biggest swing factor:** the exit cap, closely followed by the year-2 refi. A flat 5.5% exit takes 9.1% off the underwritten sale value before leverage multiplies it at the equity line. A failed refi removes ≈270 bps of IRR from timing alone and leaves the deal on bridge debt with an unknown maturity and rate cap.

**Conditions (each is a gate; failing #1 or #2 → Pass):**
1. The GP shows the net-to-LP IRR at a **flat 5.5% exit cap with no year-2 refi** still clears the 8% pref (Q-DS-01, Q-EXIT-01, Q-DS-03, Q-EXIT-02).
2. The debt has a **refi-independent path**: bridge maturity plus extensions cover the 5-yr hold, and a rate cap runs to maturity or has a funded replacement escrow (Q-RISK-01, Q-RISK-02).
3. The track record is **restated as realized, net-to-LP IRR on exited multifamily deals** (Q-GP-02).
4. **GP cash co-invest on pari-passu terms** is disclosed (Q-GP-01), and the regulatory and litigation search comes back clean (Q-GP-03).
5. **Full waterfall and fee schedule**: fee bases, catch-up, clawback, refinance, placement and construction-management fees, and promote treatment of the refi distribution. The full gross-to-net drag must reconcile with a stated net-to-LP IRR (Q-FEE-01, Q-FEE-03, Q-FEE-04).
6. **Rent roll, T-12, and a distribution schedule** that reconciles the 16% / 2.0x / 40%-at-year-2 numbers (Q-RISK-03, Q-DIST-01).

**Who it suits:** an LP who knowingly wants a levered bet on rates and cap rates, sized as a small satellite position. They can hold well past 5 years if the refi or sale window closes, have no liquidity need from this capital (Q-LIQ-01), and can absorb a capital call. It does not suit an LP looking for income, early return of capital they can count on, or downside protection.

**What would have to be true for this to be a clean Pursue:** the deal clears its pref without cap compression or the refi, so the renovation premium is the return engine rather than a garnish on a financing trade. The sponsor's record, restated to realized net-to-LP, would have to show it has actually exited value-add multifamily at or near its underwriting.
