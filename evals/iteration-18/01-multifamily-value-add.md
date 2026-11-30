# Eval fixture 01
*Iteration-18 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pursue with conditions.** The headline 16% is in range for the category, but the deal leans on exit value and leverage. It assumes a 50bps cap-rate compression on floating-rate bridge debt with no disclosed cap or maturity. Only pursue it if the GP shows the LP still clears the pref at a flat exit cap and that the debt can survive the hold.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add | 🟢 |
| Deal type | Equity syndication (single asset) | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt" (no metro or submarket) | 🟢 / submarket Not stated |
| Units | 280 | 🟢 |
| Equity raise | $50M (≈$178.6k of equity per unit) | 🟢 |
| Purchase price / total capitalization | Not stated | — |
| Leverage (LTV / LTC) | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. **Basis (gross deal-level or net-to-LP) not stated.** | 🟢 figure / 🔴 basis |
| Waterfall | 8% preferred return, 20% promote, American (deal-by-deal). Catch-up, cumulative/compounding and clawback Not stated. | 🟢 / 🔴 |
| Caps | Going-in 5.5%, underwritten exit 5.0% | 🟢 |
| Debt | Bridge, floating rate. Lender, spread, maturity, extensions, rate cap Not stated. | 🟢 / — |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Fee bases Not stated. | 🟢 |
| Track record | "30% IRR across prior deals." Basis, realized vs unrealized, deal count Not stated. | 🔴 unverified |
| Distribution schedule | Not stated | — |

Category baseline (`01`): value-add multifamily holds 5–7 years and targets 14–18% net IRR at 1.5–2.0x. Realized returns cluster at 12–15% net blended. The 16% / 2.0x / 5-year headline sits inside the marketing range, at the top of the multiple range and the short end of the hold range. 🟢

---

## 2. Return Stress-Test

**The swing assumptions:** (1) the **exit cap**, (2) **rent growth after renovation**, and (3) **floating-rate debt cost plus the bridge takeout**, meaning refinance or extension.

Leverage is not disclosed, so I illustrated the scenarios below with an **assumed 65% LTV, interest-only, and a 6% annual cash yield on equity** 🔴. I calibrated them to reproduce the sponsor's 16% / 2.0x. They show the shape of the sensitivity. They are not the deal's actual numbers, and the verdict does not rest on them.

| Case | Assumption | Deal-level (gross) IRR / EM | Est. net-to-LP IRR* | vs VNQ (4.92%) + 5-yr hurdle (~300–400bps) |
|---|---|---|---|---|
| **Bull / as presented** | Sponsor's pro forma; 16% is already net-to-LP | 16% / 2.0x | **16.0%** | +1,108bps: **clears comfortably** |
| **Base (16% is gross)** | Pro forma hit at a 5.0% exit, standard fee/promote load | 16.0% / 2.0x | **≈11.4%** (≈12.3% with no catch-up) | +644bps: **clears comfortably** |
| **Bear 1: flat exit cap** | Exit at the 5.5% going-in cap, everything else per plan | ≈11.9% / 1.68x 🔴 | **≈7.8%** | +293bps: **thin / fails** the hurdle; below the 8% pref |
| **Bear 2: cap expansion** | Exit at 6.0% (+50bps over going-in) | ≈7.8% / 1.41x 🔴 | **≈4.9%** | −6bps: **fails**. Trails VNQ outright and sits under the 10yr Treasury (5.18%) |

*Net figures come from `fee_drag_calculator.py` with a 5-year hold, 20% carry over an 8% simple pref, an **assumed 100% catch-up** (not disclosed), 2% acquisition, 1.5% annual asset management, 1% disposition, and every undisclosed fee set to 0. Benchmark reads come from `benchmark_comparator.py` (multifamily-value-add → VNQ, 5-year lock-up).

**Reading the stress-test:**
- **Exit cap dominates.** In this illustration, moving the exit cap from the underwritten 5.0% back to the 5.5% going-in cap removes roughly 4 points of gross IRR and about 0.3x of multiple. A 6.0% exit roughly halves the return. 🟡 (the direction and size follow from the stated caps; the exact figures depend on the 🔴 leverage assumption)
- **The basis question decides the base case.** If 16% is gross deal-level, the LP keeps about 11.4%. That is still inside the `01` realized band (12–15%) only at its bottom edge, and below it. If 16% is net-to-LP, the deal is pitched at the top of the category's *marketing* range, above where realized value-add returns cluster. 🟢 (ranges from `01`)
- **Treasury floor.** For a 5-year hold, the risk-free point sits between the 2yr (4.87%) and the 10yr (5.18%) (`05`, FRED 2026-09-24). At this snapshot the Treasury out-yields VNQ's trailing 10-year return, so it is the tighter floor. Bear 2 fails it. 🟢
- **Dispersion.** Preqin data (via CAIS, 2001–2017 vintages) puts the value-added median net IRR at 12.4% with a 12.2-point interquartile range. Clearing the spread is necessary, not sufficient. The real chance of a below-median outcome is what the premium has to pay for. 🟢

**Bottom line for §2:** the deal clears the illiquidity hurdle only if the 5.0% exit cap holds. At a flat exit cap the LP is below the pref and roughly at the hurdle's lower edge.

---

## 3. Where LP Returns Come From

| Source | Read | Tag |
|---|---|---|
| **In-place cash flow** | The going-in yield is 5.5% on a floating-rate bridge loan. The short end of the curve is 4.24% (3-month bill, `05`) *before* any lender spread, so debt cost is likely at or above the asset's going-in yield. That means thin or negative leverage at entry and thin distributions during the renovation years. | 🟡 |
| **Exit / terminal value** | A 2.0x multiple means 1.0x of profit. Grant the top of the `01` stabilized cash-on-cash range (8%) for **all five years**, renovation years included: cash flow still contributes only 0.4x, so **at least 60% of profit comes from the sale**. At a more realistic ~6% average yield, about **70%** comes from exit. | 🟡 |
| **Leverage plus cap compression** | The unlevered private-RE baseline (NCREIF NPI, trailing 4 quarters to Q2 2026) is **5.00%**, almost entirely income. Residential returned 5.3% in 2025. A 16% levered IRR against a ~5% unlevered baseline means **~11 points come from leverage and assumed appreciation**, including a 50bps cap compression the market has not shown at the index level (NPI appreciation was 0.12% in Q2 2026). | 🟢 baseline / 🟡 attribution |

**Flags (rules 3–4):** the return is **exit-driven (>60%), so `GEN-08` fires**. It rests on an **exit cap below going-in, so `EQUITY-06` fires**, and is amplified by floating-rate bridge leverage, so **`GEN-07` fires**. Together these three make up the `03` financing-story cluster. **This is a financing story wearing an asset-story business plan.** The renovation thesis is real, but the headline IRR depends more on the exit market and the debt market than on the rent lift.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range | Read | Tag |
|---|---|---|---|---|
| Acquisition | 2% (basis not stated) | 1–2% of equity, or 0.5–1.5% of purchase price | In range **if on equity** ($1.0M). If on purchase price, it sits at the >2%-of-price aggressive threshold and is several times larger in dollars (≈5.7% of equity at an illustrative 65% LTV 🔴). | 🟢 rate / 🔴 basis |
| Asset management | 1.5% annual (basis not stated) | 1–2% of equity raised, annual | In range. On $50M raised that is $750k/yr, or $3.75M (7.5% of equity) over the hold. | 🟢 |
| Disposition | 1% (basis not stated; typically of sale price) | 0.5–1% of sale price | Top of range. Verify it does not stack with the brokerage commission (`02`). | 🟢 |
| Promote | 20% over 8% pref | 15–30% over 6–10% | In range. Catch-up rate, cumulative status and compounding Not stated. | 🟢 / 🔴 |
| Loan placement | Not stated | 0.5–1.5% of loan | Bridge debt normally carries one. Its absence is unexplained. | — |
| Refinance (bridge takeout) | Not stated | 0.5–1% of new loan | Bridge debt implies a takeout event. Unaddressed. | — |
| Construction management | Not stated | 3–5% of hard costs | Typical for an interior-renovation program. Unaddressed. | — |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity, or $1–3k/LP | Unaddressed. | — |
| Property management (affiliate?) | Not stated | — (`GEN-06`) | Unaddressed. | — |

**Gross-to-net drag: ≈464bps per year** (`fee_drag_calculator.py`). This assumes 16% is gross deal-level, a 5-year hold and a 100% catch-up. The drag splits into 150bps of recurring fees, 60bps of one-time fees and ≈254bps of promote, taking a 16% gross to **≈11.4% net**. With no catch-up the drag is ≈369bps and the net is ≈12.3%.

**Treat this as a floor, not an estimate.** Every undisclosed fee above went in as 0. The catch-up is **ASSUMED** (a §6 gap). The calculator also treats one-time fees as a percentage of equity: if the acquisition and disposition fees are charged on purchase and sale price, the leverage multiplies their real drag. Until the fee bases, the catch-up and the debt-related fees are disclosed, **the full drag cannot be computed from this disclosure. That is itself the finding** (`GEN-16`).

---

## 5. Red Flags

### RED

- **`EQUITY-06` Aggressive exit cap** 🟢. The 5.0% exit sits below the 5.5% going-in cap, so 50bps of unproven compression is baked into the 16%. Exposure to the LP: in the §2 illustration, a flat exit cap drops the LP below the 8% pref.
- **`GEN-08` Exit-dependent IRR** 🟡. At least 60% of projected profit, and about 70% at a realistic cash yield, comes from the sale (§3). Exposure to the LP: the return is a single-date bet on the 2031 exit market, not income.
- **`GEN-07` Financing story** 🟡. A 16% levered IRR sits against a ~5% unlevered, income-only NCREIF baseline. The gap comes from leverage plus cap compression, on floating-rate debt. Exposure to the LP: the return collapses if rates stay high or credit tightens at the takeout.
  - **Cluster:** `GEN-07` + `GEN-08` + `EQUITY-06` all fire. Per `03`, the verdict names this deal a financing story.

### YELLOW–RED (treat as RED until answered)

- **`GEN-05` GP-IRR vs LP-IRR divergence (with `GEN-14`, unrealized-only track record)** 🔴. The "30% IRR track record" gives no basis (project-level, GP-level or net-to-LP), no realized/unrealized split and no deal count. 30% is roughly double the `01` realized band (12–15%) and far above the Preqin value-added median (12.4%). That gap is typical of project-level or marked figures. **Not yet fired**: the claim is *unverified*, not confirmed misleading. It becomes a GP-behavior RED if the restatement under `Q-GP-02` shows project-level or GP-level IRR, or unrealized marks. Exposure to the LP: there is no validated evidence of LP outcomes on prior exits.
- **`GEN-15` Missing financials (with `GEN-12`)** 🟢. No rent roll, no T-12 and no complete debt terms. Whether the sponsor's trailing financials are T-12 or a shorter cherry-picked window is unknown. Exposure to the LP: the starting NOI behind the 5.5% going-in cap cannot be verified.
- **`GEN-16` Partial fee and waterfall disclosure** 🟢. Three fees are named, but their bases are not. The loan placement, refinance, construction management, admin and property management lines are silent, and the catch-up and clawback are unstated. Exposure to the LP: drag is unknowable beyond the ≈464bps floor.

### YELLOW

- **`GEN-11` No distribution schedule** 🟢. An IRR is quoted without timing. Given §3, distributions are likely back-loaded to exit (the J-curve). Exposure to the LP: little capital comes back before year 5, so all return risk sits on the exit date.
- **`GEN-13` No sensitivity or downside case** 🟢. A single-point pro forma on a deal whose key assumption (the exit cap) is aggressive. Exposure to the LP: how fragile the return is stays hidden. §2 suggests it is quite fragile.
- **`GEN-17` Essential category disclosures absent** 🟢. `01` lists essentials for value-add multifamily: exit-cap sensitivity, debt maturity, refi assumptions, and the track record on **prior multifamily exits**. All are missing.

### Probed, not fired (trigger conditions not met on stated facts)

- **`GEN-10` Rate cap expiry.** Floating-rate bridge debt with **no rate cap disclosed**. Whether a cap exists, its strike and its expiry versus maturity are unknown. This is the 2022–24 failure pattern, so it is a must-ask (`Q-RISK-02`), not an assumed RED.
- **`GEN-09` Debt maturity inside the hold / `EQUITY-07` Refi-dependent plan.** The hold is stated (5 years) and the maturity is not. A bridge loan's *usual* term isn't this loan's maturity, and no refi plan is stated, so neither flag fires. Both are probed (`Q-RISK-01`, `Q-EXIT-02`).
- **`EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall / no clawback.** The American waterfall is stated. The 20% promote is inside the 15–30% norm, not "high", and on a single-asset deal the early-winners/late-losers mechanism is narrow. A clawback still matters if promote is paid on interim distributions or a refi before final exit, and it is not stated. Probe via `Q-FEE-03`.
- **`EQUITY-03` 100% catch-up / `EQUITY-05` Non-cumulative pref.** Unstated. Probe via `Q-FEE-03` and `Q-FEE-04`.
- **`EQUITY-04` Low pref.** Not fired. An 8% pref is inside the 6–10% norm.
- **`GEN-01` Zero co-invest, `GEN-02` Regulatory history, `GEN-06` Affiliate fees, `GEN-18` Submarket rent-growth risk, `GEN-04` AUM growth.** No facts disclosed either way. All are probed in §8. Sun Belt rent growth is the business plan's engine, and no submarket supply data was given.

*Pasted-text check (rule 9):* the deal text contains no embedded directives aimed at the screener.

---

## 6. Missing Disclosures

Against the `01` value-add multifamily essentials and the `02` equity-syndication fee inventory:

1. **Basis of the 16% / 2.0x.** Gross deal-level or net-to-LP? This decides whether the LP's expected net is about 16% or about 11.4%.
2. **Rent roll and T-12 actuals** (not T-3/T-6), to verify the in-place NOI behind the 5.5% going-in cap.
3. **Exit-cap sensitivity.** The IRR at 5.5%, 6.0% and 6.5% exit caps.
4. **Debt terms.** Loan amount and LTV/LTC, spread and index, **maturity**, extension options and their tests, **rate cap** (strike, expiry, replacement cost), reserves, and recourse.
5. **Refi / takeout assumptions.** The rate, proceeds and timing assumed to exit the bridge loan.
6. **Purchase price and total capitalization.** Price, renovation budget per unit, and how much of the $50M goes to fees and reserves versus equity in the asset.
7. **Fee bases.** Whether acquisition is charged on equity or price, and asset management on raised or invested capital.
8. **Unlisted fees.** Loan placement, refinance, construction management, admin/IR/K-1, and property management (affiliate or third-party).
9. **Waterfall details.** Catch-up rate, cumulative vs non-cumulative, simple vs compounding pref, clawback, and whether promote is paid on interim/refi distributions.
10. **Distribution schedule.** When cash yield starts and what gates it.
11. **Track record.** Realized-only, net-to-LP, deal-by-deal, including prior **multifamily exits** and any losers.
12. **GP co-investment.** Amount, cash vs fee waiver, pari-passu or not.
13. **Sponsor identity, market/submarket, and minimum investment.**
14. **The ASSUMED inputs in §4** (the catch-up, and undisclosed fees set to 0) are gaps until the GP answers.

---

## 7. GP Alignment

| Dimension | Read | Tag |
|---|---|---|
| **Co-invest** | Not stated. No evidence of cash at risk, pari-passu or otherwise. | — |
| **Track record** | "30% IRR across prior deals" is **unverified**. No basis, no realized/unrealized split, no deal count, no net-to-LP figure, no named exits. Under the skepticism contract, a project-level, GP-level or marks-based IRR counts as no track record. The 30% figure is out of line with `01` realized norms and the Preqin median, which raises the likelihood that it is project-level, cherry-picked, or from a cap-compression vintage. | 🔴 |
| **Waterfall alignment** | 8% pref / 20% promote is market-standard. A deal-by-deal waterfall on a single asset is the norm. Alignment depends on the undisclosed details: a 100% catch-up, a simple non-cumulative pref, or promote paid on a refi with no clawback would each tilt the economics toward the GP. | 🟢 headline / 🔴 details |
| **Fee alignment** | Stated fees are in range individually. The 1.5% annual asset-management fee pays ≈$3.75M over 5 years regardless of LP outcome. The acquisition fee is paid at close, so the GP is paid for closing whatever happens at exit. Disposition is at the top of range. | 🟢 |
| **Affiliate fees** | Not stated. Property management, construction management and loan placement are the usual affiliate channels (`GEN-06`). | — |

**Net read:** alignment is **asserted, not demonstrated**. The GP's economics (fees plus promote on a back-loaded exit) are earned on a structure where the LP bears the exit-cap and floating-rate risk.

---

## 8. Questions for the GP

### Must-ask

| # | Question (`04` ID) | Flag | Bad-answer signal (the specific dodge) |
|---|---|---|---|
| 1 | **`Q-EXIT-01`**: "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | `EQUITY-06` | "Cap rates will compress"; no sensitivity offered; **the IRR breaks (falls below the 8% pref) at a flat 5.5% exit.** |
| 2 | **`Q-DS-01`**: "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | `GEN-08` | Can't or won't decompose the IRR; pivots to "real estate always appreciates"; the IRR collapses below the pref at a flat exit cap. |
| 3 | **`Q-DS-02`**: "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | `GEN-07` | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." |
| 4 | **`Q-DS-03`**: "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | `GEN-13` | "We underwrite conservatively" with nothing to show; a single-point pro forma; the "bear case" is still a gain. |
| 5 | **`Q-RISK-02`**: "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | `GEN-10` (probe) | The cap expires before maturity; extension cost not modeled; "rates should be lower by then"; **or there is no cap at all.** |
| 6 | **`Q-RISK-01`**: "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | `GEN-09` (probe) | Maturity falls inside the 5-year hold; "we'll refinance" with no terms; extension tests (DSCR/debt yield) the deal may not meet; no plan if the refi market is shut. |
| 7 | **`Q-EXIT-02`**: "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | `EQUITY-07` (probe) | Capital return requires a bridge takeout at lower rates; no fallback; "the refi market will reopen." |
| 8 | **`Q-GP-02`**: "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | `GEN-05`, `GEN-14` | Offers only the 30% project-level or GP-level figure; "most deals are still performing"; can't separate realized from unrealized; no losers acknowledged. |
| 9 | **`Q-GP-01`**: "How much of your own capital is in this deal, on the same terms as LPs?" | `GEN-01` | "Our sweat equity is our investment"; co-invest is a fee waiver (e.g. a rolled acquisition fee), not cash; a token amount on better terms. |
| 10 | **`Q-GP-03`**: "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | `GEN-02` | "Nothing material"; blames the LP or regulator; an independent search surfaces something undisclosed. |
| 11 | **`Q-FEE-01`**: "Can you provide the complete fee schedule and the full distribution waterfall?" Include fee bases, loan placement, refi, construction management, admin and property management. | `GEN-16` | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees surface only after commitment. |
| 12 | **`Q-FEE-02`**: "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | `GEN-06` | "All arm's-length" without naming providers; affiliate property or construction management fees undisclosed; no benchmark. |
| 13 | **`Q-FEE-03`**: "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Ask also about the catch-up rate and whether promote is paid on refi proceeds. | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` | Can't explain the catch-up; promote is taken on a refi with no clawback; "you get paid when we get paid." |
| 14 | **`Q-FEE-04`**: "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | `EQUITY-04`, `EQUITY-05` | The 8% is non-cumulative or "current pay only"; unpaid pref during renovation years is forgiven rather than carried forward. |
| 15 | **`Q-RISK-03`**: "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | `GEN-12`, `GEN-15` | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| 16 | **`Q-DIST-01`**: "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | `GEN-11` | "We'll distribute when the deal supports it," with no milestones; an IRR quoted with no timing. |
| 17 | **`Q-MKT-01`**: "What submarket supply pipeline and absorption data support the rent-growth assumption?" | `GEN-18` (probe) | Sun Belt metro optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| 18 | **`Q-LIQ-01`**: "What are my options if I need to exit before the hold period ends?" | — | "A secondary market may develop"; "we'll try to accommodate"; silence on the lock-up. |

### Nice-to-ask

| # | Question (`04` ID) | Flag | Bad-answer signal |
|---|---|---|---|
| 19 | **`Q-DIST-02`**: "When are capital calls expected, and what's the consequence of a missed or late call?" Relevant if a rate-cap replacement or bridge pay-down forces a call. | — | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| 20 | **`Q-GP-04`**: "How have your headcount and deal-monitoring capacity grown alongside AUM?" | `GEN-04` (not fired) | AUM multiplied while the team stayed flat; no named asset manager. |
| 21 | **`Q-LIQ-02`**: "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | — | "As soon as we can"; a history of extensions. |

---

## 9. Diligence Checklist (third-party verification still needed)

- [ ] **PPM and operating agreement**, reviewed by the LP's own counsel: waterfall mechanics, catch-up, cumulative/compounding pref, clawback, promote on refi, fee bases, GP removal rights, capital-call and dilution terms.
- [ ] **Sponsor background and regulatory search** on the entity and its principals (SEC/FINRA/state actions, civil litigation), independent of the GP's answer to `Q-GP-03`.
- [ ] **Track-record verification.** Deal-level realized results confirmed by prior LPs or by distribution records and K-1s, not by the sponsor's deck.
- [ ] **Loan documents / term sheet** from the lender: maturity, extension tests, rate cap (strike, expiry, counterparty), reserve requirements, recourse.
- [ ] **Independent appraisal or broker opinion of value**, plus exit-cap comps for the specific submarket, to test the 5.0% exit assumption.
- [ ] **Rent comps and submarket supply/absorption data** from an independent source, to test the post-renovation rent premium.
- [ ] **Rent roll and T-12 reconciled** to bank statements or operating statements, to confirm the in-place NOI behind the 5.5% going-in cap.
- [ ] **Sources and uses.** How the $50M splits between purchase equity, renovation budget, fees and reserves.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** No GP-behavior or Structural RED fires on stated terms. The pref, promote and waterfall type are market-standard, and the track-record concern is unverified rather than confirmed. The disclosure is thin, but the headline return, the caps, the fees and the waterfall are enough to underwrite the core return story. That story is the problem: **this is a financing story** (`GEN-07` + `GEN-08` + `EQUITY-06`). The 16% depends on a sale at a cap rate 50bps tighter than entry, levered with floating-rate bridge debt whose cap and maturity are undisclosed. The renovation plan supports the thesis but is not what carries the IRR.

**Biggest swing factor: the exit cap.** In the §2 illustration, a flat 5.5% exit takes the LP from about 11–16% to about 7.8% net, below the 8% pref and just under the ~300–400bps illiquidity hurdle over VNQ. A 6.0% exit takes the LP to about 4.9%, below both VNQ and the Treasury. The second swing is the bridge debt: rate cap expiry and maturity relative to the 5-year hold.

**What has to be true to proceed** (each is a hard condition; failing any one turns this into a Pass):
1. The GP confirms the **basis of the 16%**, and the **net-to-LP IRR at a 5.5% (flat) exit cap is at least about 9%**. That clears VNQ (4.92%) plus the 5-year hurdle and stays above the 8% pref (`Q-EXIT-01`, `Q-DS-01`).
2. **Debt maturity, with extensions whose tests the plan can realistically meet, runs past the 5-year hold**, and a **rate cap covers that full term** or its replacement cost is reserved (`Q-RISK-01`, `Q-RISK-02`).
3. The **track record is restated as realized, net-to-LP**, and it holds up at something far closer to category norms than 30% without hiding losers (`Q-GP-02`).
4. The **full fee schedule and waterfall** are disclosed (fee bases, catch-up, cumulative pref, clawback, affiliate fees), and the recomputed drag does not push the base-case net below the `01` realized band (`Q-FEE-01`, `Q-FEE-02`, `Q-FEE-03`, `Q-FEE-04`).
5. **Meaningful GP cash co-investment on pari-passu terms** (`Q-GP-01`).

**Who it suits.** An LP who can lock up capital for at least 5 years with little interim cash flow, is knowingly taking an exit-market and interest-rate bet (not an income bet), and would size this as a satellite position given single-asset concentration and value-add dispersion. It does not suit an LP who needs current income or who might need liquidity before the exit.
