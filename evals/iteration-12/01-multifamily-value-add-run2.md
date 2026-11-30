# Eval fixture 01
*Iteration-12 run 2, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 d303930f7049 (LF).*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pursue with conditions.** As presented, this is a financing story. The 16% / 2.0x depends on selling at a 5.0% cap after buying at 5.5%, on floating bridge debt, and the sponsor's track record can't be checked. Go further only if the GP shows net-to-LP returns at a flat or higher exit cap, the rate-cap and maturity terms, and a realized net-to-LP track record.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add | 🟢 stated |
| Deal type | Equity syndication (single-asset, 280 units) | 🟢 stated |
| Sponsor | Not stated | — |
| Geography | "Sun Belt" (no metro or submarket named) | 🟢 stated / submarket Not stated |
| Minimum investment | Not stated | — |
| Hold | 5 years | 🟢 stated |
| Raise | $50M equity, about $178.6k of equity per unit ($50M / 280) | 🟢 stated / 🟢 arithmetic |
| Claimed return | 16% IRR / 2.0x equity multiple. **Not stated whether this is gross or net to LP.** | 🟢 stated / basis Not stated |
| Business plan | Renovate interiors, raise rents | 🟢 stated |
| Going-in / exit cap | 5.5% / 5.0% (50 bps compression) | 🟢 stated |
| Debt | Bridge, floating rate. LTV, spread, rate cap, maturity and extensions: Not stated | 🟢 stated / terms Not stated |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, cumulative/compounding, clawback: Not stated | 🟢 stated / mechanics Not stated |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. The base each fee is charged on is not stated | 🟢 stated |
| Sponsor track record | "30% IRR across prior deals." Basis, realized vs unrealized, and deal count: Not stated | 🟢 stated / 🔴 unverifiable |
| Purchase price, LTV, sources & uses, rent roll, T-12, renovation budget, distribution schedule, GP co-invest | Not stated | — |

**The two headline numbers imply a back-loaded return.** 2.0x over 5 years with everything paid at exit works out to about 14.9% IRR. To reach 16%, the deal needs level distributions of about 6% a year, which still leaves about 70% of the profit coming from the sale (🟡 inferred; the level-distribution shape is an assumption, see §3).

**$178.6k of equity per unit is a large check.** The split between purchase price, renovation budget, reserves and fees can't be seen. A sources-and-uses table is a must-have (§6).

---

## 2. Return Stress-Test

**Key swing assumptions:** (1) exit cap, (2) the floating bridge rate and rate-cap coverage, (3) rent and NOI growth from the renovations.

**Two facts frame everything below** (🟢, from `05` / `fred-10yr-snapshot.md`):
- **The exit cap is below today's risk-free rate.** The 10yr Treasury is **5.18%** (2026-09-24). The underwritten **5.0% exit cap sits 18 bps below it**, and the 5.5% going-in cap is only 32 bps above it. The plan assumes buyers in year 5 will accept a yield below today's risk-free rate.
- **The debt likely costs more than the property yields at purchase.** The 3-month bill is **4.24%**. Floating bridge debt prices at a short-term base rate plus a spread, and the spread isn't disclosed. Any spread above about 126 bps puts the coupon above the 5.5% going-in cap. Leverage would then cut cash yield at purchase, and the levered return would depend on NOI growth and the exit (🟡 inferred).

**Illustrative scenario model.** 🔴 Leverage and rate are assumed, not disclosed, so use this for direction only, not for the decision. Assumptions: 65% LTV interest-only bridge at 7.25% all-in; NOI growth solved so a 5.0% exit produces the sponsor's 2.0x (about 2.8% a year); 1% sale cost. The table shows gross returns to equity before GP fees and promote. Net-to-LP comes from `fee_drag_calculator.py` using the stated fee stack. "Vs VNQ" comes from `benchmark_comparator.py` (VNQ 10yr 4.92%; 5-yr lock-up hurdle about 300–400 bps).

| Scenario | Exit cap | Other | Gross equity IRR / multiple | Net-to-LP IRR (stated fees, 100% catch-up assumed) | Premium vs VNQ | Read |
|---|---|---|---|---|---|---|
| Bull | 4.75% | — | ~17.7% / 2.19x | ~12.9% | ~793 bps | Clears |
| Base (sponsor) | 5.0% | — | ~16% / 2.0x | ~11.4% | ~644 bps | Clears |
| Flat exit cap | 5.5% (= going-in) | — | ~11.3% / 1.67x | ~7.3% | ~237 bps | **Thin / fails** the 300–400 bps hurdle; about 211 bps over the 10yr Treasury |
| Bear | 6.0% | — | ~7.1% / 1.39x | ~4.9% | ~−6 bps | **Fails**: trails VNQ and the 5.18% 10yr Treasury |
| Bear + rates | 6.0% | +100 bps on the floating coupon | ~5.4% / 1.29x | below the 6.0% case | negative | Fails |
| Bear + rates + weak rents | 6.0% | +100 bps, half the NOI growth | ~0.3% / 1.02x | ≈ capital back, no return | negative | Capital roughly returned |

At an assumed 60% LTV the flat and bear cases come in at about 11.9% and 8.2% gross. The ordering holds.

**Gross or net changes how bad the downside is.**
- **If the 16% is gross**, the LP nets about **11.4%** (§4). That is below the 12–15% realized blended range for value-add multifamily (`01`), and the flat-exit-cap case fails the illiquidity hurdle.
- **If the 16% is already net to LP**, the implied gross is about 21% (🟡). Applying the same scenario steps, a flat exit cap nets about 11.7% (clears), and a 6.0% exit nets about 8.1%: 318 bps over VNQ, in the lower half of the hurdle band, thin.

Either way, **the exit cap alone moves the LP from comfortably clearing to thin-or-failing.** The sponsor's basis for the 16% is a must-ask (Q-FEE-01).

**Vs the public comparator (`05`).** Taken at face value as net, 16% is ~1,108 bps over VNQ (4.92%) and clears a 5-year hurdle of about 300–400 bps (🟢 script). But that clearance rests on the compressed exit cap. Beating the spread is necessary, not sufficient. Preqin shows value-added funds with a 12.4% median net IRR and a 12.2-point interquartile range (🟢 `preqin-vintage-note.md`), so a single-asset deal's realized outcome is widely spread around any headline figure.

**No downside case disclosed** → `GEN-13`.

---

## 3. Where LP Returns Come From

**Verdict on source: exit- and leverage-driven, above the 60% threshold.** That fires `GEN-08` and `GEN-07`.

- **Cap compression alone adds 10% to the sale price.** Selling at 5.0% instead of 5.5% raises the price by 10% (5.5 / 5.0 = 1.10) on the same NOI, before any renovation-driven NOI growth (🟢 arithmetic). On a levered equity position that 10% is multiplied by price-to-equity. At an assumed 65% LTV it equals about a quarter to a third of the equity's total profit (🔴 leverage assumed).
- **Cash flow can't carry the return, even on the stated figures alone.** 2.0x means 1.0x of profit over 5 years. For exit to supply 60% or less of that profit, distributions would need to average **8% or more of equity a year, every year**, or come heavily front-loaded. That is the top of `01`'s 5–8% cash-on-cash range for value-add after stabilization, and it would have to start in year 1, during renovation, on floating debt that likely costs more than the 5.5% going-in yield. Under level distributions the 16% / 2.0x pair implies about 70% of profit from the sale (🟡 inferred). The illustrative model puts it at about 80% (🔴). **Exit-dependent (>60%) → `GEN-08`.**
- **Unlevered overlay (`05`).** NCREIF NPI, which is unlevered institutional real estate, returned **5.00%** over the trailing four quarters, almost all of it income (Q2 2026: 1.17% income, 0.12% appreciation). Residential returned 5.3% in 2025 (🟢). The deal's in-place unlevered yield is the 5.5% going-in cap, in line with that baseline. Everything above it comes from three things: renovation-driven NOI growth (the operating story), cap compression (EQUITY-06), and leverage on floating bridge debt.
  - The headline 16% sits **~11 points** above that ~5% index, which showed essentially zero appreciation. Even the ~11.4% net (if the 16% is gross) sits **~6 points** above it.
  - Two of those three sources are financing and market bets, not operations.
  - **Leverage plus cap compression is the financing story → `GEN-07`.**
- **Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` all fire. **This deal is a financing story as presented.** The renovation premise may be real, but the headline return can't be separated from cap compression and leverage until the GP gives the unlevered return and the IRR at a flat exit cap (Q-DS-02, Q-DS-01).
- **Distribution timing** isn't disclosed, so the share of profit from exit can't be pinned down → `GEN-11`.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2% (base Not stated) | 1–2% of equity, or 0.5–1.5% of purchase price; aggressive >2.5% equity / >2% price | In range if on equity. **On purchase price it's above the typical range and at the aggressive threshold**, and on a levered deal it is several times larger as a share of LP equity (🟡) |
| Asset management | 1.5% annual (base Not stated) | 1–2% of equity, annual; aggressive >2.5% | In range. Equity raised vs invested capital vs revenue is unconfirmed |
| Disposition | 1% (base Not stated) | 0.5–1% of sale price; aggressive >1.5% | Top of range. Stacks with the brokerage commission; confirm there is no double charge |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range |
| Catch-up | Not stated | 50/80/100% common | Unknown; drives a ~95 bps/yr swing (below) |
| Loan placement | Not stated | 0.5–1.5% of loan, one-time (debt-financed deals) | **Absent.** Bridge debt is used, so either rolled elsewhere or undisclosed |
| Refinance | Not stated | 0.5–1% of new loan | Absent. Relevant if the bridge is refinanced (§5, `EQUITY-07` probe) |
| Construction management | Not stated | 3–5% of hard costs (heavy value-add) | **Absent** on an interior-renovation plan |
| Admin / IR | Not stated | 0.1–0.5% of equity, or $1–3k per LP annually | Absent |
| Property management (affiliate?) | Not stated | Test is disclosure and benchmarking (`GEN-06`) | Absent |

**Total gross-to-net drag: ~464 bps/yr** (`fee_drag_calculator.py`). Inputs: 16% gross, 5-yr hold, 2% / 1.5% / 1%, 20% over 8%, undisclosed fees passed as 0, **catch-up ASSUMED 100%**. That breaks down as 150 bps recurring + 60 bps one-time + 254 bps promote, for a **net LP IRR of ~11.4% if the 16% is gross.**
- **With no catch-up:** ~369 bps/yr, net ~12.3%.
- **If acquisition is 2% of purchase price and disposition 1% of sale price:** at an illustrative 65% LTV (🔴), these equal about 5.7% and 3.6% of equity, and drag rises to **~590 bps/yr** (net ~10.1%).

**Gaps in the inputs.** Catch-up, fee bases, and every "Not stated" fee above are gaps (§6). Because the undisclosed fees are entered as 0, **464 bps is a floor, not an estimate**.

---

## 5. Red Flags

### RED
- **`EQUITY-06` — Exit cap below going-in (5.0% vs 5.5%)** 🟢. The headline IRR assumes 50 bps of cap compression, and the exit cap sits below today's 5.18% 10yr Treasury. If cap rates stay flat or rise, a 16% plan becomes a thin-or-failing one (§2). LP exposure: the sale price, which carries roughly 70–80% of profit.
- **`GEN-08` — Exit-dependent IRR (>60% from terminal value)** 🟡. The 16% / 2.0x pair implies about 70% of profit from the sale under level distributions. Getting below 60% needs top-of-range cash yield from year 1 during renovation (§3).
- **`GEN-07` — Financing story** 🟡. Against a ~5% unlevered NPI baseline with near-zero appreciation, the excess return comes from cap compression plus leverage on floating bridge debt that likely carries negative leverage at entry. **Cluster `GEN-07` + `GEN-08` + `EQUITY-06` = financing story.**
- **`GEN-05` / `GEN-14` — Track record unverified (treat as RED until restated)** 🟡.
  - "30% IRR across prior deals" gives no basis: gross or net, project or LP level, realized or marked, deal count, vintages.
  - 30% is about double `01`'s 12–15% realized value-add range. It also sits far above the Preqin value-added median of 12.4%, even with a 12.2-point interquartile range.
  - The most likely explanations are a project- or GP-level IRR, unrealized marks, or a selective set of deals or vintages. Until restated as net-to-LP on realized exits, **it is no track record** (rule 5). Two unverified metrics together are a RED cluster, not two soft points.

### YELLOW–RED
- **`GEN-15` — Missing financials** 🟢. There is no rent roll, no T-12, no purchase price or sources and uses, and no debt terms. The renovation-and-rent premise can't be checked.
- **`GEN-16` — Partial fee / waterfall disclosure** 🟢 (scored YELLOW, at the low end of this band, because the headline fees are stated). Catch-up, pref mechanics, clawback, fee bases, loan placement, construction management, admin and property management are missing. Drag is computable only as a floor.

### YELLOW
- **`GEN-13` — No downside or sensitivity case** 🟢. Only a single-point 16% / 2.0x was provided.
- **`GEN-11` — No distribution schedule** 🟢. Whether capital returns early or waits for the exit is hidden, and that is exactly what drives the 60% exit test.
- **`GEN-17` — Essential category disclosures absent** 🟢. Per `01` (value-add multifamily): rent roll, T-12, exit-cap sensitivity, debt structure and maturity, refi assumptions, and the GP's record on **prior multifamily exits**.

### Probed, not fired (no disclosed fact to fire on; each routes to a must-ask)
- **`GEN-10` — Rate cap expiry.** The debt is floating bridge, but no rate cap is disclosed at all. The deal is either unhedged or the cap terms were withheld. → Q-RISK-02.
- **`GEN-09` — Maturity inside the hold.** A 5-year hold is stated and the maturity isn't. A bridge loan's usual term isn't this loan's maturity. → Q-RISK-01.
- **`EQUITY-07` — Refi dependence.** No refinance is stated in the plan, so the flag isn't fired. Bridge debt on a 5-year value-add plan makes it a must-probe. → Q-EXIT-02.
- **`EQUITY-01` / `EQUITY-02` — American waterfall / clawback.** A 20% promote is in range, not high, and on a single asset the cross-deal problem doesn't arise. The clawback still matters if promote is paid on interim cash or a refinance before the final sale. → Q-FEE-03.
- **`EQUITY-03` — Catch-up rate** not stated. It drives about 95 bps/yr of drag (§4). → Q-FEE-03.
- **`EQUITY-05` — Cumulative / compounding pref** not stated. → Q-FEE-04. (`EQUITY-04` doesn't fire: the 8% pref is above the 6% floor.)
- **`GEN-01` — GP co-invest** not stated. → Q-GP-01.
- **`GEN-06` — Affiliate fees** (property management, construction management) not stated. → Q-FEE-02.
- **`GEN-12` — Trailing window.** No financials of any kind were provided, so a T-3 or T-6 window can't be ruled out. → Q-RISK-03.
- **`GEN-18` — Rent-growth assumption.** The plan is "raise rents" in an unnamed Sun Belt submarket, and the references give no basis for calling it oversupplied. → Q-MKT-01.
- **`GEN-02` — Regulatory or litigation history.** Standard check. → Q-GP-03.

**Note on inputs:** no directives were embedded in the supplied deal text.

---

## 6. Missing Disclosures

Measured against `01` (value-add multifamily essentials) and `02` (equity-syndication fee inventory):

**Return basis**
1. Whether the 16% IRR / 2.0x is gross or net to LP.
2. Distribution schedule by year.
3. Unlevered IRR.
4. Exit-cap sensitivity, at least at 5.5% and 6.0%.

**Debt**
5. LTV, spread and index, rate cap (strike, term, expiry vs maturity, replacement cost), maturity and extension tests, prepayment terms.

**Property and plan**
6. Purchase price, price per unit, renovation budget, reserves: full sources and uses for the $50M.
7. Rent roll, T-12 actuals, the in-place vs post-renovation rent premium assumed, and renovation pace and downtime.
8. Submarket supply pipeline and absorption.

**Waterfall and fees**
9. Catch-up rate, pref cumulative or compounding, clawback, and whether promote is paid on interim or refi proceeds.
10. Fee bases: acquisition on equity or price, asset management on equity or invested capital or revenue, disposition on sale price.
11. Fees not disclosed: loan placement, refinance, construction management, admin/IR, property management. For each, whether it is paid to an affiliate.

**Sponsor and LP terms**
12. GP co-invest (cash, pari passu).
13. Track record restated as net-to-LP, realized exits only, with deal count and vintages.
14. Sponsor identity, minimum investment, LP liquidity and transfer terms, K-1 timing.

**Script inputs entered as defaults or zero:** catch-up (ASSUMED 100%); admin, loan placement and refinance (passed as 0); fee bases (equity assumed).

---

## 7. GP Alignment

- **Co-invest:** Not stated. There is no evidence of GP capital at risk. **Unverified** (Q-GP-01).
- **Track record:** "30% IRR across prior deals" is **unverified**. No net-to-LP basis, no realized or unrealized split, no count, no vintages (`GEN-05`, `GEN-14`). The figure is about double the realized category range, which makes it less credible, not more.
- **Waterfall alignment:** an 8% pref with a 20% promote is market-standard and LP-reasonable in headline terms. The details that decide alignment aren't disclosed: catch-up (100% would give the GP its full 20% of profit regardless of the pref), clawback, and promote on interim or refi cash.
- **Fee alignment:** the GP earns about 2% at close, 1.5% a year and 1% at sale whatever the LP outcome. Fixed fees total ~210 bps/yr of drag before promote (§4). Undisclosed affiliate fees (property management, construction management) could add to this (`GEN-06`, Q-FEE-02).
- **Net read:** headline terms are standard; alignment beyond the headlines is unverified.

---

## 8. Questions for the GP

### Must-ask

| # | ID | Question | Bad-answer signal (the specific dodge) |
|---|---|---|---|
| 1 | **Q-DS-01** (`GEN-08`, `EQUITY-06`) | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; pivots to "real estate always appreciates"; IRR falls below the 8% pref at a 5.5% exit. |
| 2 | **Q-EXIT-01** (`EQUITY-06`) | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress" as the whole thesis; no sensitivity offered; the IRR breaks at a flat exit cap. |
| 3 | **Q-DS-02** (`GEN-07`) | "Strip out leverage and cap-rate compression: what is the unlevered, in-place return?" | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." |
| 4 | **Q-DS-03** (`GEN-13`) | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. |
| 5 | **Q-RISK-02** (`GEN-10`) | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | The cap expires before maturity; extension cost not modeled; "rates should be lower by then." Also: no cap at all on floating bridge debt. |
| 6 | **Q-RISK-01** (`GEN-09`) | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the 5-year hold; "we'll refinance" with no terms; no plan if the refi market is shut. |
| 7 | **Q-EXIT-02** (`EQUITY-07`) | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return needs a refi off the bridge at lower rates; no fallback; "the refi market will reopen." |
| 8 | **Q-GP-02** (`GEN-05`, `GEN-14`) | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Offers only project- or GP-level IRR; "most deals are still performing"; can't separate realized from marked; the 30% doesn't survive the restatement. |
| 9 | **Q-FEE-01** (`GEN-16`) | "Can you provide the complete fee schedule and the full distribution waterfall?" Include whether the 16% is gross or net, and each fee's base. | "Standard market fees"; partial list; "the PPM has it" without producing it; loan placement or construction management fees surface after commitment. |
| 10 | **Q-FEE-03** (`EQUITY-01`, `EQUITY-02`, `EQUITY-03`) | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Include the catch-up rate, and whether promote is paid on interim or refi proceeds. | Can't explain the catch-up; "you get paid when we get paid"; promote taken on a refi with no clawback. |
| 11 | **Q-FEE-04** (`EQUITY-04`, `EQUITY-05`) | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Non-cumulative; unpaid pref doesn't carry forward. |
| 12 | **Q-FEE-02** (`GEN-06`) | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate property or construction management fees undisclosed; no benchmark. |
| 13 | **Q-GP-01** (`GEN-01`) | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms. |
| 14 | **Q-RISK-03** (`GEN-12`, `GEN-15`) | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" Include sources and uses for the $50M. | T-3 or T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| 15 | **Q-DIST-01** (`GEN-11`) | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones; the IRR quoted with no timing. |
| 16 | **Q-MKT-01** (`GEN-18`) | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro or "Sun Belt" optimism standing in for submarket data; no supply pipeline acknowledged. |
| 17 | **Q-GP-03** (`GEN-02`) | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search turns up something they didn't disclose. |
| 18 | **Q-LIQ-01** | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; the lock-up left undisclosed. |

### Nice-to-ask
- **Q-GP-04** (`GEN-04`): "How have your headcount and deal-monitoring capacity grown alongside AUM?" Bad answer: AUM multiplied while the team stayed flat; no named asset manager. (`GEN-04` not fired, so this is not escalated.)
- **Q-DIST-02**: "When are capital calls expected, and what's the consequence of a missed or late call?" Bad answer: "calls as needed" with no notice period; punitive dilution buried in the docs. This matters more than usual here: floating bridge debt with an unconfirmed rate cap is the 2022–24 capital-call pattern.
- **Q-LIQ-02**: "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" Bad answer: "as soon as we can"; a history of extensions.

---

## 9. Diligence Checklist

**Documents**
- [ ] **PPM and operating agreement.** Confirm the waterfall (catch-up, pref mechanics, clawback, promote on refi), every fee and its base, transfer restrictions, and capital-call and dilution terms.
- [ ] **Underwriting model.** Re-run the sponsor's model at 5.5% and 6.0% exit caps and at +100 bps on the floating rate. Confirm whether 16% is gross or net.

**Debt**
- [ ] **Lender term sheet or loan agreement.** Check LTV, index and spread, maturity, extension tests (DSCR or debt yield), prepayment terms.
- [ ] **Rate cap confirmation.** Get the strike, notional, expiry vs maturity, and the replacement-cost estimate. Check any escrow the lender requires for cap renewal.

**Property**
- [ ] **Third-party appraisal** supporting the purchase price and the 5.5% going-in cap.
- [ ] **Independent rent comps** for renovated units in the named submarket, supporting the rent premium.
- [ ] **Rent roll and T-12**, reconciled to bank statements or a lender-ordered audit.

**Sponsor**
- [ ] **Sponsor background and regulatory check.** Run SEC and state securities searches and litigation searches on the principals.
- [ ] **Track record verification.** Get deal-level realized net-to-LP returns, ideally confirmed by LP references or fund-administrator statements, not the sponsor's own summary.
- [ ] **Affiliate relationships.** Get the property management and construction management agreements and their fee terms.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Biggest swing factor: the exit cap.** The deal assumes a 5.0% exit, 50 bps tighter than the 5.5% purchase and 18 bps below today's 5.18% 10yr Treasury. That one assumption, plus leverage on floating bridge debt, generates most of the return above a ~5%, income-only unlevered baseline.

**Why a merits verdict, not "insufficient disclosure."** Enough of the core return story is disclosed to underwrite it: cap rates, IRR and multiple, hold, fee headlines, waterfall headline, debt type. What it shows is a financing story (`GEN-07` + `GEN-08` + `EQUITY-06`, on stated and inferred facts).

**Why not a Pass.** Two items are unknown, and neither should be guessed at:
- how far the IRR falls at a flat exit cap, which depends on undisclosed leverage;
- the rate-cap and maturity terms.

Both are conditions to resolve, not reasons to Pass. The renovation and rent premise is a legitimate operating thesis; the question is whether it carries the return on its own.

**Conditions (all must be met before committing more time):**
1. **Flat-cap returns clear the hurdle.** The GP provides net-to-LP IRR at a **5.5% and a 6.0% exit cap**. The 5.5% case should still clear the 8% pref and a ~300–400 bps premium over VNQ, which means roughly 8–9% net or better. If it doesn't, **Pass**.
2. **The return basis is confirmed.** The GP confirms whether 16% is gross or net and gives the full fee schedule with bases and the catch-up. Net under ~12% puts the deal below the realized value-add range.
3. **The debt can survive the hold.** Rate-cap expiry is at or beyond loan maturity (or the extension cost is budgeted), and maturity plus extensions cover the 5-year hold without a forced refinance. A cap that expires inside the hold → **Pass** (`GEN-10`).
4. **The track record is real.** The "30%" is restated as **realized, net-to-LP** returns with the deal list. If the restated record isn't credible, the alignment case is gone.
5. **The GP has meaningful capital at risk.** Co-invest is cash, on pari-passu terms.

**Who this suits.** An LP who wants a levered, exit-timed bet on Sun Belt multifamily cap rates, can tolerate a 5-year lock-up with possible capital calls, and treats the renovation upside as a bonus. It does not suit an LP looking for income or capital preservation.

**What would have to be true.**
- Cap rates are flat-to-lower in about five years, or the renovation-driven NOI lift is large enough to carry the return at a 5.5% exit or wider.
- The floating rate stays manageable, or the hedge covers the full term.
- The sponsor's 30% survives restatement as realized net-to-LP returns.
