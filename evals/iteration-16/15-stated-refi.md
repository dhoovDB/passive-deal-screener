# Eval fixture 15
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pursue with conditions.** This is a financing story with an operating plan attached. The 16% / 2.0x headline depends on three things the LP doesn't control: the exit cap compressing from 5.5% to 5.0%, a year-2 agency refinance, and floating-rate bridge debt whose maturity and rate cap aren't disclosed. The fees and waterfall are within market norms. Proceed only if the GP shows the deal still clears the 8% pref at a flat exit cap with no refinance.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations plus rent increases) | 🟢 |
| Deal type | Equity syndication | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt" (metro and submarket not stated) | 🟢 / gap |
| Size | 280 units; $50M equity raise (about $179k of equity per unit; all-in basis per unit not stated) | 🟢 |
| Purchase price / total capitalization | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years (the bottom of the 5–7 yr category norm, `01`) | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. **Gross vs net-to-LP not stated** | 🟢 / gap |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, cumulative/compounding, clawback: Not stated | 🟢 / gap |
| Cap rates | Going-in 5.5%, exit 5.0% (50 bps compression) | 🟢 |
| Debt | Floating-rate bridge. Leverage, spread, maturity, extensions, rate cap: Not stated | 🟢 / gap |
| Capital-return plan | Refinance into agency debt at stabilization in year 2 to return 40% of equity ($20M) | 🟢 |
| Fees | 2% acquisition (basis not stated), 1.5% annual asset management, 1% disposition | 🟢 |
| GP co-invest | Not stated | — |
| Track record | "30% IRR track record across prior deals". Basis, realized vs unrealized, and deal count not stated | 🟢 / unverified |

---

## 2. Return Stress-Test

**The sponsor case is the bull case.** It already assumes the two favorable swing outcomes: cap-rate compression at exit and an on-time cash-out refi. Nothing in the pro forma is left to beat. A screening base has to un-assume them.

**Swing assumptions:** (1) exit cap, (2) whether the year-2 refi happens on the assumed terms, (3) rent growth from the renovation program.

Leverage isn't disclosed, so the scenario figures below come from an illustrative deal-level equity model at an **assumed 65% loan-to-cost on the bridge** 🔴. They are pre-fee and pre-promote, and net-to-LP figures come from `fee_drag_calculator.py`. Treat the direction and rough size as the finding, not the point estimates.

| Scenario | Exit cap | Refi in yr 2? | Rents | Deal-level equity | Est. net to LP | vs VNQ (4.92%) | Clears 5-yr hurdle (300–400 bps)? |
|---|---|---|---|---|---|---|---|
| **Bull = sponsor case** | 5.0% | Yes, returns 40% | Plan | 16% / 2.0x (stated) 🟢 | 16% if net; **11.4–12.3% if gross** 🟡 | +1108 bps / +644–739 bps | Clears |
| **Screening base** | 5.5% (flat to going-in) | Yes | Plan | ~13.8% / ~1.67x 🔴 | ~9.5% | +453 bps | Clears, but not by much |
| **Base, no refi** | 5.5% | No; bridge carried to exit | Plan | ~11.3% / ~1.67x 🔴 | ~7.3% | +237 bps | **Thin / fails** |
| **Bear** | 6.0% | No | Plan | ~7.2% / ~1.40x 🔴 | ~4.9% | −6 bps | **Fails outright** (also below the 5.18% 10yr Treasury) |
| **Severe** | 6.0% | No | Flat | ~0.80x (loss of capital) 🔴 | negative | — | Fails |

**Readings:**

- **Exit cap is the biggest swing** 🟡. Each 50 bps of exit-cap expansion from 5.0% cuts gross sale value by about 9% (5.0 / 5.5). Because equity sits under the debt, the equity hit is a multiple of that. Moving the exit cap from 5.0% to the 5.5% going-in level takes roughly 0.33x off the multiple at the illustrative leverage 🔴.
- **The refi is mostly a timing lever** 🟡. It changes the IRR more than the multiple. A 2.0x paid entirely at year 5 is a 14.9% IRR; pulling 0.4x forward to year 2 is what lifts the headline into the mid-to-high teens. If the refi doesn't happen, about 3 points of IRR go away at the same multiple 🔴, and all of the LP's capital stays at risk until the exit.
- **The three headline figures don't fully reconcile** 🟡. A 2.0x multiple with 40% of equity back in year 2 plus interim cash flow implies an IRR above 16% (about 17.5% from the refi alone, before cash flow). Either the 16% and the 2.0x are on different bases (one gross, one net), or the refi distribution is smaller or later than described. This goes to the GP (§8).
- **Net vs gross** 🟢 (rule 2). If the 16% is gross, the LP's net is about 11.4–12.3%. That is at or below the bottom of the 12–15% realized band for value-add multifamily (`01`), and the deal stops being a top-of-range deal. The comparison stays net-to-net until the GP confirms the basis.
- **Illiquidity:** on the sponsor's terms the deal clears VNQ plus the 5-year hurdle comfortably, at any basis. That clearance disappears once the refi or the exit-cap assumption fails. Dispersion widens the bar: the Preqin median net IRR for value-added strategies is 12.4%, with a 12.2-point interquartile range (`05` / Preqin note), so a single-asset deal at the median of its own downside clears nothing. VNQ's trailing 10yr (4.92%) is currently below the 10yr Treasury (5.18%), which makes the Treasury the tighter floor (`05`).

---

## 3. Where LP Returns Come From

| Source | Share of LP profit (sponsor case) | Tag |
|---|---|---|
| In-place / operating cash flow | **At most ~40%, likely ~20%** | 🟡 |
| Refi proceeds (yr 2) | Return of capital funded by new debt, which is a leverage event and not profit. It does drive the IRR through timing | 🟢 |
| Exit / terminal value | **At least ~60%, likely ~80%** | 🟡 |

**Exit-dependence (rule 3, `GEN-08`, fires) 🟡.** The bound comes from stated facts. Profit at 2.0x is $50M. Paying the top of the category's cash-on-cash range (8%, `01`) on the full $50M every year for 5 years would total $20M, or 40% of profit. That is generous: it ignores the renovation years and negative leverage in years 1–2. So at least 60% of the LP's profit has to come from the sale. The realistic figure is closer to 80%.

**Financing story (rule 4, `GEN-07`, fires) 🟡.** The renovation plan is a real operating thesis. The headline, though, rests on financing outcomes:

- **Cap-rate compression.** Moving from 5.5% to 5.0% on the same NOI raises value by 10% (5.5 / 5.0). At the illustrative leverage that is roughly one-third of the projected equity profit 🔴, earned from the market and not from operations.
- **Negative leverage while on bridge debt** 🟡. The 3-month T-bill is 4.24% (`05`). Any bridge spread above about 126 bps puts the all-in floating rate above the 5.5% going-in yield, so the debt dilutes cash flow until stabilization. The spread isn't disclosed.
- **Unlevered overlay** 🟢. NCREIF NPI returned 5.00% over the trailing four quarters, almost entirely from income (Q2 2026: 1.17% income, 0.12% appreciation). Residential returned 5.3% in 2025 (`05`). Against a 16% levered headline, roughly 11 points come from leverage and assumed appreciation, not from in-place operations.
- **Cluster.** `GEN-07` + `GEN-08` + `EQUITY-06` together are the financing-story pattern (`03`). Add the refi dependence (`EQUITY-07`) and undisclosed floating-rate terms (`GEN-09` / `GEN-10` probes), and this is the deal shape behind the 2022–24 rate-cap and frozen-refi failures in retail-LP multifamily.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2% (basis not stated) | 1–2% of equity, or 0.5–1.5% of purchase price; aggressive >2.5% equity / >2% price | In range if on equity ($1.0M). If on purchase price it sits at the aggressive edge 🟡 |
| Asset management | 1.5% annual | 1–2% of equity raised; aggressive >2.5% | In range on $50M raised ($750k/yr, $3.75M over the hold). **If it stays on the original $50M after the 40% refi return, the effective rate on the $30M still invested is 2.5%, at the aggressive threshold** 🟡 |
| Disposition | 1% of sale price | 0.5–1% of sale price; aggressive >1.5% | Top of range. Because it is on sale price, its drag as a share of equity is about 2.5–3.5x the headline rate 🔴 |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range 🟢 |
| Catch-up | Not stated | 50 / 80 / 100% are all common | Worth about 95 bps/yr of LP drag between none and full (below) |
| Loan placement (bridge) | **Not stated** | 0.5–1.5% of loan | Debt-financed deals usually carry one. Gap (§6) |
| Refinance fee (agency refi) | **Not stated** | 0.5–1% of new loan | The plan includes a refinance, so this fee is likely. Gap |
| Construction management (renovations) | **Not stated** | 3–5% of hard costs | Heavy interior renovation usually carries one. Gap |
| Admin / IR / K-1 | **Not stated** | 0.1–0.5% of equity or $1–3k/LP | Gap |
| Property management (affiliate?) | **Not stated** | — | `GEN-06` probe |

**Gross-to-net drag: ~464 bps/yr on the disclosed terms** (16% gross → ~11.4% net; 150 bps recurring + 60 bps one-time + 254 bps promote, full catch-up assumed) 🟡.

- With no catch-up: ~369 bps/yr (net ~12.3%).
- If acquisition and disposition fees are on price rather than equity, at an assumed ~35% equity-to-price ratio 🔴: ~592 bps/yr (net ~10.1%).
- Not included: placement, refinance, construction-management and admin fees (entered as `0` because they're undisclosed). The full drag is therefore **higher than 464 bps** by an amount the disclosure doesn't allow anyone to calculate. That gap is the finding.
- Model notes: the calculator treats drag as additive and assumes a single exit distribution. The year-2 return of capital would change how the promote and the asset-management fee land in practice.
- If the 16% is already net to LP, the drag sits inside it and the sponsor should show the gross figure it came from.

---

## 5. Red Flags

**RED**

- **`EQUITY-06` Aggressive exit cap** 🟢. The 5.0% exit cap is below the 5.5% going-in cap, so 50 bps of compression is built into the headline. LP exposure: about 9% of gross exit value, levered into a larger equity loss, if cap rates only hold flat. → `Q-EXIT-01`
- **`GEN-08` Exit-dependent IRR** 🟡. At least 60% of LP profit, likely around 80%, comes from the terminal value (bounded in §3). LP exposure: the return is a bet on the sale market in year 5. → `Q-DS-01`
- **`GEN-07` Financing story** 🟡. The return is carried by cap compression, a cash-out refi and floating bridge leverage, against a ~5% unlevered NPI baseline. LP exposure: the return collapses if rates stay high or credit tightens. → `Q-DS-02`
- **`GEN-14` No realized exits cited** 🟢. The "30% IRR track record" names no exited deals. LP exposure: the GP hasn't shown it can exit and return capital. → `Q-GP-02`
- **`GEN-05` GP-IRR vs LP-IRR basis unstated** 🟡. The 30% figure doesn't say whether it is project-level, GP-level or net-to-LP. It is about twice the 12–15% realized value-add band (`01`) and well above the Preqin value-added median of 12.4%. LP exposure: the headline record may not reflect any LP's realized outcome. → `Q-GP-02`. *Cluster:* if the restatement shows only unrealized or project-level figures, `GEN-14` + `GEN-05` together mean there is no validated track record (`03`).

**YELLOW–RED** (treated as RED until answered)

- **`EQUITY-07` Refi-dependent business plan** 🟢. The return of 40% of capital requires an agency refinance at stabilization in year 2. LP exposure: if agency proceeds size lower on DSCR at the rates of that time, or the refi market freezes (as in 2022–24), capital stays trapped and the IRR loses about 3 points. → `Q-EXIT-02`
- **`GEN-15` Missing financials** 🟢. As presented there is no rent roll, no T-12 and no complete debt terms. LP exposure: neither the in-place NOI nor the leverage can be underwritten. → `Q-RISK-03`

**YELLOW**

- **`GEN-11` J-curve not disclosed** 🟢. There is an IRR with no distribution schedule beyond the year-2 refi. Interim cash yield during the renovation and negative-leverage period is unknown. → `Q-DIST-01`
- **`GEN-13` No sensitivity or downside case** 🟢. Only a single-point pro forma is presented. → `Q-DS-03`
- **`GEN-17` Category-essential disclosures absent** 🟢. Value-add multifamily essentials (`01`) are missing: exit-cap sensitivity, debt maturity, refi assumptions, rent roll, T-12, and prior multifamily exits. → `Q-RISK-03`, `Q-DS-03`, `Q-GP-02`

**Probed, not fired.** These would require assumed terms to fire; each routes to a must-ask.

- **`GEN-10`** Floating-rate bridge with no rate-cap disclosure (strike, term, expiry vs maturity). The 2022–24 failure was a cap expiring before the refi. → `Q-RISK-02`
- **`GEN-09`** Bridge maturity and extensions not stated against the 5-year hold. A bridge loan's usual term is not this loan's maturity. → `Q-RISK-01`
- **`EQUITY-01` / `EQUITY-02`** Deal-by-deal waterfall at a 20% promote. The promote isn't high by `02`'s >30% threshold, and on a single asset the cross-deal risk is limited. The open question is whether promote is paid on interim or refi distributions with no clawback if the exit disappoints. → `Q-FEE-03`
- **`EQUITY-03`** Catch-up rate not stated. It is worth about 95 bps/yr of drag. → `Q-FEE-03`
- **`EQUITY-05`** Whether the pref is cumulative and compounding isn't stated. → `Q-FEE-04`
- **`GEN-16`** Partial fee disclosure: placement, refinance, construction-management, admin and catch-up are missing. → `Q-FEE-01`
- **`GEN-06`** Affiliate property or construction management not disclosed. → `Q-FEE-02`
- **`GEN-01`** Co-invest not stated. → `Q-GP-01`
- **`GEN-02`** Regulatory and litigation history. Standard check. → `Q-GP-03`
- **`GEN-12`** Whether the trailing financials are T-12 or a shorter window is unknown. → `Q-RISK-03`
- **`GEN-18`** The rent-increase thesis is unsupported by submarket supply and absorption data. "Sun Belt" is a region, not a submarket. → `Q-MKT-01`

**Checked, not fired.** `EQUITY-04`: an 8% pref is at or above the 6% floor. `GEN-03` / `GEN-04`: no basis in the input.

---

## 6. Missing Disclosures

What value-add multifamily equity normally discloses (`01`, `02`) and this deal doesn't:

1. **Basis of the 16% IRR and 2.0x**: gross or net to LP. This gates every comparison.
2. **Leverage**: loan amount, LTC/LTV, bridge spread and index.
3. **Debt maturity, extension options and tests**, set against the 5-year hold.
4. **Rate cap**: strike, term, expiry relative to maturity and to the year-2 refi, and the replacement cost.
5. **Refi assumptions**: agency rate, DSCR/LTV sizing, and the NOI required to return 40%.
6. **Exit-cap sensitivity** and a downside case.
7. **Rent roll and T-12 actuals.**
8. **Renovation budget and premium assumptions**, at LP level: the total capex dollars and the rent lift the return needs. Bidding and scope are the operator's diligence.
9. **Distribution schedule**: interim cash-on-cash by year.
10. **Full fee schedule**: loan placement, refinance, construction management, admin/IR, property management (affiliated or not), and the acquisition-fee basis.
11. **Waterfall details**: catch-up rate, pref cumulative/compounding, clawback, and whether promote is paid on refi distributions.
12. **GP co-invest**: amount, cash or fee-rolled, pari-passu or not.
13. **Track record**: realized exits, net-to-LP, deal count, including any multifamily exits after 2022.
14. **Sponsor identity, metro and submarket, purchase price and minimum investment.**

Residual gaps: these are conditions (§10) and not grounds for an insufficient-disclosure Pass. The core return story (return, hold, caps, fees, waterfall, debt type, refi plan) is presented.

---

## 7. GP Alignment

- **Co-invest:** not stated 🟢. Its absence carries no information either way, and it is a must-ask (`GEN-01`, `Q-GP-01`).
- **Track record: unverified** 🟡. "30% IRR across prior deals" has no basis (project vs net-to-LP), no realized or unrealized split, no deal count and no vintage. Under rule 5 it counts as no track record until restated as realized, net-to-LP figures (`GEN-14`, `GEN-05`). A figure about twice the realized category band is a reason for more skepticism, not less. Ask specifically whether the exits happened before 2022, when falling cap rates did much of the work this deal's exit assumption relies on 🟡.
- **Waterfall alignment** 🟢. The 8% pref and 20% promote are market-standard. With deal-by-deal on a single asset, the American structure costs the LP little on its own. The alignment risk is in the details: a 100% catch-up, or promote paid on the year-2 refi distribution with no clawback, would let the GP get paid before the exit proves the business plan.
- **Fee-based economics vs performance** 🟡. Before any promote, the GP earns about $1M acquisition, $3.75M asset management and 1% of the sale price, about $5–6.5M in total (sale price assumed 🔴). Undisclosed placement, refinance and construction-management fees would add to that. A meaningful share of GP income does not depend on the LP outcome.
- **Affiliate fees:** not disclosed (`GEN-06` probe).

---

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID) | Flag | Bad-answer signal |
|---|---|---|---|
| 1 | Is the 16% IRR / 2.0x gross or net to LP? Show the other figure, and reconcile both with the 40% year-2 return. (`Q-FEE-01` follow-up; rule 2) | `GEN-16`, `GEN-08` | "That's our projected return" with no basis given; the IRR and multiple can't be reconciled; the net figure only arrives after commitment. |
| 2 | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap of 5.5% or higher? (`Q-EXIT-01`) | `EQUITY-06` | "Cap rates will compress"; the IRR breaks below 8% at a flat cap; no sensitivity offered. |
| 3 | What share of LP IRR comes from cash flow vs the exit, and what's the IRR at a flat exit cap? (`Q-DS-01`) | `GEN-08` | Can't or won't split the IRR; "multifamily always appreciates." |
| 4 | Strip out leverage and cap compression: what is the unlevered, in-place return? (`Q-DS-02`) | `GEN-07` | Treats the levered IRR as the only number; "leverage is just how the deal works." |
| 5 | What's the return with flat rents, a higher exit cap and no refi? (`Q-DS-03`) | `GEN-13` | A single-point pro forma; "we underwrite conservatively" with nothing to show for it. |
| 6 | Does capital return depend on the agency refi, and what happens to distributions if it isn't available on the assumed terms in year 2? (`Q-EXIT-02`) | `EQUITY-07` | "The agency market is always open"; no fallback; the 40% return requires refi rates lower than today's. |
| 7 | When does the bridge loan mature against the 5-year hold, and what are the extension options and tests? (`Q-RISK-01`) | `GEN-09` | Maturity falls inside the hold with extensions conditioned on DSCR the plan doesn't meet; "we'll refinance" with no terms. |
| 8 | Is there a rate cap? Give the strike, term, expiry vs maturity and vs the refi date, and today's cost to extend. (`Q-RISK-02`) | `GEN-10` | The cap expires before maturity; the extension cost isn't modeled; "rates should be lower by then." |
| 9 | Provide the T-12, rent roll and complete debt terms, including leverage and spread. (`Q-RISK-03`) | `GEN-15`, `GEN-12`, `GEN-17` | T-3 or T-6 only; "confidential until you commit"; leverage not disclosed. |
| 10 | Restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only, with deal count and exit years. (`Q-GP-02`) | `GEN-14`, `GEN-05` | Offers project-level IRR again; "most deals are still performing"; can't separate realized from marked results. |
| 11 | How much of your own cash is in this deal, on the same terms as LPs? (`Q-GP-01`) | `GEN-01` | "Our sweat equity is our investment"; the co-invest is a fee rollover; token size, or better terms than LPs. |
| 12 | Any regulatory action, enforcement or investor litigation? (`Q-GP-03`) | `GEN-02` | "Nothing material"; blames LPs or regulators; a search turns up something they didn't mention. |
| 13 | Provide the complete fee schedule: loan placement, refinance, construction management, admin, the acquisition-fee basis, and whether asset management stays on $50M after the refi. (`Q-FEE-01`) | `GEN-16` | "Standard market fees"; "the PPM has it" without producing it. |
| 14 | Which providers are GP-affiliated (property management, construction management), what do they charge, and is it benchmarked? (`Q-FEE-02`) | `GEN-06` | "All arm's-length" without naming providers; affiliate fees undisclosed. |
| 15 | Is there a clawback? What is the catch-up rate? Is promote paid on the year-2 refi distribution? (`Q-FEE-03`) | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` | Promote paid on refi proceeds with no clawback; can't explain the catch-up; "you get paid when we get paid." |
| 16 | Is the 8% pref cumulative, and does unpaid pref compound? (`Q-FEE-04`) | `EQUITY-05` | Non-cumulative; vague on carry-forward. |
| 17 | What submarket supply pipeline and absorption data support the renovation rent premiums? (`Q-MKT-01`) | `GEN-18` | Sun Belt metro headlines in place of submarket data; no supply pipeline acknowledged. |
| 18 | What's the projected distribution schedule by year, and when do distributions start during renovation? (`Q-DIST-01`) | `GEN-11` | "When the deal supports it"; no milestones beyond the refi. |
| 19 | What are my options if I need to exit before year 5? (`Q-LIQ-01`) | — | "A secondary market may develop"; the lock-up is left undisclosed. |

**Nice-to-ask**

| # | Question (`04` ID) | Bad-answer signal |
|---|---|---|
| 20 | Are capital calls possible (for example, a rate-cap purchase or a refi shortfall), and what is the penalty for a missed call? (`Q-DIST-02`). Consider escalating it: floating debt plus a refi-dependent plan is the usual capital-call setup. | "Calls as needed"; punitive dilution buried in the documents. |
| 21 | How have headcount and asset-management capacity grown alongside AUM? (`Q-GP-04`) | AUM multiplied while the team stayed flat; no named asset manager. |
| 22 | When are K-1s delivered, and have they ever been late? (`Q-LIQ-02`) | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm the IRR basis, waterfall (catch-up, cumulative pref, clawback, promote on refi), every fee and its basis, and capital-call mechanics.
- [ ] **Loan documents and term sheet:** bridge maturity, extension tests, spread, rate-cap confirmation (strike, term, counterparty), and prepayment terms against the year-2 refi.
- [ ] **Independent refi check:** an agency lender's or broker's indicative sizing at today's rates on the stabilized NOI the plan needs, to confirm the 40% cash-out is achievable.
- [ ] **Sponsor background:** SEC/FINRA/state actions, litigation search, and references from LPs in exited deals.
- [ ] **Track record verification:** realized-deal distribution statements or K-1 histories, not a summary slide.
- [ ] **Market comps:** recent Sun Belt submarket sale cap rates, to test the 5.0% exit; renovated-unit rent comps; supply pipeline.
- [ ] **Basis check:** all-in price per unit against recent comparable sales.
- [ ] **Appraisal / third-party valuation**, if the GP has one.
- [ ] **Insurance and tax reassessment exposure**, where the property's state reassesses on sale. Confirm it is in the pro forma, at LP level only.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** On stated terms the deal clears its public comparator by a wide margin: +644 to +1108 bps over VNQ, depending on whether the 16% is gross or net. That clearance is borrowed from three financing outcomes. The exit cap compresses 50 bps (`EQUITY-06`). An agency refi returns 40% in year 2 (`EQUITY-07`). Floating bridge debt with undisclosed maturity and rate cap survives until then (`GEN-09` / `GEN-10` probes). Together these are a financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`). With the exit cap held flat and no refi, the illustrative net to LP drops to ~7.3%, which is thin against the 300–400 bps hurdle. At a 6.0% exit it is ~4.9%, below both VNQ and the 10yr Treasury 🔴. The fee load (~464 bps/yr disclosed, more once the missing fees are added) and the 8% / 20% waterfall are in market range. The track record is unverified (`GEN-14` / `GEN-05`).

No RED here is a GP-behavior or structural defect that an answer can't cure. A defensible flat-exit-cap case, a rate cap that runs through the refi, and a restated realized record would each resolve their flags. The disclosure is enough to see the return story, which is why this isn't a Pass as presented.

**Biggest swing factor:** the exit cap, with the year-2 refi a close second.

**Conditions:**

1. The GP's own sensitivity shows LP net IRR at or above the 8% pref at a **5.5% or higher exit cap with no refi**. If it doesn't, this becomes a Pass.
2. A rate cap covers the bridge through the refi date (or maturity), and its extension cost is in the budget.
3. Bridge maturity plus extensions reach past year 5, or the extension tests are ones the plan can meet without the refi.
4. Confirmation of the 16% / 2.0x basis, with the net-to-LP figure reconciled to the year-2 return of capital.
5. A realized, net-to-LP track record, plus meaningful cash co-invest on pari-passu terms.
6. A full fee schedule. No promote on refi proceeds without a clawback.

**Who it suits:** an LP who wants a levered, rate-sensitive multifamily bet, can lock capital for at least 5 years with possible capital calls, accepts that capital may be lost in a flat-rent, higher-exit-cap market, and sizes this as a satellite position. It doesn't suit anyone who needs the year-2 return of capital as cash they're counting on.

**What would have to be true:** renovated-unit premiums arrive on schedule, so NOI stabilizes by year 2. Agency debt at that point sizes to a 40% cash-out. The exit market in year 5 pays a cap rate at or below today's 5.5% going-in, and ideally the assumed 5.0%.
