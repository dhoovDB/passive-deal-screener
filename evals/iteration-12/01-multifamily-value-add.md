# Eval fixture 01
*Iteration-12 run 1, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 d303930f7049 (LF).*

# Passive Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M equity)

**Verdict: Pursue with conditions.** The headline return rests on a 50 bps exit-cap compression (5.5% in, 5.0% out) plus floating-rate bridge debt. That is a financing story until the GP shows the deal still clears the 8% pref at a flat exit cap and that the debt cannot mature, or lose its rate cap, before the 5-year exit.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations, rent increases) | 🟢 stated |
| Deal type | Equity syndication (single asset) | 🟢 stated |
| Sponsor | Not stated | — |
| Geography | "Sun Belt". Metro and submarket not stated | 🟢 / gap |
| Minimum investment | Not stated | — |
| Hold | 5 years | 🟢 stated |
| Raise | $50M equity, 280 units (≈$178.6k of equity per unit) | 🟢 stated / arithmetic |
| Purchase price, loan amount, LTV | Not stated | — |
| Claimed return | 16% IRR / 2.0x equity multiple. **Net-to-LP or gross: not stated** | 🟢 stated / gap |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal). Catch-up, clawback, cumulative/compounding: not stated | 🟢 / gap |
| Caps | Going-in 5.5%, underwritten exit 5.0% | 🟢 stated |
| Debt | Bridge, floating rate. Maturity, extensions, rate cap, spread: not stated | 🟢 / gap |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Bases (equity vs price) not stated | 🟢 / gap |
| Track record | "30% IRR track record across prior deals". Basis not stated | 🟢 claim / 🔴 unverified |

Against the `01` baseline for value-add multifamily (5–7 yr hold; 14–18% target net IRR, realized closer to 12–15% blended; 1.5–2.0x multiple), the 16% / 2.0x sits inside the *marketing* range, above the *realized* band, and at the top of the multiple range. 🟢

---

## 2. Return Stress-Test

**Internal consistency check (🟢 arithmetic on stated figures).** A 2.0x multiple paid entirely at year 5 is a 14.9% IRR. Reaching 16% needs interim distributions of ≈5.3% of equity per year if they are level. That sits inside the `01` stabilized cash-on-cash range of 5–8%, so the 16% / 2.0x pair is plausible. It also means the GP is projecting stabilized-level distributions from year 1 on a deal still under renovation (🟡). A back-loaded schedule would need *more* total interim cash to hit 16%.

**Swing assumptions:** (1) exit cap, (2) rent growth / renovation premium realization, (3) floating-rate cost and the bridge maturity / refi. Leverage is not disclosed, so the scenarios below bracket it at an assumed 60% and 70% exit LTV. **🔴 These LTVs are assumed and are illustrative only. They are not a basis for a decision.** The scenarios hold the stated NOI path and interim cash constant and vary only the exit cap.

| Scenario | Exit cap | Change in exit value vs underwritten | Deal IRR / multiple @ 60% LTV 🔴 | @ 70% LTV 🔴 |
|---|---|---|---|---|
| Bull | 4.75% | +5.3% | ≈18.6% / 2.23x | ≈19.4% / 2.30x |
| **Base (GP)** | **5.0%** | — | **16.0% / 2.0x** | **16.0% / 2.0x** |
| Bear: flat exit cap | 5.5% (= going-in) | −9.1% | ≈10.8% / 1.61x | ≈8.8% / 1.47x |
| Severe bear | 6.0% (+50 bps over going-in) | −16.7% | ≈5.5% / 1.28x | ≈0.8% / 1.04x |

Just holding the exit cap at the purchase cap takes 5–7 points off the IRR (🟡, direction certain, magnitude depends on leverage). Rent growth and the debt-cost path are not modeled because neither is disclosed. Both work in the same direction as the exit cap in a bear case.

**Net-to-LP vs comparator (`scripts/benchmark_comparator.py`, VNQ 4.92% 10yr, 5-yr lock-up → illiquidity hurdle ~300–400 bps):**

The deal does not say whether 16% is net or gross, so both readings are shown. Rule: never compare gross to gross. **The GP must state the net-to-LP figure.**

| Reading | Net-to-LP IRR | Premium over VNQ | Over 10yr Treasury (5.18%) | Read |
|---|---|---|---|---|
| 16% is already net-to-LP | 16.0% | ≈1108 bps | ≈1082 bps | Clears comfortably |
| 16% is gross (fee stack from §4 applied, 100% catch-up assumed) | ≈11.4% | ≈644 bps | ≈618 bps | Clears |
| Gross reading + flat 5.5% exit @ 60% LTV 🔴 | ≈6.9% | ≈194 bps | ≈168 bps | **Fails** the ~300–400 bps hurdle and sits below the 8% pref |
| Gross reading + flat 5.5% exit @ 70% LTV 🔴 | ≈5.2% | ≈24 bps | ≈−2 bps | **Fails**: roughly a risk-free return for 5 years of illiquid, levered, single-asset risk |

At the GP's own assumptions the deal clears the lock-up hurdle under either reading. With the exit cap held flat, and if the 16% is gross, it fails. The premium over VNQ pays for illiquidity. It does not pay for an exit-cap bet. Dispersion (`05` → Preqin note) and single-asset concentration both raise the premium an LP should demand above the ~300–400 bps floor.

---

## 3. Where LP Returns Come From

- **Exit-dependent: >60% of profit from terminal value (🟡 inferred → `GEN-08`).** At level interim distributions of ≈5.3% per year, ≈0.27x of the 1.0x profit is cash flow and **≈0.73x (≈73%) comes from the sale**. Even at the top of the `01` cash-on-cash range (8% every year from year 1, generous for a renovation deal), the exit still supplies ≈60% of profit. On the figures given, this is an exit bet.
- **The exit leans on cap compression (🟢 → `EQUITY-06`).** Underwriting a 5.0% exit against a 5.5% purchase cap adds +10% to exit value on the same NOI. With leverage, that value change multiplies at the equity level. It accounts for ≈23–30% of underwritten exit equity at 60–70% LTV (🔴 LTV assumed).
- **Unlevered overlay (`05` → NCREIF NPI).** Unlevered institutional real estate returned ≈5.00% over the trailing four quarters, almost entirely income (residential 5.3% for 2025). A 16% levered IRR means ≈11 points come from leverage, assumed rent growth, and cap compression rather than in-place operations. The renovation/rent-raise plan is a real operating thesis. **But the deal has not shown how much of the 16% that thesis delivers before compression and leverage are added (🟡 → `GEN-07`).**
- **Read:** `GEN-07` + `GEN-08` + `EQUITY-06` fire together, which `03` calls the financing-story cluster. The return is mostly a bet on Sun Belt cap rates at exit and on the floating-rate debt staying serviceable. In-place income is a small part of it.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range | Read |
|---|---|---|---|
| Acquisition | 2% (base not stated) | 1–2% of equity, or 0.5–1.5% of purchase price | Top of range on equity. **On purchase price it is above typical and sits at the >2% aggressive line**, and on a levered price it is a multiple of 2% of equity 🟡 |
| Asset management | 1.5% annual (base not stated) | 1–2% of equity raised, annual | In range. Ask whether it is charged on equity raised or invested capital |
| Disposition | 1% (base not stated) | 0.5–1% of sale price | Top of range. Verify it doesn't double-charge alongside brokerage commission |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range |
| Catch-up | Not stated | 50 / 80 / 100% common | Gap. Moves drag by ~95 bps (below) |
| Loan placement (bridge debt) | Not stated | 0.5–1.5% of loan | Gap. Passed as 0 |
| Refinance fee | Not stated | 0.5–1% of new loan | Gap. Passed as 0 (relevant if bridge is refinanced) |
| Construction management (interior renovation) | Not stated | 3–5% of hard costs | Gap. Passed as 0 |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity, or $1–3k/LP | Gap. Passed as 0 |
| Affiliate property management | Not stated | — | Gap (`GEN-06`) |

**Gross-to-net drag (`scripts/fee_drag_calculator.py`, 16% gross, 5-yr hold, 20% carry over 8% hurdle, 2% acq, 1% disp, 1.5% AM, admin and other undisclosed fees passed as 0):**

**≈464 bps/yr total drag → ≈11.4% net-to-LP**, *if* 16% is a gross figure.
- Recurring fees 150 bps · one-time fees 60 bps · promote 254 bps.
- **Catch-up ASSUMED at 100% (not disclosed; §6 gap).** With no catch-up, drag falls to ≈369 bps (≈12.3% net). The undisclosed catch-up term alone is worth ~95 bps/yr to the LP.
- This is a **floor**: every undisclosed fee above was passed as 0, and the calculator treats acquisition and disposition fees as a percent of equity. If they are charged on purchase/sale price, which is larger than equity on a levered deal, the real drag is higher. 🟡
- If the 16% is already net-to-LP, this drag is already inside it. The deal doesn't say which, and that is the first question (§8).

---

## 5. Red Flags

**RED**

- **`EQUITY-06` (aggressive exit cap). 🟢** Exit 5.0% < going-in 5.5% builds 50 bps of unproven compression into the headline IRR. LP exposure: holding the cap flat cuts exit value 9.1% and the IRR by roughly 5–7 points (§2).
- **`GEN-08` (exit-dependent IRR). 🟡** ≈73% of projected profit comes from the sale at level distributions, and ≥60% even at the top of the `01` cash-yield range. LP exposure: the return arrives as one terminal event priced off a cap-rate assumption.
- **`GEN-07` (financing story disguised as an asset story). 🟡** Return ≈16% levered vs ≈5% unlevered NPI baseline, plus stated cap compression and floating bridge debt. LP exposure: the return depends on the rate path and on exit pricing, not on the renovation plan alone. **Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` = financing story.**
- **`GEN-05` (GP-IRR vs LP-IRR divergence), paired with `GEN-14` (unrealized-only track record). 🟢 claim / 🟡 basis.** "30% IRR across prior deals" gives no net-vs-gross, project-vs-LP, or realized-vs-marked basis, and it runs ≈2x the `01` realized band for this class (12–15%). LP exposure: there is no validated LP-outcome record until restated. Treated as RED until `Q-GP-02` produces realized net-to-LP figures.

**YELLOW–RED**

- **`GEN-15` (missing financials). 🟢** No rent roll, T-12, or complete debt terms. LP exposure: neither the in-place NOI nor the rent-raise thesis can be checked.
- **`GEN-16` (incomplete fee / waterfall disclosure). 🟢** Headline fees are given. Catch-up, clawback, pref mechanics, fee bases, loan placement, construction management, and admin are not. LP exposure: drag is a floor estimate (§4), and the ~95 bps catch-up swing is unpriced.

**YELLOW**

- **`GEN-11` (J-curve not disclosed). 🟢** IRR with no distribution schedule. LP exposure: §2 shows the 16% / 2.0x pair implies stabilized-level cash from year 1. If distributions are actually back-loaded, the return is even more exit-weighted.
- **`GEN-13` (no sensitivity / downside case). 🟡** Single-point projection with no exit-cap or rent sensitivity offered. Paired with `EQUITY-06`, this is sharper than either flag alone.
- **`GEN-17` (essential category disclosure absent). 🟢** The `01` value-add multifamily essentials are missing: exit-cap sensitivity, debt structure and maturity, refi assumptions, and track record on prior *multifamily exits*.

**Probed, not fired (stated facts insufficient; routed to must-asks)**

- **`GEN-10` (rate cap expiry).** Floating bridge debt is stated. Whether a cap exists and when it expires is not. This is the 2022–24 failure pattern, so it is a must-ask (`Q-RISK-02`), not a fired flag.
- **`GEN-09` (maturity inside hold) and `EQUITY-07` (refi dependence).** Hold is stated, loan maturity is not. A bridge loan's usual term is not this loan's maturity, and no refi plan is stated, so both are probed via `Q-RISK-01` / `Q-EXIT-02`.
- **`EQUITY-01` / `EQUITY-02` (deal-by-deal waterfall / no clawback).** American waterfall is stated, but the 20% promote is in range, not high. On a single-asset deal the cross-deal risk `EQUITY-01` targets is largely absent. What remains is whether promote is paid before LP capital is fully returned, and whether a clawback exists. Probed via `Q-FEE-03`.
- **`EQUITY-03` (100% catch-up).** Catch-up not stated. Probed via `Q-FEE-01` / `Q-FEE-03`.
- **`EQUITY-05` (non-cumulative pref).** Not stated. Probed via `Q-FEE-04`. (`EQUITY-04` does not fire: the 8% pref is above the 6% floor.)
- **`GEN-01` (zero co-invest), `GEN-06` (affiliate fees), `GEN-12` (T-3/T-6 only), `GEN-02` (regulatory/litigation).** No disclosure either way. Probed.
- **`GEN-18` (rent growth in oversupplied submarket).** The plan depends on raising rents, but the submarket and its supply pipeline are not named. Probed via `Q-MKT-01`.

---

## 6. Missing Disclosures

Against the `01` value-add multifamily essentials and the `02` equity-syndication fee inventory:

- **Return basis:** whether 16% / 2.0x is net-to-LP or gross/project-level.
- **Debt:** loan amount / LTV, index and spread, maturity date, extension options and tests, **rate cap (strike, term, expiry, replacement-cost escrow)**, refi assumptions.
- **Financials:** rent roll, T-12 actuals, purchase price / basis per unit.
- **Underwriting:** rent-growth and renovated-unit premium assumptions, exit-cap sensitivity, downside case, projected distribution schedule / cash-on-cash by year.
- **Waterfall:** catch-up rate, clawback, cumulative vs non-cumulative pref, simple vs compounding, whether promote is paid on interim/refi distributions before capital is returned.
- **Fees:** bases for acquisition, asset management, and disposition fees. Loan placement, refinance, construction management, admin/IR. Affiliate service providers and their rates.
- **Market:** metro and submarket, supply pipeline.
- **Sponsor:** identity, GP co-invest (amount, cash, pari passu), track record restated as realized net-to-LP on prior multifamily exits.
- **LP terms:** minimum investment, transfer/liquidity provisions, capital-call provisions, K-1 timing.
- **ASSUMED calculator inputs:** catch-up (100% assumed), plus undisclosed fees passed as 0. Each is a gap, not a fact.

---

## 7. GP Alignment

- **Co-invest: not stated.** Unknown whether the GP has cash at risk alongside LPs, or on what terms. 🔴
- **Track record: unverified.** "30% IRR across prior deals" does not say whether it is gross or net, project-level or LP-level, realized or marked, how many deals it covers, or whether any were multifamily exits. At ≈2x the `01` realized band for the class, treat it as project-level or unrealized until shown otherwise (`GEN-05`, `GEN-14`). Unverified; stated as unverified.
- **Waterfall: in-market on headline terms, open on mechanics.** 8% pref and 20% promote are within `02` norms. American structure on a single asset is standard for retail syndications. The undisclosed catch-up is worth ~95 bps/yr to the LP (§4), and clawback is undisclosed.
- **Fee income regardless of outcome (🟡, assumes fees on equity raised):** 2% acquisition ≈ $1.0M at close, plus 1.5% asset management ≈ $750k/yr ≈ $3.75M over the hold. That is ≈$4.75M before the disposition fee, any affiliate fees, or promote. If the acquisition fee is on purchase price, the close-day fee is larger. Without co-invest, the GP's guaranteed economics are not offset by capital at risk.
- **Affiliate fees: not stated** (property management, construction management, loan placement).

---

## 8. Questions for the GP

**Must-ask**

1. **Is 16% / 2.0x net to LP or gross, and what's the net-to-LP figure?** (Skepticism rule 2; asked via `Q-FEE-01`, `GEN-16`). Bad answer: quotes project-level IRR only; "that's the deal IRR."
2. **`Q-DS-01`** (`GEN-08`, `EQUITY-06`): "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" Bad answer: can't or won't decompose the IRR; "real estate always appreciates"; the IRR falls below the 8% pref at a flat 5.5% exit.
3. **`Q-EXIT-01`** (`EQUITY-06`): "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" Bad answer: "cap rates will compress" with no specific thesis; no sensitivity offered.
4. **`Q-DS-02`** (`GEN-07`): "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" Bad answer: the levered IRR is the only figure; "leverage is just how the deal works."
5. **`Q-DS-03`** (`GEN-13`): "What is the return under a bear case — flat rents, higher exit cap, no refinance?" Bad answer: "we underwrite conservatively" with nothing to show; the bear case is still a gain.
6. **`Q-RISK-02`** (`GEN-10`): "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" Bad answer: cap expires before maturity; extension cost not modeled; "rates should be lower by then."
7. **`Q-RISK-01`** (`GEN-09`): "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" Bad answer: maturity falls inside the 5-year hold; "we'll refinance" with no terms; no plan if the refi market is shut.
8. **`Q-EXIT-02`** (`EQUITY-07`): "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" Bad answer: capital return requires taking out the bridge at lower rates; "the refi market will reopen."
9. **`Q-GP-02`** (`GEN-05`, `GEN-14`): "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Bad answer: repeats the 30% project-level figure; "most deals are still performing"; can't separate realized from marked.
10. **`Q-FEE-03`** (`EQUITY-01`, `EQUITY-02`): "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Bad answer: no clawback and can't explain the catch-up; "you get paid when we get paid." Also ask whether promote is paid on interim or refi distributions before LP capital is returned.
11. **`Q-FEE-04`** (`EQUITY-04`, `EQUITY-05`): "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" Bad answer: the 8% is non-cumulative, or unpaid pref does not carry forward.
12. **`Q-FEE-01`** (`GEN-16`, `EQUITY-03`): "Can you provide the complete fee schedule and the full distribution waterfall?" Include the catch-up rate and the base for each fee. Bad answer: "standard market fees"; "the PPM has it" without producing it; 100% catch-up with no rationale.
13. **`Q-FEE-02`** (`GEN-06`): "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Bad answer: "all arm's-length" without naming providers; no benchmark.
14. **`Q-GP-01`** (`GEN-01`): "How much of your own capital is in this deal, on the same terms as LPs?" Bad answer: "our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms.
15. **`Q-DIST-01`** (`GEN-11`): "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Bad answer: "we'll distribute when the deal supports it"; no year-by-year schedule behind the 16%.
16. **`Q-RISK-03`** (`GEN-12`, `GEN-15`): "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" Bad answer: T-3/T-6 only; "the financials are confidential until you commit."
17. **`Q-MKT-01`** (`GEN-18`): "What submarket supply pipeline and absorption data support the rent-growth assumption?" Bad answer: Sun Belt metro headline standing in for submarket data; "rents always go up here."
18. **`Q-GP-03`** (`GEN-02`): "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" Bad answer: "nothing material"; a search surfaces something undisclosed.
19. **`Q-LIQ-01`**: "What are my options if I need to exit before the hold period ends?" Bad answer: "a secondary market may develop"; a vague promise of liquidity. An honest "there is none" is a good answer.

**Nice-to-ask**

- **`Q-GP-04`** (`GEN-04`): "How have your headcount and deal-monitoring capacity grown alongside AUM?" Bad answer: "we're lean and efficient" as the whole answer; no named asset manager.
- **`Q-DIST-02`**: "When are capital calls expected, and what's the consequence of a missed or late call?" Bad answer: "calls as needed" with no notice period; punitive dilution buried in the docs. Relevant if the bridge requires a paydown or a rate-cap repurchase.
- **`Q-LIQ-02`**: "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" Bad answer: "as soon as we can"; a history of extensions.

---

## 9. Diligence Checklist

- [ ] **PPM / operating agreement:** confirm waterfall mechanics (catch-up, clawback, cumulative/compounding pref, promote on interim distributions), fee bases, and affiliate-fee provisions against the GP's verbal answers.
- [ ] **Lender term sheet / loan agreement:** maturity, extension options and their tests, rate cap agreement (strike, term, expiry), cap replacement escrow, recourse/guaranty terms.
- [ ] **Third-party appraisal and submarket cap-rate comps:** does anything support a 5.0% exit against a 5.5% purchase?
- [ ] **Rent comps for renovated units** in the named submarket, plus the submarket supply pipeline.
- [ ] **T-12 and current rent roll**, reconciled to the going-in 5.5% cap.
- [ ] **Sponsor background and regulatory check:** SEC / FINRA / state securities records and litigation search on principals.
- [ ] **Track record verification:** prior-deal distribution statements or K-1s, and references from LPs in *exited* multifamily deals, to restate the 30% claim as realized net-to-LP.
- [ ] **GP co-invest:** confirm the amount and pari-passu terms in the subscription documents.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** Enough is disclosed to underwrite the core return story (returns, caps, hold, fee headline, waterfall headline, debt type), so this gets a merits verdict, not "insufficient disclosure." On the merits, the deal is a financing story as presented (`GEN-07` + `GEN-08` + `EQUITY-06`). About three-quarters of the projected profit comes from the sale (🟡), and the sale price assumes 50 bps of cap compression (🟢), on floating-rate bridge debt whose maturity and rate cap are not disclosed. Under the GP's assumptions it clears VNQ plus the 5-year illiquidity hurdle easily. With the exit cap held flat at the purchase cap, and on a gross-IRR reading, the LP's net falls to roughly 5–7% (🔴 leverage assumed). That is below the 8% pref and near the 10-year Treasury. The verdict doesn't rest on those assumed numbers. It rests on the GP being unable to show the opposite.

**Biggest swing factor:** the exit cap. Every 50 bps between 5.0% and the purchase cap is worth roughly 5–7 points of IRR at plausible leverage.

**Conditions to move forward (each resolves a fired RED or a must-ask):**
1. The GP states the net-to-LP IRR and shows it still meets or beats the 8% pref at a flat 5.5% exit cap (`Q-DS-01`, `Q-EXIT-01`). If it doesn't, pass.
2. Debt maturity, including extensions, falls at or beyond the 5-year exit, and the rate cap covers through maturity or its replacement cost is budgeted (`Q-RISK-01`, `Q-RISK-02`).
3. The track record is restated as realized net-to-LP returns on exited multifamily deals (`Q-GP-02`).
4. The full waterfall and fee schedule are produced: catch-up, clawback, cumulative pref, fee bases, affiliate fees (`Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`, `Q-FEE-02`).
5. The GP co-invests real cash on pari-passu terms (`Q-GP-01`).

**Who it suits:** an LP who can lock up capital for at least 5 years, accepts single-asset concentration, and knowingly takes a cap-rate-and-rates bet in exchange for an above-band headline. It does not suit an income-seeking LP. The return is back-weighted to the exit.

**What would have to be true:** Sun Belt cap rates for this asset compress about 50 bps from purchase by year 5. Renovated-unit rent premiums materialize on schedule. The floating-rate debt stays covered (capped or affordable) through a maturity that doesn't force a refinance or sale before the planned exit.
