# Eval fixture 01
*Iteration-11 run 1, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 1ed164282692 (LF).*

# LP Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pursue with conditions.** This is a financing story until the GP proves otherwise. The 16% / 2.0x headline assumes 50 bps of exit-cap compression on floating-rate bridge debt, and most of the return comes from the sale. At a flat exit cap, the deal clears the illiquidity hurdle only if 16% is already net to LP. Go deeper only if the conditions in Section 10 are met.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated, or taken from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | Not stated (name, principals and firm history not given) |
| Geography | "Sun Belt" 🟢. Metro and submarket: Not stated |
| Size | 280 units 🟢 |
| Purchase price / basis per unit | Not stated |
| Equity raise | $50M 🟢 |
| LP minimum | Not stated |
| Hold | 5 years 🟢 (at the short end of the 5–7 yr norm for the class) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP: Not stated** |
| Business plan | Renovate interiors, raise rents 🟢. Renovation budget, per-unit premium and timeline: Not stated |
| Preferred return | 8% 🟢. Cumulative or non-cumulative, simple or compounding: Not stated |
| Promote | 20% 🟢. Catch-up rate and tier structure: Not stated |
| Waterfall | American (deal-by-deal) 🟢. Clawback: Not stated |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. LTV/LTC, spread, rate cap (strike, term, who pays to extend), maturity and extension tests: Not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. The basis for each (equity, purchase price, sale price or revenue): Not stated |
| GP co-invest | Not stated |
| Track record | "30% IRR track record across prior deals" 🟢 as a quote. Basis (realized or unrealized, project-level or net to LP, number of deals, vintages): Not stated |
| Distribution schedule | Not stated |

---

## 2. Return Stress-Test

**Three swing assumptions:** (1) the **exit cap**, which is underwritten 50 bps *below* going-in; (2) **rent growth from renovations**, which drives exit NOI; (3) **floating-rate debt cost and refinance or extension terms**, because bridge debt in a 5-year hold must be repaid, extended or refinanced.

Illustrative scenarios. Leverage is not disclosed, so these use an assumed 60–70% loan-to-cost and interest-only debt. They also assume interim distributions at the 5–8% cash-on-cash that `01` gives for stabilized value-add multifamily, paid from day one. That is generous during a renovation, so the real stress is likely worse. The magnitudes are 🔴 and the direction is 🟡.

| Scenario | Swing assumptions | Equity multiple | IRR (same basis as the quoted 16%) |
|---|---|---|---|
| **Sponsor pro forma (effectively the bull case)** | Exit 5.0% (50 bps compression), rent plan fully delivered | 2.0x 🟢 | 16% 🟢 |
| **Base: flat exit cap** | Exit 5.5% = going-in, rent plan fully delivered | ~1.63–1.72x 🔴 | ~11–13% 🔴 |
| **Bear** | Exit 6.0% (50 bps expansion), exit NOI 10% below plan | ~0.98–1.22x 🔴 | ~−0.5% to +5% 🔴 |

Read: the sponsor's "base case" is a bull case. It needs the market to pay a *higher* price per dollar of NOI in year 5 than it does today. Holding the cap flat costs about 3–5 IRR points. Under a moderate bear case, return of capital is at risk at 70% LTC. These numbers do not include a debt-cost shock or a forced sale or refinance at bridge maturity, and both are live risks (see §5 GEN-10 / GEN-09, not yet testable).

**Net to LP vs public comparator.** The comparator is VNQ, 4.92% 10yr trailing (`05`). The 5-year lock-up carries a ~300–400 bps illiquidity hurdle (`scripts/benchmark_comparator.py`). The 10yr Treasury is 5.18% (`05`, FRED 2026-09-24). It currently pays more than VNQ's trailing return, so it is the tighter floor.

The quoted 16% does not say whether it is gross or net, so the comparison has to be run both ways (rule: never gross-to-gross):

| Reading | Net-to-LP IRR | Premium over VNQ | Result |
|---|---|---|---|
| 16% is already **net to LP**, as presented | 16.0% | ≈1108 bps | Clears comfortably |
| 16% is **gross** (net after the fee stack, §4) | ≈11.4% | ≈644 bps | Clears comfortably |
| Flat exit cap, 16% read as gross (≈12% gross → ≈7.9% net) | ≈7.9% | ≈297 bps | **Thin / fails**: below the 300–400 bps hurdle, and only ≈270 bps over the 10yr Treasury |
| Bear, read as gross (≈5% gross → ≈2.9% net, pref not met) | ≈2.9% | ≈−202 bps | **Fails**: trails the liquid comparator outright, and below the risk-free rate |

Only the pro forma *with cap compression* clears the hurdle under both readings. At a flat cap, whether the deal pays for the lock-up depends entirely on whether 16% is gross or net. That is unknown, so it is must-ask #1 (Q-FEE-01, Q-DS-01).

**Category check.** 16% sits inside the `01` value-add target band (14–18%). 2.0x is at the top of the 1.5–2.0x norm. Realized value-add returns cluster at 12–15% net (`01`). The Preqin value-added median is 12.4% net with a 12.2-point interquartile range (`05` / Preqin note), so a single deal's headline says little without the GP's realized dispersion.

---

## 3. Where LP Returns Come From

**Exit-dependent (GEN-08 fires, 🟡).** At 2.0x, profit equals the $50M of equity contributed (🟢 arithmetic). Assume the stabilized 5–8% cash-on-cash from `01` is paid on the full $50M for all five years, which is too generous during a renovation on bridge debt. That gives $12.5–20M of interim distributions, or 25–40% of the profit. **The remaining 60–75% has to come from the sale**, so the deal is at or above the 60% exit-dependence threshold even under that favorable assumption.

**Cap-rate compression (EQUITY-06 fires, 🟢).** Moving from 5.5% to 5.0% alone raises exit value by about 10% for the same NOI (5.5 ÷ 5.0 = 1.10, 🟢 arithmetic). At an assumed 60–70% LTC, that is roughly $14–19M of LP equity proceeds, about 28–37% of the deal's entire profit, created by assumption rather than operations (🔴, depends on leverage).

**Leverage (GEN-07 fires, 🟡).** The unlevered institutional baseline is the NCREIF NPI: 5.00% total return over the trailing four quarters, almost all of it income (Q2 2026 appreciation was 0.12%). Residential returned 5.3% in 2025 (`05`). Against that, a 16% levered IRR means about **11 points come from leverage plus assumed appreciation**, at a time when the index shows near-zero appreciation.

**Thin in-place cash flow (🟡).** The going-in yield is 5.5%. The 3-month T-bill is 4.24% (`05`), a proxy for the short rate this floating loan is priced off. Any lender spread above ~125 bps, plus rate-cap cost, puts the all-in debt cost above the asset's going-in yield. That is negative leverage at entry. Until renovations lift NOI, the debt reduces LP cash flow rather than adding to it, which pushes even more of the return into the exit.

**Operations.** The renovation premium is the genuine asset story here, but nothing about its size was disclosed: no premium per unit, no cost per unit, no pace. The LP cannot yet see how much of the 16% the renovations would deliver on their own (Q-DS-02).

**Conclusion.** More than 60% of the return depends on the exit, and a large share depends on cap compression on top of floating-rate leverage. This is the `GEN-07` + `GEN-08` + `EQUITY-06` cluster, a **financing story**, until the GP shows an unlevered, flat-cap return that stands on its own.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of purchase price; aggressive above 2.5% of equity or 2% of price | Top of range if on equity. **Above the typical range, and at the aggressive edge, if on purchase price** 🟡 |
| Asset management | 1.5%/yr, basis not stated | 1–2% of equity raised, annual | Mid-range if on equity raised; confirm the basis 🟢 |
| Disposition | 1%, basis not stated | 0.5–1% of sale price; aggressive above 1.5% | Top of range; check it does not double-charge on top of the broker commission 🟢 |
| Promote | 20% over an 8% pref | 15–30% over a 6–10% pref | In range 🟢. Catch-up not stated |
| Loan placement (bridge) | Not disclosed | 0.5–1.5% of loan amount | Missing; bridge debt usually carries one |
| Refinance / extension fee | Not disclosed | 0.5–1% of new loan per event | Missing; relevant if the bridge loan is refinanced or extended |
| Construction management | Not disclosed | 3–5% of hard costs (heavy value-add) | Missing; interior renovation programs commonly carry one |
| Investor relations / admin | Not disclosed | 0.1–0.5% of equity, or $1–3k per LP per year | Missing |
| Property management (affiliate?) | Not disclosed | n/a (GEN-06 test) | Missing; affiliation unknown |

**Gross-to-net drag: ≈464 bps per year** (`scripts/fee_drag_calculator.py`, 16% gross, 5-year hold, 20% carry over an 8% simple pref, 2% acquisition, 1.5% asset management, 1% disposition, undisclosed fees passed as 0). That takes **16.0% gross to ≈11.4% net to LP**.
- Recurring (asset management): 150 bps
- One-time (acquisition + disposition, spread over 5 years): 60 bps
- Promote: 254 bps. This uses a 100% GP catch-up, which is ASSUMED because the catch-up is not disclosed. With no catch-up, promote drag is ≈159 bps and total drag ≈369 bps (≈12.3% net).

**Why this is a floor, not a point estimate:**
- Four normal fee lines (loan placement, construction management, admin, any refinance or extension fee) were not disclosed and were passed as 0 🟢.
- The calculator treats one-time fees as a percent of equity. If acquisition is 2% of *purchase price* and disposition is 1% of *sale price*, then at an assumed 60–70% LTC the one-time drag is about 165–215 bps instead of 60. That pushes total drag toward **≈570–620 bps per year** 🔴.
- The catch-up is ASSUMED, which makes the promote line a range (159–254 bps).

The disclosure as given does not let you compute total drag precisely. The basis of each fee and the four missing lines are the finding (§6).

---

## 5. Red Flags

**RED**
- **EQUITY-06: Exit cap below going-in (5.0% vs 5.5%)** 🟢. About 10% of exit value is created by assuming compression. LP exposure: the headline IRR falls about 3–5 points at a flat cap and below the pref under a modest expansion. → Q-EXIT-01
- **GEN-08: Exit-dependent IRR (≥60% from the sale)** 🟡. Even with full stabilized cash yield from day one, 60–75% of profit comes from the sale. LP exposure: the return is a year-5 bet on the sale market, not income. → Q-DS-01
- **GEN-07: Financing story** 🟡. A 16% levered IRR against ~5% unlevered NPI. Floating-rate bridge debt likely has negative leverage at entry (🟡), and cap compression is assumed. LP exposure: if rates stay high or credit tightens, both drivers fail at once. → Q-DS-02
  - **Cluster: GEN-07 + GEN-08 + EQUITY-06 all fire.** By `03`'s own rule, the deal is named a financing story. Bridge debt (`GEN-10` / `GEN-09` / `EQUITY-07`, probes below) is the part of this cluster still unresolved.

**RED until restated (unverified track record)**
- **GEN-05: GP-IRR vs LP-IRR divergence, and GEN-14: unrealized-only track record** 🔴. The quote "30% IRR across prior deals" gives no basis: realized or marked, project-level or net to LP, how many deals, which vintages. A 30% *net-to-LP realized* figure across several deals would sit far above the value-add dispersion band (Preqin median 12.4%, IQR 12.2 pts) and well above the 12–15% realized norm (`01`). That is possible, but it fits a project-level or gross number, or marks, much better (🟡). Until it is restated, it is no track record (rule 5). → Q-GP-02

**YELLOW–RED**
- **GEN-15: Missing financials** 🟢. No rent roll, T-12 or full debt terms were provided. LP exposure: the renovation premium and in-place NOI cannot be checked. → Q-RISK-03

**YELLOW**
- **GEN-11: IRR with no distribution schedule** 🟢. LP exposure: with negative leverage at entry and a renovation period, distributions are likely back-loaded (🟡). A 16% IRR earned mostly at exit carries more risk than the same 16% earned through income. → Q-DIST-01
- **GEN-13: No sensitivity or downside case** 🟢. A single-point pro forma, and the swing assumption (exit cap) is set in the sponsor's favor. → Q-DS-03
- **GEN-17: Essential category disclosures absent** 🟢. `01` requires exit-cap sensitivity, debt structure and maturity, refinance assumptions, and the GP's record on *prior multifamily exits*. All four are missing. → Q-DS-03, Q-RISK-01, Q-EXIT-02, Q-GP-02

**Probed, not fired.** These need a term the deal has not disclosed, so they are must-asks, not findings:
- **GEN-10 (rate-cap expiry).** Floating bridge debt is stated; the rate cap's existence, strike and term are not. This is the 2022–24 failure pattern: the cap expires, rates stay high, the refinance market freezes and debt service wipes out distributions. → Q-RISK-02
- **GEN-09 (maturity inside the hold) and EQUITY-07 (refinance-dependent plan).** The 5-year hold is stated but loan maturity is not. A bridge loan's usual term is not this loan's maturity, and no refinance plan is stated, so neither flag fires yet. → Q-RISK-01, Q-EXIT-02
- **EQUITY-01 / EQUITY-02 (deal-by-deal waterfall, clawback).** A 20% promote is inside the 15–30% norm, and on a single asset the cross-deal risk is limited. The residual exposure is promote paid on interim or refinance distributions before LP capital is returned, with no clawback. Not fired. → Q-FEE-03
- **EQUITY-03 (100% catch-up).** Not disclosed; it moves promote drag between ~159 and ~254 bps. → Q-FEE-03
- **EQUITY-05 (non-cumulative or simple pref).** Pref mechanics not disclosed. → Q-FEE-04
- **GEN-06 (affiliate fee stacking).** Property management and construction management affiliation not disclosed. → Q-FEE-02
- **GEN-01 (zero co-invest).** Co-invest not disclosed; silence is not zero, so the flag is not fired. → Q-GP-01
- **GEN-02 (regulatory action or litigation).** Sponsor not identified, so it cannot be checked. → Q-GP-03
- **GEN-18 (rent growth in a slowing or oversupplied submarket).** The rent-growth premise is stated; the submarket and its supply pipeline are not, so this can't be judged from what was given. → Q-MKT-01

---

## 6. Missing Disclosures

Measured against the `01` baseline for value-add multifamily and the `02` equity-syndication fee inventory:

1. **Whether the 16% IRR / 2.0x is gross or net to LP.** The comparison in §2 depends on it.
2. **Debt terms:** LTV/LTC, spread and index, rate-cap strike, term and replacement cost, maturity, extension options and tests, prepayment terms. (`01` essential)
3. **Refinance assumptions,** if any. (`01` essential)
4. **Exit-cap sensitivity,** including IRR at a flat 5.5% and an expanded cap. (`01` essential)
5. **Rent roll and T-12 actuals.** (`01` essential)
6. **Purchase price, basis per unit, renovation budget, and target rent premium per unit.**
7. **Distribution schedule and expected start of distributions.**
8. **Waterfall detail:** catch-up rate, pref cumulative or compounding, clawback, and whether promote is paid on interim or refinance distributions.
9. **Fee bases** (acquisition, asset management, disposition) and **undisclosed fee lines:** loan placement, refinance or extension, construction management, admin/IR, and property management with any affiliation.
10. **GP co-investment** amount and terms.
11. **Track record basis:** realized multifamily exits only, net to LP, deal by deal, with vintages. (`01` essential: "prior multifamily exits, not just acquisitions")
12. **Sponsor identity, metro and submarket, LP minimum.**
13. **LP liquidity / transfer provisions** during the lock-up.

---

## 7. GP Alignment

- **Co-invest:** Not stated. Unverified. A meaningful cash amount on pari-passu terms is the minimum; a fee waiver or "sweat equity" does not count. (Q-GP-01)
- **Track record:** "30% IRR across prior deals" is **unverified**. No realized vs. unrealized split, no net-to-LP figure, no deal count or vintages. Prior value-add deals bought before rates rose may also have benefited from the cap-rate compression this deal now assumes. A record built on falling cap rates does not show skill in today's rate environment (🟡). (GEN-05, GEN-14; Q-GP-02)
- **Waterfall alignment:** 8% pref and 20% promote are market terms 🟢. The American structure is standard for retail syndications and matters less on a single asset. Alignment depends on three unknowns: the catch-up rate, whether the pref is cumulative, and whether promote can be paid on interim or refinance cash before LP capital is returned. (Q-FEE-03, Q-FEE-04)
- **Fee-driven economics:** The GP earns 2% at close, 1.5% every year and 1% at sale whether or not the LP's return materializes. On an assumed $50M basis that is ~$1M at close and ~$750k per year (🔴, if on equity), and more if acquisition and disposition are on price. With the promote dependent on an optimistic exit cap, a meaningful share of GP compensation does not depend on LP outcomes.
- **Affiliate fees:** Unknown. (GEN-06; Q-FEE-02)

---

## 8. Questions for the GP

**Must-ask, ordered by what drives the verdict:**

| # | ID | Question | Bad-answer signal |
|---|---|---|---|
| 1 | Q-FEE-01 (GEN-16) | "Can you provide the complete fee schedule and the full distribution waterfall?" Also: is the 16% / 2.0x gross or net to LP, and what is the basis of each fee? | "Standard market fees"; a partial list; "the PPM has it" without producing it; can't say whether 16% is net. |
| 2 | Q-DS-01 (GEN-08, EQUITY-06) | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't break down the IRR; "real estate always appreciates"; the IRR falls below the pref at a flat cap. |
| 3 | Q-EXIT-01 (EQUITY-06) | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress" with no specific thesis; no sensitivity offered; the IRR breaks at 5.5%. |
| 4 | Q-DS-02 (GEN-07) | "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | Treats the levered IRR as the only relevant number; no unlevered view exists; "leverage is just how the deal works." |
| 5 | Q-RISK-02 (GEN-10) | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | The cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| 6 | Q-RISK-01 (GEN-09) | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the 5-year hold; "we'll refinance" with no terms; no plan if the refinance market is shut. |
| 7 | Q-EXIT-02 (EQUITY-07) | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return needs a refinance at lower rates; no fallback; "the refi market will reopen." |
| 8 | Q-GP-02 (GEN-05, GEN-14) | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked results; the 30% includes unrealized marks. |
| 9 | Q-DS-03 (GEN-13, GEN-17) | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. |
| 10 | Q-FEE-03 (EQUITY-01, EQUITY-02, EQUITY-03) | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Also: what is the catch-up rate, and can promote be paid on interim or refinance distributions before capital is returned? | No clawback, with promote paid before capital is returned; can't explain the catch-up; "you get paid when we get paid." |
| 11 | Q-FEE-04 (EQUITY-04, EQUITY-05) | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Non-cumulative; unpaid pref doesn't carry forward; evasive on how unpaid pref is treated at sale. |
| 12 | Q-DIST-01 (GEN-11) | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones; distributions start only after the renovations finish or at exit. |
| 13 | Q-RISK-03 (GEN-12, GEN-15) | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| 14 | Q-GP-01 (GEN-01) | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver; a token amount on better terms than LPs. |
| 15 | Q-FEE-02 (GEN-06) | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate property or construction management fees undisclosed; no benchmark. |
| 16 | Q-MKT-01 (GEN-18) | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro or "Sun Belt" optimism instead of submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| 17 | Q-GP-03 (GEN-02) | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search turns up something they didn't disclose. |
| 18 | Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence about how long capital is actually locked up. |

**Nice-to-ask:**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-GP-04 (GEN-04) | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager on a 280-unit renovation. |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the documents. This matters more with floating debt, where a rate-cap replacement can trigger a call. |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist (third-party verification)

- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, pref mechanics, clawback, promote on interim or refinance cash), every fee and its basis, and affiliate arrangements.
- [ ] **Loan documents / lender term sheet:** LTV/LTC, index and spread, maturity, extension tests, and the **rate-cap agreement** (strike, expiry, replacement-reserve requirement). Confirm independently with the lender if possible.
- [ ] **Background and regulatory check** on the sponsor and principals: SEC and state securities actions, FINRA BrokerCheck where applicable, court and litigation records.
- [ ] **Track-record verification:** a deal-by-deal list of realized multifamily exits with net-to-LP IRR and multiple. Corroborate with prior-LP references and, ideally, prior distribution statements or K-1s.
- [ ] **Independent valuation and cap-rate comps** for the metro and submarket: is 5.5% going-in at market, and is there any evidence supporting a 5.0% exit?
- [ ] **Rent comps for renovated units** in the submarket, to test the renovation rent premium the pro forma assumes.
- [ ] **Submarket supply pipeline and absorption** data from a third-party source (not the sponsor deck).
- [ ] **Rent roll and T-12** reconciled to the pro forma's in-place NOI.
- [ ] **Distribution model** showing year-by-year LP cash flows under base, flat-cap and bear cases.

---

## 10. Verdict

**Pursue with conditions.** More diligence is justified only if the GP clears the financing-story cluster. Otherwise, pass.

*Screening output only, not investment advice.*

**Reasoning.** Enough is disclosed to underwrite the core return story, so this is a verdict on the merits, not "insufficient disclosure." The story is simple: buy at 5.5%, renovate, raise rents, sell at 5.0% on floating bridge debt. Its weak points are clear:
- **EQUITY-06** (🟢) is stated outright.
- **GEN-08** and **GEN-07** (🟡) follow from the stated multiple, the class cash-yield norms and the NCREIF unlevered baseline.
- The sponsor's pro forma is effectively the bull case. At a flat cap the IRR drops to roughly 11–13% on the same basis (🔴 magnitudes). If 16% is gross, the flat-cap net to LP is ≈7.9%, which **fails** the ~300–400 bps illiquidity hurdle over VNQ and barely clears the 10yr Treasury.
- Floating bridge debt with undisclosed cap, maturity and leverage is the unresolved half of the cluster. The 2022–24 cap-expiry pattern (GEN-10) is the specific way this kind of deal fails.
- The 30% track record is unverified and, as presented, carries no weight (GEN-05, GEN-14).

The fees and the 8%/20% structure are market terms, so the fee stack is not the problem. The problem is where the return comes from.

**Biggest swing factor: the exit cap.** Every 50 bps between 5.0% and 6.0% moves the equity multiple by roughly 0.25–0.35x (🔴). The second swing factor is whether the 16% is gross or net. That alone decides whether a flat-cap outcome pays for the lock-up.

**Conditions (each must be met; any failure is a walk-away):**
1. The GP confirms the IRR basis, and **net-to-LP IRR at a flat 5.5% exit cap is at least ~8.2–9.2%**. That is the 10yr Treasury at 5.18% plus the 300–400 bps hurdle; the Treasury is currently the tighter floor.
2. **The rate cap runs through loan maturity** (or its replacement cost is reserved upfront). **Maturity plus extensions reaches at least the 5-year hold,** with extension tests the pro forma can actually pass.
3. **Realized, net-to-LP track record on exited multifamily deals** is produced and checked against third-party sources. A double-digit realized net figure supports the GP; marks or project-level IRR do not.
4. **The waterfall has no promote on interim or refinance distributions before LP capital and pref are returned,** or it has a secured clawback. The pref is cumulative.
5. **Meaningful GP cash co-invest on pari-passu terms,** and every affiliate fee disclosed and benchmarked.

**Who it suits.** An LP who:
- can lock up capital for 5+ years, with real extension risk if the bridge refinance or sale market is shut;
- wants levered value-add exposure and does not need early income (distributions are likely back-loaded);
- can tolerate a bear outcome near return of capital, or a loss at higher leverage;
- holds this as one position among several, given single-asset concentration.

It does not suit an LP who needs current income, or who reads 16% as a likely outcome rather than a cap-compression best case.

**What would have to be true for the headline to hold.**
- Renovations deliver the rent premium on schedule in this submarket.
- Rates fall or stay contained enough that the bridge loan can be extended or refinanced without a cash call.
- In 2031, buyers pay a 5.0% cap for this asset, even though institutional real-estate appreciation is near zero today.
