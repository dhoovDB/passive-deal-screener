# Eval fixture 01
*Iteration-13 run 1, 2026-11-13, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pursue with conditions.** This is a financing story as presented. The headline 16% / 2.0x rests on exit-cap compression (5.5% in, 5.0% out) and a back-loaded exit, all on floating-rate bridge debt with no disclosed rate cap. The deal earns further diligence only if the GP shows the LP still clears the 8% pref at a flat exit cap, the debt is hedged and matures past the hold, and the "30% IRR" record holds up restated as realized net-to-LP.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 (routes to `02` Equity + Waterfall, `03` GEN-/EQUITY-, `05` VNQ + NCREIF NPI overlay) |
| Sponsor | Not stated |
| Geography | "Sun Belt". Metro and submarket not stated |
| Units | 280 🟢 |
| Purchase price / basis per unit | Not stated |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 (inside the `01` value-add norm of 5–7 yrs) |
| Equity raise | $50M 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Basis (gross vs net-to-LP) not stated** |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up, cumulative/compounding: not stated |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. Loan amount / LTV, spread, maturity, extensions, rate cap: not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Fee bases (equity vs price) not stated |
| Track record | "30% IRR track record across prior deals" (sponsor claim, unverified 🔴) |
| GP co-invest | Not stated |
| Distribution schedule | Not stated |

---

## 2. Return Stress-Test

**Swing assumptions (in order of impact):** (1) exit cap rate, (2) rent premium on renovated units / NOI growth, (3) floating-rate debt cost, along with the rate cap and refi availability.

**What the sponsor's own numbers imply 🟡.** If distributions are level, a 16% IRR and a 2.0x multiple over 5 years only fit together at about **5.3% of equity per year in distributions** with **about 1.73x of equity coming back at the sale**. So about **73% of total profit arrives at exit**, and the exit check is about 82% of the present value of everything the LP receives. A value-add plan (renovation downtime, then rent lift) usually back-loads cash further, which makes this worse. (Arithmetic on the stated 16% / 2.0x pair. The actual distribution schedule was not disclosed.)

**The exit-cap swing 🟢.** At a 5.0% exit cap, the sale price is 10% above what the same NOI would fetch at the 5.5% going-in cap. If cap rates just stay flat, the sale price falls about 9.1% from the underwritten figure. At 6.0%, 50bps above going-in, it falls about 16.7%. Equity loses a multiple of that, because the debt comes off the top.

**Reference context 🟢.** The underwritten 5.0% exit cap sits **below the 10yr Treasury (5.18%, FRED 2026-09-24, per `05`)**, and the 5.5% going-in cap is only about 32bps above it. Floating bridge debt prices off short rates (3mo bill 4.24% per `05`) *before* the lender's undisclosed spread, so the spread between the going-in yield and the cost of debt is thin and may be negative. The NCREIF NPI shows institutional RE appreciation near zero (Q2 2026: 0.12% appreciation vs 1.17% income), which gives no market support for underwriting cap compression.

**Scenarios.** These are illustrative. They apply the sponsor's implied cash-flow shape and leave the promote unadjusted. **Leverage is not disclosed, so every outcome below assumes leverage 🔴** and is a must-ask, not a basis for the verdict.

| Scenario | Assumptions | Exit-debt / value 60% 🔴 | Exit-debt / value 70% 🔴 |
|---|---|---|---|
| **Bull = sponsor pro forma** | 5.0% exit cap, plan delivered | 16.0% IRR / 2.0x (sponsor) | 16.0% IRR / 2.0x (sponsor) |
| **Base = flat exit cap** | Exit cap = going-in 5.5%, plan NOI delivered | ≈10.8% IRR / 1.61x | ≈8.8% IRR / 1.47x |
| **Cap expansion** | Exit 6.0%, plan NOI delivered | ≈5.5% IRR / 1.28x | ≈0.8% IRR / 1.04x |
| **Bear** | Exit 6.0%, NOI 10% below plan (rent premium miss), distributions halved (rate cost / cap expiry) | ≈−5% IRR / 0.78x (capital loss) | ≈−17.5% IRR / 0.42x (majority of capital lost) |

Read: the pro forma has no margin for the single largest swing in value-add multifamily (`01`: "exit cap rate (the single biggest swing in most pro formas)"). Even a flat cap takes about 500–700bps off the headline. At realistic bridge leverage, the bear case puts LP principal at risk.

**Net-to-LP vs public comparator** (`scripts/benchmark_comparator.py`, `multifamily-value-add`, 5-yr lock-up, hurdle ≈300–400bps over VNQ 4.92%):

| LP net IRR case | Premium over VNQ | Comparator read | Over 10yr Treasury (5.18%) |
|---|---|---|---|
| 16.0% (only if the headline is already net 🔴) | ≈1108bps | Clears comfortably | ≈1082bps |
| 11.36% (headline treated as gross, after fees + promote, see §4) | ≈644bps | Clears comfortably | ≈618bps |
| 8.8% (flat exit cap, 70% exit leverage, illustrative 🔴) | ≈388bps | Clears (thin), lower half of the hurdle band | ≈362bps |
| 5.5% (6.0% exit, 60% exit leverage, illustrative 🔴) | ≈58bps | Thin / fails, below the illiquidity hurdle | ≈32bps |

The deal clears the lock-up only if the cap does not expand. **The basis matters too:** if the 16% is already net to LP, the property has to produce about **21–21.5% gross** to deliver it after this fee stack (calculator, 100% catch-up assumed). That is at or above the `01` *development* target band (18–22%), not value-add. The `01` value-add net range is 12–18% target and 12–15% realized, and the Preqin value-added median net IRR is 12.4% with a 12.2-point interquartile range (`05` / Preqin note). A 16% net claim sits toward the upper end of the marketing range in a strategy where dispersion is wide.

---

## 3. Where LP Returns Come From

| Source | Read | Confidence |
|---|---|---|
| In-place cash flow | About 5.3%/yr of equity implied, roughly 27% of profit. Likely lower in renovation years on floating debt | 🟡 |
| Exit / terminal value | About 73% of profit (1.73x of equity returned at sale) | 🟡 |
| Cap-rate compression | Built in: 5.5% → 5.0% adds about 10% to the sale price | 🟢 |
| Leverage | Undisclosed. Unlevered RE (NCREIF NPI, trailing 4Q 5.00%, residential 2025 5.3%) vs the 16% levered headline means about 11 points come from leverage plus assumed appreciation, not in-place operations | 🟢 overlay / 🔴 exact split |

**Flag: >60% exit-dependent (`GEN-08`) on an exit cap below going-in (`EQUITY-06`), with a leverage and cap-compression return (`GEN-07`).** All three in the financing-story family fire together. Per `03`, the deal should be named a financing story: the return is mostly a bet on rate path, debt availability and buyer pricing in year 5, not on in-place income. The renovation premium is a real operating lever. The pro forma just doesn't show how much of the 16% it carries on its own (Q-DS-02).

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2% (basis not stated) 🟢 | 1–2% of equity, or 0.5–1.5% of price; aggressive >2.5% equity / >2% price | In range **if on equity** (~$1.0M). If on purchase price, it is above the normal price range and at the aggressive edge 🔴 |
| Asset management | 1.5% annual (basis not stated) 🟢 | 1–2% of equity raised, annual | In range. On $50M equity, about $750K/yr, about **$3.75M over the hold**, paid regardless of outcome |
| Disposition | 1% (basis not stated) 🟢 | 0.5–1% of sale price; aggressive >1.5% | At the top of range. Verify it doesn't stack with the broker commission |
| Promote | 20% over 8% pref 🟢 | 15–30% over 6–10% pref | In range |
| Catch-up | Not stated | 50 / 80 / 100% common | Not stated. Worth about 95bps/yr of LP IRR in this deal (see below) |
| Loan placement (bridge) | Not stated | 0.5–1.5% of loan | Not disclosed. Passed as 0 |
| Refinance fee | Not stated | 0.5–1% of new loan | Not disclosed. Passed as 0 |
| Construction management (renovation) | Not stated | 3–5% of hard costs (heavy value-add) | Not disclosed, though the business plan is a renovation program. Passed as 0 |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity or $1–3K/LP | Not disclosed. Passed as 0 |
| Affiliate property management | Not stated | — | Not disclosed (`GEN-06` probe) |

**Gross-to-net drag (`scripts/fee_drag_calculator.py`; 16% treated as gross, 5-yr hold, disclosed fees, undisclosed fees passed as 0):**

- **Total drag ≈ 464 bps/yr → net LP IRR ≈ 11.4%** (recurring 150 + one-time 60 + promote 254). The 100% catch-up is an **ASSUMED** input, not a disclosed term.
- With no catch-up: 369 bps/yr → ≈12.3% net.
- If acquisition is on purchase price and disposition on sale price (illustratively about 5% and 3% of equity 🔴): 564 bps/yr → ≈10.4% net.

**Finding:** the drag can't be pinned down from this disclosure. The catch-up, the fee bases, and every financing, renovation and affiliate fee are missing, and each missing line can only push the drag above 464bps, not below. Undisclosed fees are still paid.

---

## 5. Red Flags

**RED**

- **EQUITY-06: Exit cap below going-in** 🟢. A 5.0% exit vs a 5.5% entry bakes about 10% of unearned price lift into the IRR. The exit cap is also below the 10yr Treasury yield. LP exposure: a flat cap costs about 500–700bps of IRR (§2). → Q-EXIT-01
- **GEN-08: Exit-dependent IRR (>60% from terminal value)** 🟡. The sponsor's own 16% / 2.0x pair implies about 73% of profit at sale. LP exposure: the return is a single year-5 sale bet, not income. → Q-DS-01
- **GEN-07: Financing story disguised as an asset story** 🟡. Cap compression plus floating bridge leverage vs a ~5% unlevered NPI baseline. LP exposure: the return collapses if rates stay high or credit tightens at exit. Exact leverage share is unconfirmed. → Q-DS-02
- **GEN-14: No realized exits cited** 🟢. "30% IRR track record across prior deals" names no exited deals and no realized-vs-marked split. LP exposure: there is no validated evidence the GP has exited and returned capital. → Q-GP-02
- **GEN-05: GP-IRR vs LP-IRR divergence** 🟡. A 30% "track record" IRR is about twice the top of the `01` value-add target range and far above the realized 12–15% norm, consistent with project-level or gross IRR rather than net-to-LP. Treat as RED until restated. LP exposure: the headline overstates what LPs actually kept. → Q-GP-02

*Cluster 1: financing story.* EQUITY-06 + GEN-08 + GEN-07 all fire, the named `03` family pattern. Floating-rate bridge debt with no disclosed hedge (GEN-10 probe) is the mechanism that would turn it into a loss.
*Cluster 2: unvalidated record.* GEN-14 + GEN-05 together: per `03`, "a RED cluster, not two separate YELLOWs." The 30% figure gives no validated LP-outcome information.

**YELLOW–RED**

- **GEN-15: Missing financials** 🟢. No rent roll, no T-12 (so GEN-12 can't be tested), no full debt terms. LP exposure: the in-place NOI the renovation thesis starts from is unverified. → Q-RISK-03
- **GEN-16: Partial fee / waterfall disclosure** 🟢. The headline fees are given. Catch-up, fee bases, financing, construction-management, admin and affiliate fees are not. LP exposure: drag is at least 464bps/yr with no ceiling known (§4). → Q-FEE-01

**YELLOW**

- **GEN-11: IRR with no distribution schedule** 🟢. The J-curve is hidden, and the implied shape is back-loaded (§2). LP exposure: capital may come back only at sale. → Q-DIST-01
- **GEN-13: No sensitivity or downside case** 🟢. Single-point pro forma, with no IRR at a flat or higher exit cap. → Q-DS-03
- **GEN-17: Essential value-add multifamily disclosures absent** 🟢. See §6. → Q-RISK-03, Q-RISK-01, Q-EXIT-01

**Probed, not fired.** These need 🔴 facts the deal didn't give. They are must-asks, not findings.

- **GEN-10: Rate-cap expiry.** Floating bridge debt with no rate cap disclosed at all. This is the 2022–24 failure pattern if a cap exists and expires before maturity. → Q-RISK-02
- **GEN-09: Maturity inside the hold.** There is a 5-yr hold but no stated loan maturity or extensions. A bridge loan's usual term is not this loan's maturity. → Q-RISK-01
- **EQUITY-07: Refi-dependent plan.** No refi plan is stated, so it doesn't fire. A bridge loan over a 5-yr hold raises the question of whether capital return depends on a takeout. → Q-EXIT-02
- **EQUITY-01 / EQUITY-02: Deal-by-deal waterfall / clawback.** The 20% promote is within the `02` 15–30% norm, not "high", so EQUITY-01 doesn't fire. On what looks like a single asset, the cross-deal mechanism matters less. Clawback still matters if promote is paid on interim or refi distributions before a weaker sale. → Q-FEE-03
- **EQUITY-03 / EQUITY-05: Catch-up rate, cumulative pref.** Both not stated. → Q-FEE-03, Q-FEE-04
- **GEN-06: Affiliate fee stacking.** A renovation plan usually involves construction and property management, and whether those go to affiliates is not stated. → Q-FEE-02
- **GEN-01: GP co-investment.** Not stated. → Q-GP-01
- **GEN-18: Rent growth vs submarket supply.** The rent-premium assumption is a top-3 swing and no submarket is named. → Q-MKT-01

---

## 6. Missing Disclosures

Measured against the `01` essential disclosures for value-add multifamily and the `02` equity fee inventory:

1. **Rent roll** and **T-12 actuals** (`01` essential). Absent.
2. **Pro forma exit-cap sensitivity** (`01` essential). Exit cap given, no sensitivity.
3. **Debt structure and maturity** (`01` essential): loan amount/LTV, LTC, spread, index, maturity, extension options and tests, rate cap strike / term / expiry / replacement-cost escrow. Only "bridge, floating" is given.
4. **Refi assumptions** (`01` essential). Absent, though bridge debt implies a takeout question.
5. **GP track record on prior multifamily *exits*** (`01` essential). Only an unqualified "30% IRR" is given.
6. **Return basis.** Whether 16% / 2.0x is gross or net-to-LP.
7. **Distribution schedule / projected cash-on-cash by year.**
8. **Purchase price, price per unit, renovation budget per unit and targeted rent premium.** Needed to test the operational half of the story.
9. **Waterfall detail** (`02`): catch-up rate, pref cumulative / compounding, clawback, whether promote is paid on refi or interim distributions.
10. **Fee bases and missing fee lines** (`02`): acquisition basis (equity vs price), asset-management basis (equity raised vs invested), loan placement, refinance, construction management, admin / IR, affiliate property management.
11. **GP co-investment** amount and terms.
12. **Sponsor identity, metro / submarket, minimum investment.**
13. **Calculator inputs assumed rather than disclosed:** catch-up (100% assumed), and fee bases (equity assumed). Undisclosed fees were set to 0, so the computed drag is a floor.

---

## 7. GP Alignment

- **Co-invest:** not stated. Unknown whether there's cash in the deal, or whether it's pari passu. Unverified 🔴.
- **Track record:** "30% IRR across prior deals" is **unverified**. The claim gives no realized/unrealized split, no net-to-LP basis, and no count of deals or exits. Against the Preqin dispersion data (value-added median 12.4%, about 12-point IQR), a 30% figure is either exceptional or measured on a flattering basis (project-level, gross, or selected deals). Until it is restated as realized net-to-LP IRR on exited multifamily deals, treat it as **no validated track record** (GEN-14, GEN-05).
- **Waterfall alignment:** 8% pref / 20% promote is market (`02`). The American structure is standard for retail RE syndication. The open alignment levers are the catch-up rate (about 95bps/yr of LP IRR in play) and whether promote can be taken on interim or refi distributions with no clawback.
- **Fee alignment:** about $3.75M of asset-management fees plus about $1M+ of acquisition fees are earned regardless of outcome. Together that's roughly 10% of LP equity before any promote, which pays the GP well even in the flat-cap case. Affiliate fees are undisclosed.
- **Net read:** alignment is asserted, not demonstrated. Nothing disclosed shows the GP loses money if the exit cap doesn't compress.

---

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID) | Flag | Bad-answer signal (the specific dodge) |
|---|---|---|---|
| 1 | **Q-EXIT-01**: "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | EQUITY-06 | "Cap rates will compress", or the IRR breaks at a flat exit cap, or no sensitivity offered |
| 2 | **Q-DS-01**: "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | GEN-08 | Can't or won't decompose the IRR, pivots to "real estate always appreciates", or the IRR falls below the 8% pref at a flat cap |
| 3 | **Q-DS-02**: "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | GEN-07 | Treats the levered IRR as the only figure, no unlevered view exists, or "leverage is just how the deal works" |
| 4 | **Q-DS-03**: "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | GEN-13 | Single-point pro forma, "we underwrite conservatively" with nothing to show, or the bear case is still a gain |
| 5 | **Q-RISK-02**: "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | GEN-10 (probe) | Cap expires before maturity, extension cost not modeled, or "rates should be lower by then" |
| 6 | **Q-RISK-01**: "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | GEN-09 (probe) | Maturity falls inside the 5-yr hold, "we'll refinance" with no terms, or no plan if the refi market shuts |
| 7 | **Q-EXIT-02**: "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | EQUITY-07 (probe) | Capital return requires a refi at lower rates, no fallback, or "the refi market will reopen" |
| 8 | **Q-GP-02**: "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | GEN-14, GEN-05 | Re-quotes the 30% project-level or GP-level figure, "most deals are still performing", or can't separate realized from unrealized |
| 9 | **Q-RISK-03**: "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | GEN-15, GEN-12, GEN-17 | T-3/T-6 only, rent roll withheld, or "the financials are confidential until you commit" |
| 10 | **Q-FEE-01**: "Can you provide the complete fee schedule and the full distribution waterfall?" | GEN-16 | "Standard market fees", a partial list, "the PPM has it" without producing it, or fees that surface only after commitment |
| 11 | **Q-FEE-03**: "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" (extend: catch-up rate, and is promote paid on refi or interim distributions?) | EQUITY-01, EQUITY-02, EQUITY-03 (probe) | Deal-by-deal with no clawback and promote on interim proceeds, can't explain the catch-up, or "you get paid when we get paid" |
| 12 | **Q-FEE-04**: "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | EQUITY-05 (probe) | Non-cumulative, or unpaid pref in renovation years doesn't carry forward |
| 13 | **Q-FEE-02**: "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | GEN-06 (probe) | "All arm's-length" without naming providers, construction or property management affiliate fees undisclosed, or no benchmark offered |
| 14 | **Q-GP-01**: "How much of your own capital is in this deal, on the same terms as LPs?" | GEN-01 (probe) | "Our sweat equity is our investment", co-invest is a fee waiver rather than cash, or a token amount on better terms |
| 15 | **Q-GP-03**: "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | GEN-02 | "Nothing material", blames the LP or regulator, or a search surfaces something undisclosed |
| 16 | **Q-MKT-01**: "What submarket supply pipeline and absorption data support the rent-growth assumption?" | GEN-18 (probe) | "Sun Belt growth" metro optimism standing in for submarket data, "rents always go up here", or no supply pipeline acknowledged |
| 17 | **Q-DIST-01**: "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | GEN-11 | "We'll distribute when the deal supports it" with no milestones, or the IRR quoted with no timing |
| 18 | **Q-LIQ-01**: "What are my options if I need to exit before the hold period ends?" | — | "A secondary market may develop", "we'll try to accommodate", or silence |

**Nice-to-ask**

| # | Question (`04` ID) | Bad-answer signal |
|---|---|---|
| 19 | **Q-GP-04**: "How have your headcount and deal-monitoring capacity grown alongside AUM?" (GEN-04 not fired, so not escalated) | AUM multiplied while the team stayed flat, "lean and efficient" as the whole answer, or no named asset manager |
| 20 | **Q-DIST-02**: "When are capital calls expected, and what's the consequence of a missed or late call?" (relevant if renovation overruns or a rate-cap replacement needs fresh equity) | "Calls as needed" with no notice period, or punitive dilution buried in the docs |
| 21 | **Q-LIQ-02**: "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can", or a history of extensions |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm return basis (gross vs net), catch-up, pref mechanics, clawback, promote on refi/interim distributions, every fee line and its basis, and capital-call / dilution provisions.
- [ ] **Loan documents / term sheet from the lender:** loan amount, spread, maturity, extension tests (DSCR / debt yield), rate cap strike, term and expiry, cap-replacement escrow, recourse and carve-outs.
- [ ] **Sponsor background:** SEC / FINRA / state regulatory search and litigation search on the GP entity and principals (Q-GP-03 is verified here, not taken on the GP's word).
- [ ] **Track-record verification:** deal-level list of prior multifamily acquisitions and exits with LP-level realized distributions; ideally LP references from exited deals.
- [ ] **Property financials:** rent roll and T-12 from the seller or property manager, reconciled to bank statements where possible.
- [ ] **Third-party valuation and comps:** appraisal, and sales comps supporting both the 5.5% going-in and any exit-cap thesis; renovated-unit rent comps supporting the premium.
- [ ] **Submarket supply / absorption data** from an independent source for the named submarket.
- [ ] **Property condition report** to confirm the renovation budget isn't masking deferred capex (scope detail is the operator's job; the LP's job is confirming it is budgeted).

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** On disclosed and inferred facts (🟢/🟡), the return story is a financing story. The exit cap (5.0%) is below the going-in cap (5.5%) and below the 10yr Treasury. About 73% of the projected profit arrives at the year-5 sale. It's all on floating bridge debt with no disclosed hedge. Those are pass-or-resolve REDs, not automatic disqualifiers. With cap compression stripped out, the deal may still be a reasonable value-add trade: illustratively about 9–11% at a flat cap, which clears VNQ by the 5-yr illiquidity hurdle, but that depends on leverage and on whether the 16% is gross or net, and neither has been disclosed. The renovation thesis is a real operating lever. The pro forma just hasn't separated it from the cap-rate bet. The sponsor's 30% track record adds no confidence until it is restated as realized net-to-LP.

**Biggest swing factor:** the exit cap rate. Holding the plan's NOI constant, each 50bps of exit-cap movement moves the sale price by about 9–10%, and at bridge leverage moves LP equity by roughly 20–30%. The rate cap and debt maturity are the trigger that would turn an exit-cap miss into a capital loss.

**Conditions (all must be met to move from screen to commitment):**
1. GP shows the **net-to-LP IRR at a 5.5% (flat) and 6.0% exit cap**, and the flat-cap case clears the 8% pref (Q-EXIT-01, Q-DS-01, Q-DS-03).
2. **Rate cap in place through loan maturity** (or a funded replacement escrow), and **maturity plus extensions run past the 5-yr hold** without depending on a refi at lower rates (Q-RISK-02, Q-RISK-01, Q-EXIT-02).
3. **Track record restated as realized net-to-LP IRR** on exited multifamily deals (Q-GP-02).
4. **Return basis confirmed and full fee/waterfall schedule produced**, including catch-up, fee bases and affiliate fees, so drag can be computed. Current floor: 464 bps/yr if the 16% is gross (Q-FEE-01, Q-FEE-02, Q-FEE-03, Q-FEE-04).
5. **Rent roll, T-12 and full debt terms** delivered before commitment (Q-RISK-03).
6. **Meaningful cash GP co-invest** on LP terms (Q-GP-01).

If conditions 1 or 2 fail (the LP doesn't clear the pref at a flat cap, or the hedge or maturity doesn't cover the hold), this becomes a **Pass**.

**Who it suits:** an LP who can lock up capital for at least 5 years with no liquidity, doesn't need current income (distributions look back-loaded), can size this as a position where a bear-case capital loss is tolerable, and is explicitly comfortable taking a rate-and-exit-market bet alongside the renovation thesis. **What would have to be true:** cap rates at exit no higher than today's 5.5%, the renovated-unit rent premium achieved on schedule in a submarket without a supply overhang, and debt costs hedged through the business plan.
