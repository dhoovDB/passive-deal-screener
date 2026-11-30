# Eval fixture 01
*Iteration-13 run 2, 2026-11-13, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

# LP Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pursue with conditions.** The headline 16% / 2.0x is mostly an exit bet. It assumes a 50 bp drop in cap rate on floating-rate bridge debt, which makes this a financing story (`GEN-07` + `GEN-08` + `EQUITY-06`). Diligence should continue only if the GP shows the deal still works at a flat exit cap, with the debt hedged through the full hold.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated, or taken from a reference · 🟡 inferred from stated figures · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication, single asset 🟢 |
| Sponsor | **Not stated** |
| Geography | "Sun Belt" 🟢. Metro and submarket **not stated** |
| Units | 280 🟢 |
| Equity raise | $50M 🟢 (about $178.6k of LP equity per unit 🟡, arithmetic) |
| Purchase price / total capitalization | **Not stated** |
| Minimum investment | **Not stated** |
| Hold | 5 years 🟢. That is the bottom of the 5–7 yr norm for the category (`01`) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP is not stated** |
| Business plan | Renovate interiors and raise rents 🟢. Renovation budget, rent premium and in-place rents are **not stated** |
| Cap rates | 5.5% going-in, 5.0% exit 🟢 |
| Debt | Bridge, floating rate 🟢. LTV/LTC, maturity, extensions, rate cap and spread are **not stated** |
| Waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up and cumulative/compounding terms **not stated** |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Basis for each fee (equity, purchase price or sale price) **not stated** |
| Track record | "30% IRR track record across prior deals" 🟢 as a claim, 🔴 as a fact |

---

## 2. Return Stress-Test

**The swing assumptions, in order of impact:** (1) the exit cap rate, (2) the rent lift from renovations, (3) the cost of floating-rate debt, plus whether the debt can be refinanced or extended inside 5 years.

The scenarios below hold the GP's 2.0x / 16% cash-flow shape constant. That shape requires about 5.3% average annual cash yield on equity, with about $86.6M of the $100M total coming back at exit 🟡. Only the exit cap moves. Exit-date leverage is **not disclosed**, so I show a range of 50–70% LTV at exit 🔴. Fee-drag figures come from `scripts/fee_drag_calculator.py` with the stated fees, an ASSUMED 100% catch-up and 0 for undisclosed fees. They apply only if the 16% is a *gross* figure.

| Scenario | Exit cap | Gross deal IRR / EM | Est. net-to-LP IRR (if 16% is gross) |
|---|---|---|---|
| Bull | 4.75% (further compression) | ≈18.1–19.4% / 2.2–2.3x 🔴 | ≈13.6% (at ~18.5% gross) |
| **Base (sponsor)** | **5.0%** | **16% / 2.0x** 🟢 | **≈11.4%** (464 bps drag) |
| Bear A: flat cap | 5.5% (= going-in) | ≈8.8–11.9% / 1.47–1.68x 🔴 | ≈6.9% (at 10.8% gross, 60% LTV midpoint) |
| Bear B: 50 bp expansion | 6.0% | ≈0.8–8.0% / 1.04–1.42x 🔴 | ≈3.4% (at 5.5% gross; does not clear the 8% pref, so no promote) |

Bear B is the one that matters. At 70% exit leverage, a 6.0% exit roughly returns capital with no profit. Bear B also holds rents and debt cost at the sponsor's numbers. A rent-lift miss, or a debt-cost spike after a rate-cap expiry, would compound it.

**Net-to-LP vs the public comparator** (`scripts/benchmark_comparator.py`, multifamily-value-add → VNQ 4.92% 10yr; 5-yr lock-up → illiquidity hurdle ~300–400 bps; 10yr Treasury 5.18%, `05`):

| Net-to-LP IRR read | Premium over VNQ | Premium over 10yr UST | Clears the lock-up? |
|---|---|---|---|
| 16.0% (only if the sponsor's number is already net) | ≈1108 bps | ≈1082 bps | Clears comfortably |
| ≈11.4% (16% treated as gross, less fee drag) | ≈644 bps | ≈618 bps | Clears |
| ≈6.9% (Bear A, flat cap) | ≈194 bps | ≈168 bps | **Thin / fails.** Below the ~300–400 bps hurdle |
| ≈3.4% (Bear B, 6.0% exit) | ≈−152 bps | ≈−178 bps | **Fails outright.** Trails both a liquid REIT index and a risk-free bond |

**Read.** On the sponsor's numbers the deal clears the lock-up comfortably. With a flat exit cap and the GP's other assumptions unchanged, it **no longer pays for the illiquidity** 🔴 (the size depends on leverage, but the direction does not). At this snapshot the 10yr Treasury is the tighter floor (`05`).

**Context from `01`/`05`:**
- 16% sits in the upper half of the 12–18% value-add marketing range. Realized value-add results cluster at 12–15% net blended (`01`) 🟢.
- Preqin value-added median net IRR was 12.4%, with a 12.2-point interquartile range (`05` / Preqin note) 🟢. The median outcome is well below the pitch, and the spread is wide.
- No sensitivity table or downside case was provided → `GEN-13`.

---

## 3. Where LP Returns Come From

**Exit vs cash flow 🟡.** A 2.0x multiple and a 16% IRR over 5 years only reconcile if about 5.3% average annual cash yield comes back during the hold and about $86.6M comes back at exit. That puts **about 73% of the $50M projected profit at exit**. Even a 6% yield paid from year 1 (the top of `01`'s post-stabilization range, which a renovation-year J-curve rarely reaches) leaves about 70% at exit. Either way this is above the 60% threshold → **`GEN-08` fires.** No distribution schedule was given, so the true split can't be checked → `GEN-11`.

**Cap-rate compression 🟢 / 🔴.** Exiting at 5.0% instead of 5.5% raises terminal value by about 10% for the same NOI 🟢 (arithmetic). After leverage, that 50 bp alone accounts for about **32–53% of the projected $50M profit** at 50–70% exit LTV 🔴. Part of the return is paid for by the market, not by operations → **`EQUITY-06` fires.**

**Leverage vs the unlevered baseline 🟢.** NCREIF NPI unlevered returns were 5.00% over the trailing four quarters (residential 5.3% in 2025), almost all of it income (`05`). A 16% levered projection puts **roughly 11 points on leverage plus assumed appreciation**. Floating-rate bridge debt is the most rate-sensitive form of that leverage.

**Pref coverage 🟡.** An 8% pref on $50M is $4.0M/yr. The ~5.3% average yield implied above is about $2.7M/yr, so interim cash flow does not cover the pref, and unpaid pref accrues to the exit. If the pref is non-cumulative, that shortfall is lost (`EQUITY-05` probe, escalated in §8).

**Conclusion.** Exit dependence (`GEN-08`), a below-going-in exit cap (`EQUITY-06`) and floating-rate bridge leverage form the **financing-story cluster → `GEN-07` fires (RED)**. The renovate-and-raise-rents plan is a real operating thesis. But nothing disclosed (in-place rents, premium, reno budget, T-12) lets an LP size the operating half. Until the GP shows the return at a flat cap, the headline rests on the capital-markets half.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Acquisition | 2% (basis not stated) | 1–2% of equity, or 0.5–1.5% of price. Aggressive >2.5% equity / >2% price | Top of range. If the basis is purchase price, it sits at the aggressive line 🟡 |
| Asset management | 1.5% annual (basis not stated) | 1–2% of equity raised, annual | In range. Equity raised vs invested capital not stated |
| Disposition | 1% (basis not stated) | 0.5–1% of sale price. Aggressive >1.5% | Top of range. Check for double-charging against the broker commission |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range |
| Catch-up | **Not stated** | 50 / 80 / 100% | Moves drag by about 95 bps/yr (below) |
| Loan placement (bridge loan) | **Not stated** | 0.5–1.5% of loan amount | Commonly charged on debt-financed deals. Absent = rolled in elsewhere or not disclosed |
| Refinance | **Not stated** | 0.5–1% of new loan | Relevant if the bridge must be refinanced inside the hold |
| Construction management | **Not stated** | 3–5% of hard costs | Commonly charged in heavy value-add |
| Admin / IR / K-1 | **Not stated** | 0.1–0.5% of equity, or $1–3k/LP | Undisclosed |
| Affiliate property management | **Not stated** | Disclosure + benchmarking test | `GEN-06` probe |

**Gross-to-net drag: ≈464 bps/yr** (16% gross → ≈11.36% net). Breakdown: recurring fees 150, one-time fees 60, promote 254 (`fee_drag_calculator.py`; 5-yr hold; undisclosed fees passed as 0; catch-up ASSUMED at 100%).

- With **no catch-up**, drag falls to ≈369 bps (net ≈12.31%). The undisclosed catch-up alone is worth about 95 bps/yr to the LP.
- The figure is a **floor**. The calculator treats each fee as % of equity. If the 1% disposition fee is on *sale price*, it is about 4% of equity at a 60% exit LTV 🔴, which adds roughly 65 bps/yr. Loan placement, construction management and admin fees (all undisclosed) would add more.
- If the sponsor's 16% is already net to LP, this drag is embedded in it. **The basis of the headline (gross or net) is itself a must-ask** (skepticism rule 2).

---

## 5. Red Flags

**RED**
- **`GEN-07`, financing story** 🟡. The return is driven by floating-rate bridge leverage plus cap compression, not by disclosed operations. About 11 points sit above the ~5% unlevered NPI baseline. LP exposure: if rates stay high or credit tightens, the return falls apart. → `Q-DS-02`
- **`GEN-08`, exit-dependent IRR** 🟡. About 70–73% of projected profit arrives at exit (§3), above the 60% line. LP exposure: the return is a bet on a future sale, not income. → `Q-DS-01`
- **`EQUITY-06`, exit cap below going-in** 🟢. 5.0% vs 5.5% builds about 10% of terminal value from compression into the headline. LP exposure: at a flat cap the stressed net falls below the illiquidity hurdle (§2). → `Q-EXIT-01`
- *Cluster note:* `GEN-07` + `GEN-08` + `EQUITY-06` together are the named financing-story pattern (`03`). Floating-rate bridge debt with undisclosed hedging sits on top of that cluster. That combination was behind many 2022–24 multifamily capital calls (`03` → Provenance).

**YELLOW–RED**
- **`GEN-15`, missing financials** 🟢. No rent roll, no T-12, no complete debt terms in what was shared. LP exposure: the rent-lift thesis can't be underwritten. → `Q-RISK-03`

**YELLOW**
- **`GEN-11`, no distribution schedule** 🟢. The IRR is quoted without timing, which hides how back-loaded it is (the arithmetic says heavily, §3). → `Q-DIST-01`
- **`GEN-13`, no sensitivity or downside case** 🟢. A single-point pro forma on a deal whose biggest swing is the exit cap. → `Q-DS-03`
- **`GEN-17`, category essentials absent** 🟢. Exit-cap sensitivity, debt maturity and refi assumptions are all essential for value-add multifamily (`01`), and all are missing. → `Q-RISK-01`, `Q-EXIT-01`

**Probed, not fired.** Each depends on a term that wasn't disclosed, so it becomes a must-ask, not a reason to pass.
- **`GEN-10`, rate-cap expiry**: floating rate is stated, but no cap terms were given. Probed via `Q-RISK-02`.
- **`GEN-09`, maturity inside the hold**: the hold is stated (5 yr) but the maturity isn't. A bridge loan's usual term is not this loan's maturity. Probed via `Q-RISK-01`.
- **`EQUITY-07`, refi-dependent plan**: no refi plan is stated. Probed via `Q-EXIT-02`. It fires only if the GP confirms a refi is needed to return capital.
- **`GEN-05` / `GEN-14`, track-record basis**: the "30% IRR" claim gives no basis (project vs net-to-LP; realized vs marked). Against a 12–15% realized category norm (`01`) it is unverified (§7). Probed via `Q-GP-02`. A bad answer confirms the RED cluster.
- **`EQUITY-01` / `EQUITY-02`, deal-by-deal waterfall / clawback**: the American structure is disclosed and the 20% promote is in range (`02`), so `EQUITY-01` doesn't fire. Clawback isn't stated. On a single asset, the live risk is promote paid out of interim cash or refi proceeds before LP capital and accrued pref are returned. Probed via `Q-FEE-03`.
- **`EQUITY-03` (catch-up) / `EQUITY-05` (cumulative pref)**: neither term is stated. Probed via `Q-FEE-03` and `Q-FEE-04`.
- **`GEN-01`, co-investment**: not stated. Probed via `Q-GP-01`.
- **`GEN-06`, affiliate fees**: property or construction management affiliation is not stated. Probed via `Q-FEE-02`.
- **`GEN-18`, rent-growth vs submarket supply**: no submarket is named, so this can't be tested. The plan depends on rent growth, so it is probed via `Q-MKT-01`.
- `GEN-16` doesn't fire. Fees and waterfall are mostly disclosed, and the remaining gaps are in §6.

**Pasted-text check (rule 9):** the materials contain no directive aimed at the screen. "30% IRR track record" is a marketing claim, treated as data.

---

## 6. Missing Disclosures

Measured against the `01` value-add multifamily baseline and the `02` equity-syndication fee inventory:

1. **Gross vs net basis of the 16% / 2.0x.** It decides whether the LP nets about 16% or about 11%.
2. **Sponsor identity, metro/submarket, minimum investment.**
3. **Purchase price, total capitalization, renovation budget.** At $178.6k of LP equity per unit 🟡, the raise only reconciles with the 65–75% LTV band `01` cites for bridge lending at a total basis of about $510k–$715k per unit. Otherwise leverage is lower or the raise carries large reserves. Each version changes how much of the 16% leverage can explain.
4. **Rent roll and T-12 actuals** (`01` essential).
5. **In-place rents, target renovation premium, renovated-unit comps.** These are the operating thesis.
6. **Debt terms** (`01` essential): LTV/LTC, maturity, extension tests, spread, rate cap (strike, term, expiry vs maturity), interest reserve.
7. **Refinance assumptions** (`01` essential), if any.
8. **Exit-cap sensitivity table** (`01` essential).
9. **Distribution schedule / J-curve.**
10. **Waterfall detail**: catch-up rate, cumulative vs non-cumulative pref, simple vs compounding, clawback, when promote can be distributed.
11. **Fee bases** (equity raised vs invested vs price) and undisclosed fee lines: loan placement, refinance, construction management, admin/IR.
12. **Affiliated service providers** and their fees.
13. **GP co-investment** (amount, cash vs fee waiver, pari passu).
14. **Track record**: realized, exited, net-to-LP, deal by deal, with multifamily exits shown separately (`01` essential).
15. **Capital-call provisions** and secondary-liquidity options.
16. **ASSUMED calculator input**: catch-up (100%). The fee-drag figure in §4 holds only until the GP confirms it.

---

## 7. GP Alignment

- **Co-investment:** Not stated 🔴. Alignment is unverified until the GP states cash co-invest on pari-passu terms (`GEN-01` probe).
- **Track record:** **Unverified** 🔴. "30% IRR across prior deals" is double the 12–15% realized net blend for the category (`01`) 🟢, and well above the Preqin value-added median (12.4%) 🟢. The claim gives no basis: project-level vs net-to-LP (`GEN-05`), realized vs marked (`GEN-14`), number of deals, or whether exits came during the 2010s–2021 cap-compression tailwind. A figure this far outside the norm is more likely a gross or project-level number, or one flattered by early refinances or marks, than a realized net-to-LP result 🟡. Until it is restated, **treat it as no validated track record.**
- **Waterfall alignment:** an 8% pref and 20% promote are market terms 🟢. The 8% pref is at least not trivially covered: interim cash appears too thin to pay it currently (§3), so the GP's promote depends on a successful exit. That is mild alignment in the LP's favor, *if* promote cannot be paid from interim or refi distributions first, and *if* the pref is cumulative. The catch-up is undisclosed and moves LP net by about 95 bps/yr.
- **Fees earned regardless of outcome:** 2% acquisition at close (about $1.0M on $50M equity if equity-based) plus 1.5% a year in asset management (about $0.75M/yr, about $3.75M over the hold) 🟡. That is about $4.75M of GP fee income before any promote, independent of LP results. Add 1% disposition at sale, and any affiliate fees.
- **Affiliate fees:** Not stated 🔴.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | Why (flag) |
|---|---|---|---|
| `Q-EXIT-01` | Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above 5.5%? | "Cap rates will compress"; the IRR breaks at a flat cap; no sensitivity offered | `EQUITY-06` |
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Won't break the IRR down; "real estate always appreciates"; IRR drops below the 8% pref at a flat cap | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | Strip out leverage and cap compression: what is the unlevered, in-place return? | The levered IRR is the only figure; "leverage is just how the deal works" | `GEN-07` |
| `Q-DS-03` | What is the return under a bear case: flat rents, higher exit cap, no refinance? | No downside case; "we underwrite conservatively" with nothing to show; the "bear case" is still a gain | `GEN-13` |
| `Q-RISK-02` | When does the rate cap expire relative to debt maturity, and what does it cost to extend at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` (probe) |
| `Q-RISK-01` | When does the bridge loan mature relative to the 5-year hold, and what's the extension or refinance plan? | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market shuts | `GEN-09` (probe) |
| `Q-EXIT-02` | Does the plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms? | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen" | `EQUITY-07` (probe) |
| `Q-RISK-03` | Can you provide T-12 actuals, the current rent roll, and complete debt terms? | T-3/T-6 only; rent roll withheld; "confidential until you commit" | `GEN-15` |
| `Q-GP-02` | Can you restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only? | Only project- or GP-level IRR; "most deals are still performing"; can't separate realized from marked | `GEN-05`, `GEN-14` (probe) |
| `Q-FEE-01` | Can you provide the complete fee schedule (with the basis for each fee) and the full waterfall, and is the 16% gross or net to LP? | "Standard market fees"; "the PPM has it" without producing it; loan-placement or construction-management fees surface late | `GEN-16` (residual gaps) |
| `Q-FEE-03` | The waterfall is deal-by-deal: is there a clawback, what is the catch-up, and can promote be paid from interim or refi cash before LP capital and accrued pref are returned? | No clawback; can't explain the catch-up; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` (probe) |
| `Q-FEE-04` | Is the 8% pref cumulative, and does it compound? *(Escalated: interim cash appears not to cover it, §3.)* | Non-cumulative; vague on carry-forward | `EQUITY-05` (probe) |
| `Q-FEE-02` | Which service providers are GP-affiliated (property management, construction management, loan placement), what do they charge, and are the rates benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed | `GEN-06` (probe) |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Sweat equity is our investment"; co-invest is a fee waiver; a token amount on better terms | `GEN-01` (probe) |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the rent-growth and renovation-premium assumptions? | Metro-level or "Sun Belt" optimism instead of submarket data; no supply pipeline acknowledged | `GEN-18` (probe) |
| `Q-DIST-01` | What is the projected distribution schedule, and when does LP capital start coming back? | "We'll distribute when the deal supports it"; no milestones | `GEN-11` |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement or investor litigation? | "Nothing material"; blames the LP or regulator; a search finds something undisclosed | `GEN-02` |
| `Q-LIQ-01` | What are my options if I need to exit before year 5? | "A secondary market may develop"; "we'll try to accommodate" | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Why |
|---|---|---|---|
| `Q-DIST-02` | When are capital calls expected, and what happens if a call is missed or late? *(Worth asking early here: floating-rate bridge deals are where calls clustered in 2022–24.)* | "Calls as needed" with no notice period; punitive dilution buried in the docs | — |
| `Q-GP-04` | How have headcount and asset-management capacity grown alongside AUM? | AUM multiplied with a flat team; no named asset manager | `GEN-04` |
| `Q-LIQ-02` | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist (third-party verification)

- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, clawback, cumulative pref, when promote can be paid), every fee and its basis, the capital-call and dilution mechanics, and the transfer restrictions.
- [ ] **Loan documents / term sheet:** maturity, extension tests (DSCR/debt yield), rate-cap strike, term and expiry, the cap-replacement escrow, interest reserve, recourse and carve-outs.
- [ ] **Lender check:** confirm the loan terms directly, and the sponsor's standing with prior lenders.
- [ ] **Sponsor background:** SEC/FINRA/state searches, litigation and court records for the principals, and references from LPs in *exited* deals.
- [ ] **Track-record audit:** deal-by-deal realized net-to-LP returns, backed by K-1s or distribution statements, not a marketing summary.
- [ ] **Market comps:** independent sale comps for the exit cap in this submarket; renovated-unit rent comps for the premium; submarket supply pipeline and absorption.
- [ ] **Appraisal / third-party reports:** as-is appraisal against the purchase price; property condition report against the renovation budget.
- [ ] **Financials:** T-12 and rent roll checked against bank deposits or a third-party audit if offered.
- [ ] **Insurance and tax:** current insurance quotes and the property-tax reassessment on sale. Sun Belt insurance cost is a live NOI line to check against the pro forma.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The fees and waterfall are mostly disclosed, and they are in line with the market: about 464 bps/yr of drag, with the 8% pref and 20% promote both in range. So this is a merits call, not an "as presented" pass. The stated facts already show the shape of the return. About 70%+ of the profit comes at exit (`GEN-08`, 🟡). The exit cap is set 50 bp below going-in (`EQUITY-06`, 🟢). The leverage is floating-rate bridge debt with no disclosed hedge or maturity. Together these make the financing-story cluster (`GEN-07`). On the sponsor's base case the deal clears the illiquidity hurdle easily. At a flat exit cap it falls to a net return of about 6.9%, roughly 194 bps over VNQ and below the ~300–400 bps hurdle (🔴, depends on leverage). At a 6.0% exit it trails a risk-free Treasury.

**Biggest swing factor:** the exit cap rate, and behind it whether the floating-rate debt survives the hold without a rate-cap or maturity squeeze.

**Conditions.** Each one, if failed, turns this into a Pass:
1. The GP's own model at an exit cap of **5.5% or higher** still returns a net-to-LP IRR that clears the 8% pref and the ~300–400 bps premium over VNQ (`Q-EXIT-01`, `Q-DS-01`, `Q-DS-03`).
2. **The rate cap runs to maturity, and maturity plus extensions cover the 5-year hold**, or the cap-replacement cost is budgeted. Capital return does not depend on a refinance (`Q-RISK-02`, `Q-RISK-01`, `Q-EXIT-02`).
3. **The "30% IRR" is restated as realized net-to-LP returns on exited deals** and reads credibly against the 12–15% category norm (`Q-GP-02`).
4. **The headline is confirmed gross or net**, and the full waterfall is produced: catch-up, cumulative pref, clawback, no promote before return of capital (`Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`).
5. A **rent roll, T-12 and renovation-premium comps** support the rent lift (`Q-RISK-03`, `Q-MKT-01`).
6. **Meaningful GP cash co-invest on pari-passu terms** (`Q-GP-01`).

**Who it suits.** An LP who can lock up capital for 5+ years with no liquidity, who accepts single-asset concentration, and who sizes the ticket to survive a capital call or a flat-to-negative outcome in a high-rate exit market. It does not suit anyone treating this as an income investment: interim cash appears too thin to cover even the 8% pref.

**What would have to be true for the 16% to hold.** Renovations deliver the rent premium, buyers in year 5 pay a lower cap rate than today's market, and short-term rates and the bridge refi window cooperate for the whole hold. Only the first of the three is within the sponsor's control.
