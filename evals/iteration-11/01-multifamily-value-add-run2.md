# Eval fixture 01
*Iteration-11 run 2, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 1ed164282692 (LF).*

**Verdict: Pursue with conditions.** The headline 16% / 2.0x depends on 50 bps of exit-cap compression (5.5% in, 5.0% out) and on floating-rate bridge leverage whose terms aren't disclosed. That makes this a financing story. It earns more diligence only if it still clears the 8% pref at a flat 5.5% exit cap and the debt (maturity, rate cap) holds through the 5-year plan.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated / from a reference · 🟡 inferred from stated figures · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add (interior renovations, rent increases) 🟢 |
| Deal type | Equity syndication 🟢 |
| Sponsor | **Not stated** (no name, so no background check possible yet) |
| Geography | "Sun Belt" 🟢. Metro and submarket **not stated** |
| Size | 280 units; $50M equity raise 🟢 (≈ $178.6k of LP equity per unit 🟡 calc) |
| Purchase price / total capitalization | **Not stated** |
| Minimum investment | **Not stated** |
| Hold | 5 years 🟢 (short end of the 5–7 yr norm for the class, `01`) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP: not stated** |
| Preferred return | 8% 🟢. Cumulative / compounding: **not stated** |
| Promote | 20% 🟢. Catch-up: **not stated**. Tiers above the first split: **not stated** |
| Waterfall | American (deal-by-deal) 🟢. Clawback: **not stated** |
| Cap rates | Going-in 5.5%; underwritten exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. LTV, spread/index, rate cap (strike, term), maturity, extensions, covenants: **all not stated** |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. Fee *bases* (equity vs price) **not stated** |
| Distribution schedule | **Not stated** |
| GP co-invest | **Not stated** |
| Track record | "30% IRR track record across prior deals" 🟢 as a claim. Basis (gross/net, realized/unrealized, deal count, vintage) **not stated** 🔴 unverifiable |

---

## 2. Return Stress-Test

**Swing assumptions (the three that move this deal):**
1. **Exit cap rate.** The underwriting assumes 50 bps of compression. On identical NOI, a 5.0% exit cap prices the asset 10% above a 5.5% exit cap (5.5 / 5.0 = 1.10) 🟢 math. `01` names the exit cap "the single biggest swing in most pro formas."
2. **Rent growth / renovation premium.** The business plan's operational leg. No rent roll, T-12, or premium-per-unit assumption disclosed, so it can't be tested from what's here.
3. **Floating-rate debt cost and refi/maturity.** The debt is bridge, floating, with no rate-cap or maturity terms disclosed. Debt service is the direct lever on interim distributions and on whether a forced sale or refi lands inside the hold.

**What the stated figures imply on their own (🟡):** a 2.0x multiple paid as a single bullet at year 5 is a 14.9% IRR. To reach 16%, the deal must pay interim distributions averaging ≈ 5.3% of equity per year (level-distribution reading). That puts about 27% of profit in cash flow and about 73% at exit.

**Scenarios.** These are illustrative only. Leverage is undisclosed, so every figure below rests on a 🔴 assumed debt load (65% LTV central case, with 55% and 75% shown for sensitivity). They also treat the sponsor's 16% as the LP-level figure and hold the waterfall constant. Use them for direction, not for numbers.

| Case | Assumptions | LP IRR / multiple @ 55% LTV | @ 65% LTV | @ 75% LTV |
|---|---|---|---|---|
| **Base (sponsor)** | 5.0% exit cap, plan NOI, ≈5.3%/yr distributions | 16.0% / 2.00x | 16.0% / 2.00x | 16.0% / 2.00x |
| **Bull** | 5.0% exit, NOI +5% vs plan, 6.5%/yr distributions | 18.7% / 2.21x | 19.0% / 2.24x | 19.6% / 2.29x |
| **Flat exit** | 5.5% exit (= going-in), plan NOI | 12.6% / 1.73x | 11.8% / 1.67x | 10.3% / 1.57x |
| **Exit +50 bps** | 6.0% exit, plan NOI | 9.3% / 1.51x | 7.7% / 1.40x | 4.3% / 1.21x |
| **Bear** | 6.0% exit, NOI −10% vs plan (renovation premiums short), distributions cut to 2.7%/yr (floating-rate debt service) | 2.6% / 1.13x | **−0.6% / 0.97x** | **−7.8% / 0.68x** |

Read: the cap-rate assumption alone moves the LP IRR by roughly 3.4–5.7 points between the underwritten 5.0% and a flat 5.5%. Under a 6.0% exit plus a modest NOI miss, LP capital is impaired at any leverage of about 65% or more. Because leverage is undisclosed, the size of the downside can't be pinned. Only its direction is clear.

**Net-to-LP vs the `05` comparator + illiquidity premium** (`scripts/benchmark_comparator.py`, deal type `multifamily-value-add`, 5-yr hold → hurdle ~300–400 bps; VNQ 4.92% 10yr; 10yr Treasury 5.18%, 2yr 4.87%):

| Reading | Net-to-LP IRR | Premium over VNQ | Comparator read |
|---|---|---|---|
| 16% is already net to LP | 16.00% | ≈1,108 bps | Clears comfortably |
| 16% is gross (fee drag per §4, 100% catch-up assumed) | ≈11.36% | ≈644 bps | Clears comfortably |
| Flat 5.5% exit, if 16% is net (65% LTV illustrative 🔴) | ≈11.8% | ≈688 bps | Clears comfortably |
| Flat 5.5% exit, if 16% is gross (11.8% gross → net via §4 stack 🔴) | ≈7.7% | ≈278 bps | **THIN / FAILS**: below the illiquidity hurdle, below the 8% pref, ≈250–285 bps over the 2yr–10yr Treasury |
| 6.0% exit, if 16% is net (65% LTV illustrative 🔴) | ≈7.7% | ≈278 bps | **THIN / FAILS** |

Two readings decide whether the lock-up is paid for: whether the 16% is net, and whether the exit cap holds. If both go the sponsor's way, the deal clears the hurdle by a wide margin. If either fails, the premium thins toward the line. Per `05`, the Treasury is currently the tighter floor for equity RE, because the 10yr out-yields VNQ's trailing decade. Clearing the hurdle is necessary, not sufficient. Private RE dispersion is wide (`05`/Preqin: core IQR ~8.4 pts, opportunistic ~13 pts), and a single-asset syndication carries concentration risk that VNQ's basket diversifies away.

Versus category norms (`01`): 16% sits inside the value-add *target* range (14–18% net) but above where realized results cluster (12–15% net blended) 🟢. The 2.0x multiple is the top of the 1.5–2.0x target range, and here it's delivered over the short end of the hold 🟡.

---

## 3. Where LP Returns Come From

| Source | Estimate | Confidence |
|---|---|---|
| In-place / interim cash flow | ≈27% of projected profit (level ≈5.3%/yr reading). Even a flat 8%/yr from day one, the top of `01`'s 5–8% *stabilized* cash-on-cash with no renovation ramp, leaves exactly 60% of profit at exit. Any realistic ramp leaves more (a 3→8% ramp gives 69%). | 🟡 inferred from stated IRR + multiple + `01` norm |
| Exit / terminal value | ≈60–73% of projected profit | 🟡 |
| of which: 50 bps cap compression alone | ≈27–43% of projected profit (55–75% LTV) | 🔴 the size depends on leverage; the direction (positive, material) is 🟢 |
| Leverage | `05` unlevered overlay: NCREIF NPI trailing-4Q total return 5.00% (residential 5.3% in 2025), almost entirely income. Against a 16% levered claim, ≈11 points come from leverage plus assumed appreciation (cap compression and the rent thesis), not from in-place unlevered income. | 🟡 grounded in `05` |

**Flag:** more than 60% of the return is exit-driven (rule 3, `GEN-08`). The exit itself leans on an exit cap below going-in (`EQUITY-06`), levered through floating bridge debt (`GEN-07`). All three members of the financing-story family fire together (§5). The renovation and rent thesis is a real operational leg, but it is the undisclosed one. What *is* disclosed is the compression.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range | `02` aggressive threshold | Read |
|---|---|---|---|---|
| Acquisition | 2% (base not stated) | 1–2% of equity, or 0.5–1.5% of purchase price | >2.5% of equity or >2% of price | Top of range if on equity. **Above the price-based range and at the aggressive line** if on purchase price 🟡 |
| Asset management | 1.5% annual (base not stated) | 1–2% of equity raised, annual | >2.5% | In range 🟢. ≈$750k/yr, ≈$3.75M over the hold if on the $50M raise 🟡 |
| Disposition | 1% (of sale price, per `02` convention; not confirmed) | 0.5–1% of sale price | >1.5% | Top of range 🟢. Verify no double-charge with the brokerage commission |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | >30%, pref <6%, or no pref | In range 🟢 |
| Catch-up | **Not stated** | — | 100% catch-up is the aggressive lever (`EQUITY-03`) | Gap |
| Loan placement / financing | **Not stated** | 0.5–1.5% of loan, per event | >2% | Gap. A bridge loan is a financing event; this fee is common on debt-financed deals |
| Refinance | **Not stated** | 0.5–1% of new loan | >1.5% | Gap. Relevant if bridge debt is refinanced before exit |
| Construction management | **Not stated** | 3–5% of hard costs | >6% | Gap. Interior-renovation plans commonly carry it (`02`: "heavy value-add") |
| Investor relations / admin / K-1 | **Not stated** | 0.1–0.5% of equity, or $1–3k/LP/yr | >$5k/LP | Gap |
| Property management (affiliate?) | **Not stated** | — | Affiliate stacking (`GEN-06`) | Gap |

**Gross-to-net drag: ≈464 bps/yr** (`scripts/fee_drag_calculator.py`, 16% gross, 5-yr hold, 20% carry over an 8% simple pref, 2% acquisition / 1% disposition / 1.5% annual AM; undisclosed fees passed as 0):
- Recurring (asset management): 150 bps
- One-time (acquisition + disposition, spread over 5 years): 60 bps
- Promote: 254 bps (GP ends with 20.0% of total profit)
- **Estimated net LP IRR ≈ 11.36%** if the 16% is gross.

**ASSUMED inputs (each is a §6 gap):**
- **Catch-up = 100%** 🔴 (not disclosed; the bracketing run at 0% catch-up gives 369 bps drag and ≈12.31% net, GP at 12.7% of profit).
- **Fee bases = % of equity** 🔴. If acquisition is 2% of purchase price and disposition 1% of sale price, at an illustrative price ≈3× equity, one-time drag rises to 192 bps and total drag to **≈596 bps** (≈10.04% net).
- **Undisclosed fees = 0** (loan placement, refi, construction management, admin, affiliate property management). Each one charged widens the drag above these figures.

**If the 16% is already net to LP**, the asset has to produce roughly **21.3% gross** to deliver it through this stack (≈530 bps of drag). That's a materially harder operating bar, and it sharpens the question of whether the figure is gross or net.

**Finding:** the disclosed headline fees are individually in-market. The total drag can't be pinned to a single number because the catch-up, the fee bases, and every financing / construction / admin / affiliate fee are undisclosed. The defensible range is ≈370–600 bps/yr, centered on ≈464.

---

## 5. Red Flags

**RED**
- **`EQUITY-06` Aggressive exit cap (5.0% exit vs 5.5% going-in) 🟢.** Assumes the market pays a 10% higher price per dollar of NOI in 5 years. That compression is baked into the headline before any renovation premium is earned. LP exposure: at a flat exit the illustrative LP IRR falls to ≈10–13% (§2), and if the 16% is gross, the net falls below the 8% pref. → `Q-EXIT-01`
- **`GEN-08` Exit-dependent IRR 🟡.** About 60–73% of projected profit arrives at the exit (§3). Clearing 60% at exit would require interim yields above `01`'s stabilized range from year one. LP exposure: the return is a future-sale bet on cap rates in year 5, not income. → `Q-DS-01`
- **`GEN-07` Financing story 🟡.** A 16% levered claim against a ≈5% unlevered, mostly-income NPI baseline (`05`) leaves ≈11 points to leverage plus assumed appreciation. Here the leverage is floating-rate bridge debt with no disclosed hedge or term. LP exposure: if rates stay elevated or credit tightens, debt service compresses distributions and the exit-cap bet carries the whole return. → `Q-DS-02`
- **Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` all fire. This deal is a financing story** as underwritten. The operational leg (renovate, raise rents) is plausible in kind but undisclosed in substance (`GEN-15`, `GEN-17` below).
- **`GEN-05` / `GEN-14` "30% IRR track record," as presented 🟡.** The basis is unstated: gross or net, project-level or LP-level, realized or marked. A 30% figure is about double `01`'s realized value-add cluster (12–15% net), which is consistent with a project-level and/or unrealized figure, though not proof of one. LP exposure: until restated as net-to-LP on realized exits, this is **no validated track record**. The `03` notes treat a GEN-05 + GEN-14 pairing as a RED cluster. → `Q-GP-02`

**YELLOW–RED**
- **`GEN-15` Missing financials 🟢.** No rent roll, no T-12, no debt terms (LTV, rate, cap, maturity). LP exposure: the operational leg and the debt can't be underwritten, which is the absence the financing-story finding can't be resolved without. `GEN-12` (T-3/T-6 cherry-picking) can't be assessed, because no trailing financials of any length were provided (subsumed here). → `Q-RISK-03`
- **`GEN-16` (partial) Fee / waterfall disclosure 🟢.** Headline fees and waterfall type are given. The catch-up, pref mechanics, clawback, fee bases, and financing / construction / admin / affiliate fees are not. Read at the YELLOW end because the headline stack is present. LP exposure: drag is a ≈370–600 bps range rather than a number (§4). → `Q-FEE-01`

**YELLOW**
- **`GEN-11` No distribution schedule 🟢.** A 16% IRR with no distribution timing hides how back-loaded the return is. The 16%/2.0x pair already implies modest interim yield (§2). → `Q-DIST-01`
- **`GEN-13` No sensitivity or downside case 🟢** (none in what was shared). Single-point pro forma on a cap-rate-dependent deal. → `Q-DS-03`
- **`GEN-17` Essential multifamily value-add disclosures absent 🟢.** Of `01`'s list (rent roll, T-12, exit-cap sensitivity, debt structure and maturity, refi assumptions, track record on prior multifamily *exits*), only the exit cap itself is disclosed, without sensitivity. → `Q-RISK-03`, `Q-EXIT-01`, `Q-RISK-01`, `Q-GP-02`

**Probed, not fired** (term undisclosed. Each is a must-ask, not a finding):
- **`GEN-10` Rate-cap expiry.** Floating bridge debt with no rate cap disclosed at all. This is the 2022–24 multifamily-syndication failure pattern; the cap's expiry date is the trigger. Not fired because no cap term is stated, but it is the highest-priority debt question. → `Q-RISK-02`
- **`GEN-09` Debt maturity inside the hold.** Hold is stated (5 yrs); maturity isn't. A bridge loan's usual term is not this loan's maturity. → `Q-RISK-01`
- **`EQUITY-07` Refi-dependent plan.** No refi plan is stated, so not fired. Probe whether exit or capital return assumes a takeout of the bridge loan before sale. → `Q-EXIT-02`
- **`EQUITY-01` / `EQUITY-02` American waterfall, clawback not stated.** The 20% promote is in-range, not high. For a single-asset deal (🟡, 280 units read as one property), the cross-deal risk is limited. It becomes live if the "280 units" is a multi-property portfolio, or if promote is paid on interim/refi distributions before capital is returned. → `Q-FEE-03`
- **`EQUITY-03` Catch-up rate** not stated. The §4 drag assumes 100%. → `Q-FEE-03`
- **`EQUITY-05` Pref cumulative / compounding** not stated. → `Q-FEE-04` (`EQUITY-04` does not fire: the 8% pref meets the ≥6% norm.)
- **`GEN-01` GP co-invest** not stated. → `Q-GP-01`
- **`GEN-06` Affiliate fee stacking** (property management, construction management, loan placement). Providers not disclosed. → `Q-FEE-02`
- **`GEN-18` Rent-growth assumption vs submarket supply.** The business plan is rent-driven, and the submarket isn't named. → `Q-MKT-01`
- **`GEN-02` Regulatory / litigation history.** Sponsor not named. → `Q-GP-03`

*Pasted-text directives: none found in the deal description.*

---

## 6. Missing Disclosures

Against `01` (multifamily value-add essential disclosures) and `02` (equity-syndication fee and waterfall inventory):

**Core underwriting (`01`)**
- Rent roll (current in-place rents, occupancy, loss-to-lease)
- T-12 actuals (not T-3/T-6)
- Exit-cap sensitivity (IRR at 5.5% and 6.0%)
- Renovation premium per unit, renovation budget and scope as an LP-level number (cost per unit, units to renovate, timeline). The operator-level scope is the GP's diligence, not the LP's.
- Purchase price, sources and uses, total capitalization
- **Debt structure:** loan amount / LTV, index and spread, rate-cap strike / term / replacement cost, maturity, extension options and their conditions (DSCR / debt-yield tests), recourse, prepayment
- Refi assumptions (any planned takeout of the bridge loan before sale)
- GP track record on **prior multifamily exits**, realized, net-to-LP

**Structure and fees (`02`)**
- Whether the 16% / 2.0x is gross or net to LP
- Pref: cumulative vs non-cumulative, simple vs compounding
- Catch-up rate; any split tiers above the first 80/20
- Clawback (and whether escrowed or guaranteed)
- Fee bases: acquisition (equity vs price), asset management (equity raised vs invested), disposition (sale price assumed)
- Loan placement, refinance, construction management, admin / IR / K-1 fees
- Affiliated service providers and their fees
- Distribution schedule and frequency

**Investor terms**
- Minimum investment, capital-call provisions, LP liquidity / transfer terms, K-1 timing
- Sponsor identity (needed for any background check)
- GP co-invest amount and terms

**ASSUMED in this screen** (every one is a gap above): 100% catch-up; fee bases on equity; 0 for every undisclosed fee; 55/65/75% LTV in §2–3; level interim distributions; 16% treated as LP-level in the §2 scenarios.

---

## 7. GP Alignment

- **Co-invest:** not stated. Alignment is asserted until the GP names a cash amount on pari-passu terms (`GEN-01` probe). A fee waiver or "sweat equity" doesn't count.
- **Track record:** **unverified.** "30% IRR across prior deals" has no stated basis (gross vs net-to-LP, project vs LP level, realized vs marked) and no deal count or vintages. Treat it as no track record until restated as **realized, net-to-LP** IRR and multiple, deal by deal, including losers, with specific attention to multifamily exits (`GEN-05`, `GEN-14`).
- **Waterfall alignment:** the 8% pref and 20% promote are market-standard (`02`). With a 100% catch-up the GP still takes 20% of total profit and the pref governs only timing. Without one, the LP keeps ≈87% of profit at the projected return (§4). The American structure on a single asset is standard in retail RE. Clawback matters only if promote can be paid before full capital return.
- **Fees paid regardless of outcome:** asset management (≈$3.75M over the hold if on equity raised) and acquisition (≥$1.0M at close) are earned whether or not the exit-cap bet pays. The disposition fee is earned on any sale, including a forced one. This is in-market, but it means the GP's fee income is insensitive to the very assumption the LP return depends on.
- **Affiliate fees:** unknown. The property manager and construction manager could be GP affiliates (`GEN-06` probe).

---

## 8. Questions for the GP

**Must-ask** (in priority order; bad-answer signal from `04`):

| ID | Question | Bad-answer signal (the dodge) | Flag |
|---|---|---|---|
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress." The IRR breaks at a flat exit cap. No sensitivity offered. | `EQUITY-06` |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR. "Real estate always appreciates." The IRR falls below the pref at a flat exit. | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression: what is the unlevered, in-place return?" | Treats the levered IRR as the only figure. "Leverage is just how the deal works." | `GEN-07` |
| `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity. Extension cost not modeled. "Rates should be lower by then." (No cap at all is worse.) | `GEN-10` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold. "We'll refinance" with no terms. No plan if the refi market is shut. | `GEN-09` |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return requires a refi at lower rates. No fallback. "The refi market will reopen." | `EQUITY-07` |
| `Q-DS-03` | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | A single-point pro forma. "We underwrite conservatively" with nothing to show. The bear case is still a gain. | `GEN-13` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Offers only project-level or GP-level IRR. "Most deals are still performing." Can't separate realized from unrealized. (Here: re-quotes the 30% with no basis.) | `GEN-05`, `GEN-14` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only. Rent roll withheld. "The financials are confidential until you commit." | `GEN-12`, `GEN-15` |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" (Add: "Is the 16% / 2.0x net to LP after all fees and promote?") | "Standard market fees." A partial list. "The PPM has it" without producing it. Fees surface only after commitment. | `GEN-16` |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" (Also: catch-up rate, and whether promote can be paid on interim/refi distributions.) | Deal-by-deal with high promote and no clawback. Can't explain the catch-up. "You get paid when we get paid." | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Non-cumulative. Pref below 6% or absent. | `EQUITY-04`, `EQUITY-05` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers. Affiliate fees undisclosed. No benchmark offered. | `GEN-06` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment." Co-invest is a fee waiver, not cash. A token amount on better terms. | `GEN-01` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material." Blames the LP or regulator. A search surfaces something they didn't disclose. | `GEN-02` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level or "Sun Belt" optimism standing in for submarket data. "Rents always go up here." No supply pipeline acknowledged. | `GEN-18` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones. An IRR with no timing. | `GEN-11` |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop." "We'll try to accommodate." (An honest "there is none" is a good answer.) | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period. Punitive dilution buried in the docs. (More relevant than usual: floating bridge debt is how 2022–24 capital calls arose.) | — |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can." A history of extensions. | — |
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat. "We're lean and efficient." | `GEN-04` (not fired) |

---

## 9. Diligence Checklist

Third-party verification still needed, independent of anything the GP says:

- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, tiers, clawback, interim-promote rules), pref mechanics, every fee and its base, affiliate arrangements, capital-call and dilution provisions, transfer restrictions.
- [ ] **Loan documents / term sheet:** loan amount, index and spread, maturity, extension options and their tests, rate-cap strike / expiry / counterparty, cap-replacement escrow requirements, recourse and carve-outs.
- [ ] **Lender reference:** confirm the loan terms directly, and the sponsor's history with that lender (extensions, modifications, defaults).
- [ ] **Background / regulatory:** SEC, FINRA BrokerCheck, and state securities-regulator searches on the sponsor entity and principals. Court-records search for investor litigation, bankruptcies, foreclosures.
- [ ] **Track-record verification:** a deal-by-deal list of prior syndications with acquisition and exit dates, realized LP distributions, and net-to-LP IRR / multiple. Ask for references from LPs in exited *and* troubled deals.
- [ ] **Comps:** independent sales comps supporting a 5.0% exit cap for a renovated asset in this submarket, and rent comps for renovated units supporting the premium.
- [ ] **Appraisal / third-party valuation** at acquisition, compared against the purchase price.
- [ ] **Rent roll and T-12:** reconcile to bank statements or the lender's underwriting where possible.
- [ ] **Sources and uses:** reconcile the $50M raise (≈$178.6k/unit) to purchase price, renovation budget, reserves, fees, and closing costs. Back out actual leverage.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The terms are ordinary: an 8% pref, a 20% promote, in-market headline fees, and a 16% target inside `01`'s value-add range. The deal clears the VNQ comparator plus illiquidity hurdle comfortably *if the sponsor's exit cap holds*. The problem is what produces the 16%. The sponsor's own numbers put roughly two-thirds of the profit at exit (`GEN-08`). They underwrite that exit at a cap rate 50 bps *below* purchase (`EQUITY-06`), and they lever it with floating-rate bridge debt whose hedge and maturity aren't disclosed (`GEN-07`). That is a financing story, and it has the same shape as the 2022–24 multifamily syndications that ended in capital calls when rate caps expired into a frozen refi market. Enough is disclosed to read the core return story (renovate, raise rents, sell at a lower cap rate on bridge leverage), so this is a merits verdict rather than "as presented." The missing debt and operating data become conditions.

**Biggest swing factor:** the exit cap rate. Moving from 5.0% to a flat 5.5% costs roughly 3.4–5.7 IRR points (illustrative across 55–75% LTV). If the 16% turns out to be gross, the flat-exit net drops to ≈7.7%, below the 8% pref and below the illiquidity hurdle.

**Conditions (each must be met; failing #1 or #2 converts this to a Pass):**
1. The sponsor shows **net-to-LP IRR ≥ the 8% pref at a 5.5% (flat) exit cap**, and still clears the ~300–400 bps illiquidity hurdle over VNQ (≈8.0–8.9% net) on the same basis (`Q-EXIT-01`, `Q-DS-01`, `Q-DS-03`).
2. **Debt terms survive the plan:** a rate cap in place through maturity (or a funded replacement reserve), and maturity plus *unconditional or realistically attainable* extensions reaching past year 5 (`Q-RISK-02`, `Q-RISK-01`, `Q-EXIT-02`).
3. **The 16% / 2.0x is confirmed net to LP**, and the full fee schedule is produced: catch-up, fee bases, financing / construction / admin / affiliate fees (`Q-FEE-01`, `Q-FEE-03`, `Q-FEE-02`).
4. **The track record is restated as realized, net-to-LP**, deal by deal, including multifamily exits (`Q-GP-02`). An answer that re-quotes the 30% without a basis is the dodge.
5. **Rent roll, T-12, and an independent background check** are provided and clean (`Q-RISK-03`, `Q-GP-03`).

**Who it suits:** an LP who can lock capital for 5+ years with no liquidity, holds this as a sized single-asset position inside a diversified allocation, and can absorb a bear case that impairs principal (illustratively 0.7–1.0x at 65–75% LTV under a 6.0% exit and a 10% NOI miss). It doesn't suit anyone counting on the interim distributions for income, since those are the first thing floating-rate debt service compresses.

**What would have to be true:** cap rates for renovated Sun Belt multifamily are at or below 5.0% in year 5; the renovation premiums land on schedule in a submarket without a supply overhang; the floating-rate debt is hedged through the hold; and the sponsor's realized net-to-LP record supports executing all three.
