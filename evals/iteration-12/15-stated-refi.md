# Eval fixture 15
*Iteration-12 run 1, 2026-11-08, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 d303930f7049 (LF).*

# Passive Deal Screen: Sun Belt Value-Add Multifamily Syndication (280 units, $50M raise)

**Verdict: Pursue with conditions.** This is a financing story: exit-cap compression, a floating bridge loan and a year-2 refinance carry the return. Each condition below is a pass trigger.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢 (routes to `02` Equity + Waterfall, `03` `GEN-`/`EQUITY-`, `05` VNQ + NCREIF NPI overlay) |
| Sponsor | Not stated |
| Geography | "Sun Belt". Metro and submarket not stated |
| Units | 280 🟢 |
| Equity raise | $50M 🟢 (≈$178.6k of LP equity per unit) |
| Purchase price / total capitalization / LTV | Not stated |
| Minimum investment | Not stated |
| Hold | 5 years 🟢 (`01` norm for MF value-add is 5–7 yrs) |
| Claimed return | 16% IRR / 2.0x equity multiple 🟢. **Gross or net to LP is not stated** |
| Pref / promote / waterfall | 8% pref, 20% promote, American (deal-by-deal) 🟢. Catch-up, cumulative/compounding and clawback not stated |
| Cap rates | Going-in 5.5%, exit 5.0% 🟢 |
| Debt | Bridge, floating rate 🟢. Lender, spread, index, LTV, rate cap, maturity and extensions not stated |
| Business plan | Interior renovations and rent increases. Refinance into agency debt at stabilization in year 2 to return 40% of equity 🟢 |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition 🟢. The base for each fee is not stated |
| Track record | "30% IRR across prior deals" 🟢 as a claim. Basis unverified 🔴 |

Against the `01` norm (target net IRR 14–18%, 1.5–2.0x; realized closer to 12–15% blended), the claim sits inside the marketing range and at the top of the multiple range. It sits above the realized range.

---

## 2. Return Stress-Test

**Swing assumptions:** (1) exit cap, (2) the year-2 agency refinance (whether it happens, and how much it pays out), (3) rent growth from the renovation premium.

**Headline consistency check (🟡 inferred).** The 16% / 2.0x pair does not reconcile with the stated refi plan. A plain 2.0x paid at year 5 is a 14.9% IRR. A 2.0x where 0.4x comes back at year 2 and 1.6x at year 5 is about 17.6%, even with no other interim cash flow. If interim cash flow is added, the IRR goes higher still. A 16% figure suggests one of three things: the refi is not in the projection, the IRR and the multiple are on different bases (gross vs net), or the cash-flow timing differs from the description. Ask for the annual LP cash-flow schedule (`Q-DIST-01`) and the basis (`Q-FEE-01`).

**Scenarios.** Projection-basis IRRs come from a simple LP cash-flow model on the sponsor's 2.0x. Net-to-LP figures come from `fee_drag_calculator.py` with the disclosed fee stack, treating the 16% as gross.

| Case | Assumptions | Projection-basis IRR / multiple | Est. net-to-LP IRR | vs VNQ (4.92% 10yr) | vs 10yr UST (5.18%) |
|---|---|---|---|---|---|
| **Bull (sponsor case)** | 5.0% exit cap holds; refi returns 40% in yr 2; rents hit pro forma | 16.0% / 2.0x 🟢 (as stated) | **≈11.4%** (≈12.3% if no catch-up) 🟡 | +644 bps, clears 300–400 bps hurdle | +618 bps |
| **Base** | Exit cap flat at 5.5% (≈9.1% lower exit value); refi executes | ≈14.8% / ≈1.73x 🔴 | **≈10.3%** 🔴 | +539 bps, clears | +513 bps |
| **Bear** | Exit cap 6.0% (≈16.7% lower exit value); no agency refi, loan stays on floating bridge | ≈7.3% / ≈1.4x 🔴 | **≈4.9%** 🔴 | **−6 bps, fails outright** | **Below risk-free** |

🔴 The base and bear cases need a leverage assumption, because the deal does not disclose it. I used about 60% debt-to-value at exit. At 50% the base case is ≈15.6%, and at 70% it is ≈13.4%. These cases show direction and how fragile the return is. They are not a basis for the verdict.

**If the 16% is already net to LP**, the bull case is +1108 bps over VNQ. Either way, the bull case clears the hurdle. The question is whether the bull case is the right case to underwrite.

**Benchmark read (`05`, `benchmark_comparator.py`, 5-yr lock-up → ~300–400 bps hurdle):** the sponsor case clears the illiquidity hurdle comfortably on either basis. That is necessary, not sufficient. The spread collapses once the two financing assumptions are removed. In the bear case the deal trails both VNQ and the 10yr Treasury, which at this snapshot (5.18%) is the tighter floor. Dispersion amplifies this: value-add private RE shows a 12.4% median net IRR with a 12.2-point interquartile range (Preqin/CAIS note). A projection near the top of the range is a manager bet. Also note: if the refi fails, the 5-year lock-up may not hold. `01` notes that refi-at-stabilization plans sometimes extend.

---

## 3. Where LP Returns Come From

**Verdict on composition: exit- and leverage-driven, over the 60% line (🟡 inferred). This fires `GEN-08` and `GEN-07`.**

- **In-place cash flow (small).** The 2.0x implies 1.0x of profit. `01` puts value-add cash-on-cash at 5–8% *after stabilization*, and stabilization is year 2. Even crediting a full 8% in all five years gives only 0.40x, so at least 60% of profit must come from the sale. A realistic 0.15–0.30x, from years 3–5 at the `01` range plus little during renovation, puts the exit at roughly **70–85% of profit**. 🟡
- **Bridge-period leverage likely negative (🟡 inferred).** The going-in cap is 5.5% 🟢. Short-term rates are 4.24% (3-mo bill, FRED snapshot). Floating bridge debt priced off short rates plus a lender spread probably costs about as much as the asset yields, or more. That means little or no distributable cash in years 1–2, which pushes the return further toward the refi and the exit. Cannot confirm without the debt terms (`GEN-15`).
- **Refi distribution = leverage, not profit.** The 40% return of equity in year 2 is LP capital handed back from new agency debt. It improves the IRR by bringing cash forward, but it adds debt the exit must repay. It is a financing event, and it depends on the year-2 rate market and lender sizing (`EQUITY-07`, `GEN-09`, `GEN-10`).
- **Cap-rate compression is in the headline.** Going from 5.5% to 5.0% alone raises exit value by 10% on the same NOI (5.5 ÷ 5.0). That is assumed market repricing, not operations (`EQUITY-06`).
- **Unlevered overlay (`05`).** NCREIF NPI unlevered total return is 5.00% trailing four quarters, almost entirely income. Residential was 5.3% in 2025. The deal's own in-place unlevered yield is about 5.5% 🟢. Against a projected 16%, **about 10.5 points** come from leverage, assumed renovation-driven rent growth and cap compression, not in-place operations. That is the `GEN-07` + `GEN-08` + `EQUITY-06` financing-story cluster, named as such.

---

## 4. Fee Stack Summary

| Fee | Disclosed | `02` typical / aggressive | Read |
|---|---|---|---|
| Acquisition | 2% (base not stated) 🟢 | 1–2% of equity, or 0.5–1.5% of price; aggressive >2.5% of equity / >2% of price | In range if on equity (≈$1.0M). If on purchase price it sits above the typical price-based range, and the dollar amount scales with an undisclosed price |
| Asset management | 1.5% annual (base not stated) 🟢 | 1–2% of equity raised; aggressive >2.5% | In range (≈$750k/yr, ≈$3.75M over the hold on $50M). **But** if charged on *equity raised* after the year-2 refi returns $20M, it equals **2.5% of the remaining $30M invested**, the aggressive threshold 🟡 |
| Disposition | 1% (base not stated) 🟢 | 0.5–1% of sale price; aggressive >1.5% | Top of range. Check it does not stack with a brokerage commission |
| Promote | 20% over 8% pref 🟢 | 15–30% over 6–10% pref | In range. Catch-up not stated |
| Refinance / loan placement | Not stated | 0.5–1% of new loan / 0.5–1.5% of loan | **Gap.** A refi-based plan normally carries a refi fee, and there is also a bridge placement at close. Not computable without loan sizes |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity or $1–3k/LP | Gap |
| Affiliate property mgmt / construction mgmt | Not stated | 3–5% of hard costs (CM) | Gap. Renovation-heavy plans often carry a CM fee (`GEN-06` probe) |

**Total gross-to-net drag: ≈464 bps/yr** (`fee_drag_calculator.py`, 16% gross, 5-yr hold): recurring 150 + one-time 60 + promote 254. That gives **≈11.4% net to LP** if the 16% is gross.
- **ASSUMED input:** catch-up set to the tool default of 100% 🔴. With no catch-up, drag falls to ≈369 bps (net ≈12.3%). The catch-up term is a §6 gap.
- **Passed as 0 (undisclosed):** admin, loan placement, refinance. Real drag is **at least** 464 bps once these are disclosed.
- The tool treats fees as % of equity. If acquisition or disposition is charged on property value, drag is higher.
- The tool models a single exit distribution. It does not credit the year-2 return of capital, and it does not raise the asset-management fee for the shrinking invested base.

The fee *levels* are market. The finding is the undisclosed layers (refi, admin, affiliates) and the fee bases.

---

## 5. Red Flags

**RED**
- **`EQUITY-06`: exit cap below going-in (5.0% vs 5.5%)** 🟢. Builds about 10% of exit value from assumed cap compression into the headline IRR. LP exposure: the projected return falls if the market prices the asset at or above today's cap → `Q-EXIT-01`.
- **`GEN-08`: exit-dependent IRR** 🟡. By the `01` cash-on-cash bound, at least 60% and likely 70–85% of profit comes from the sale. LP exposure: the return is a bet on the future sale, not on income → `Q-DS-01`.
- **`GEN-07`: financing story** 🟡. About 10.5 of 16 points sit above the ~5–5.5% unlevered in-place baseline, carried by leverage, cap compression and a refi. LP exposure: a rate rise or credit tightening compresses the return on every leg at once → `Q-DS-02`.
  - *Cluster:* `GEN-07` + `GEN-08` + `EQUITY-06` = a financing story disguised as an asset story.
- **`GEN-05` / `GEN-14`: "30% IRR track record," basis unstated** 🔴. It is not specified as net to LP or realized-only. 30% is about double `01`'s 12–15% realized blended range, which fits project-level IRR or unrealized marks. Until it is restated, it is no validated track record. Scored as a must-resolve condition, not a pass reason → `Q-GP-02`.

**YELLOW–RED (treat as RED until answered)**
- **`EQUITY-07`: refi-dependent business plan** 🟢. The return of 40% of LP capital depends on an agency refi in year 2. The failure mode: the bridge rate cap runs off, the stabilized NOI at a 5%+ long-term rate sizes a smaller agency loan, the refi proceeds come in under 40% or fail to retire the bridge, and the LP faces a cash-in refi or a capital call. That is the 2022–24 pattern → `Q-EXIT-02`.
- **`GEN-15`: missing financials** 🟢 (absent). No rent roll, T-12 or debt terms. The negative-leverage inference above cannot be confirmed → `Q-RISK-03`.
- **`GEN-16`: partial fee/waterfall disclosure** 🟢 (absent). Catch-up, clawback, pref mechanics, refi fee, admin and fee bases are missing → `Q-FEE-01`.

**YELLOW**
- **`GEN-13`: no sensitivity or downside case** 🟢 (absent). A single-point 16% with no flat-exit-cap or no-refi case → `Q-DS-03`.
- **`GEN-11`: no distribution schedule** 🟢 (absent). Only the year-2 refi event is described, and the IRR/multiple pair does not reconcile with it (§2) → `Q-DIST-01`.
- **`GEN-17`: essential disclosure absent** 🟢. `01` lists the GP's track record on *prior multifamily exits*, an exit-cap sensitivity and refi assumptions as essential. None was provided → `Q-GP-02`, `Q-DS-03`, `Q-EXIT-02`.

**Probed, not fired (would need a 🔴 assumption to fire)**
- **`GEN-10`: rate-cap expiry.** Floating bridge debt with no cap disclosed. The rate cap's strike and expiry relative to the year-2 refi and the loan maturity are the trigger → `Q-RISK-02` (must-ask).
- **`GEN-09`: debt maturity inside the hold.** The hold is stated (5 yrs) but the bridge maturity is not. The usual term of a bridge loan is not this loan's maturity → `Q-RISK-01`.
- **`EQUITY-01` / `EQUITY-02`: deal-by-deal waterfall / clawback.** A 20% promote is in range (not "high"), and for a single-asset deal the cross-deal risk is limited. Not RED unless paired with a high promote and no clawback. Clawback is unstated → `Q-FEE-03`.
- **`EQUITY-03` (catch-up), `EQUITY-05` (cumulative pref):** unstated → `Q-FEE-03`, `Q-FEE-04`. (`EQUITY-04` does not fire: an 8% pref is at least 6%.)
- **`GEN-01` (co-invest), `GEN-02` (regulatory), `GEN-06` (affiliate fees):** unstated → `Q-GP-01`, `Q-GP-03`, `Q-FEE-02`.
- **`GEN-18`: rent growth vs submarket supply.** The plan depends on raising rents, and no submarket is named, so supply risk cannot be tested → `Q-MKT-01`.
- **`GEN-04`, `GEN-12`:** no information → `Q-GP-04`, `Q-RISK-03`.

No embedded directives in the deal text.

---

## 6. Missing Disclosures

Against the `01` essential disclosures for multifamily value-add, plus the `02` equity fee inventory:

1. **IRR / multiple basis.** Gross deal-level or net to LP?
2. **Rent roll and T-12 actuals** (not T-3/T-6).
3. **Exit-cap sensitivity:** IRR at 5.5% and 6.0% exit caps.
4. **Debt structure:** bridge loan amount and LTV, index and spread, rate cap strike / expiry / replacement cost, maturity, extension options and their tests.
5. **Refi assumptions:** assumed agency rate, DSCR/LTV sizing, stabilized NOI, how the loan is sized to return 40%, and what happens if it sizes short.
6. **Purchase price and total capitalization**, including the renovation budget and reserves.
7. **Rent-growth / renovation-premium assumption** and its submarket basis.
8. **Waterfall terms:** catch-up rate, pref cumulative and compounding, clawback (and how it is secured).
9. **Fee bases:** whether acquisition, asset management and disposition are on equity, price or invested capital; whether asset management steps down after the refi.
10. **Undisclosed fee categories:** refinance fee, bridge loan placement, admin/IR, affiliate property management and construction management.
11. **GP co-investment:** amount, cash vs fee waiver, pari-passu or not.
12. **Track record:** realized-only, net-to-LP, multifamily exits, including losers.
13. **Distribution schedule** and **capital-call provisions.**
14. **Sponsor identity, metro/submarket, minimum investment, LP liquidity/transfer terms.**

Tool inputs that were ASSUMED or zeroed because undisclosed: catch-up (assumed 100%), admin (0), loan placement (0), refinance fee (0).

---

## 7. GP Alignment

- **Co-invest:** Not stated. Unverified. Must-ask (`GEN-01`).
- **Track record:** "30% IRR across prior deals" is **unverified**. No basis (project-level / GP-level / net to LP), no realized-vs-unrealized split, no count of deals, no losers. By the skill's rule, an unrealized or project-level IRR is no track record. The Preqin dispersion note (value-add IQR 12.2 points) is why a single cherry-pickable headline number says almost nothing (`GEN-05`, `GEN-14`).
- **Waterfall alignment:** an 8% pref and 20% promote are LP-reasonable on paper. With a 100% catch-up the GP ends with the full 20% of profit. The 8% pref then governs timing, not the final split. The catch-up is unstated. Deal-by-deal is standard for a single-asset syndication. Clawback is unstated.
- **Fee alignment:** the sponsor earns about $1.0M at close and about $750k/yr regardless of outcome. A refi fee would pay the GP for the same event that returns LP capital. The asset-management base after the refi decides whether the fee rises to 2.5% of invested capital.
- **Affiliate fees:** unknown. A renovation-heavy plan is where affiliate construction management and property management fees typically sit (`GEN-06`).

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the dodge) | Flag |
|---|---|---|---|
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Won't decompose; "real estate always appreciates"; the IRR falls below the 8% pref at a 5.5% exit | `GEN-08`, `EQUITY-06` |
| `Q-EXIT-01` | Why is the exit cap (5.0%) below going-in (5.5%), and what's the IRR at an exit cap of 5.5% or higher? | "Cap rates will compress"; the return breaks at a flat cap; no sensitivity offered | `EQUITY-06` |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? | Treats the levered 16% as the only figure; "leverage is just how the deal works" | `GEN-07` |
| `Q-DS-03` | What's the return under a bear case: flat rents, higher exit cap, no refinance? | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain | `GEN-13` |
| `Q-EXIT-02` | Does returning 40% of equity depend on the year-2 agency refi, and what happens to distributions if it isn't available on the assumed terms? | "The refi market will reopen"; no fallback; a capital call or cash-in refi is the unstated backstop | `EQUITY-07` |
| `Q-RISK-02` | When does the bridge rate cap expire relative to the refi date and the loan maturity, and what does it cost to extend at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` |
| `Q-RISK-01` | When does the bridge loan mature relative to the 5-year hold, and what are the extension terms if the refi slips? | Maturity inside the hold with "we'll refinance" and no terms; extension tests not disclosed | `GEN-09` |
| `Q-RISK-03` | Can you provide the T-12, current rent roll and complete debt terms? | T-3/T-6 only; rent roll withheld; "confidential until you commit" | `GEN-12`, `GEN-15` |
| `Q-GP-02` | Can you restate the "30% IRR" as net-to-LP IRR on fully realized, exited deals only? | Offers project-level or GP-level IRR again; "most deals are still performing"; can't separate realized from marked | `GEN-05`, `GEN-14` |
| `Q-GP-01` | How much of your own capital is in this deal, on the same terms as LPs? | "Sweat equity"; co-invest is a fee waiver or rolled acquisition fee; a token amount on better terms | `GEN-01` |
| `Q-GP-03` | Have you or your principals faced any regulatory action, enforcement or investor litigation? | "Nothing material"; blames the LP or regulator; a search finds something undisclosed | `GEN-02` |
| `Q-FEE-01` | Can you provide the complete fee schedule (including refi, placement, admin and fee bases) and the full waterfall? Is the 16% gross or net? | "Standard market fees"; "the PPM has it" without producing it; refi fee surfaces later | `GEN-16` |
| `Q-FEE-02` | Which providers are GP-affiliated (property management, construction management, loan placement), what do they charge, and are the rates benchmarked? | "All arm's-length" without naming providers; no benchmark | `GEN-06` |
| `Q-FEE-03` | Deal-by-deal is stated. What is the catch-up rate, and is there a clawback? | Can't explain the catch-up; 100% catch-up with no rationale; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` |
| `Q-FEE-04` | Is the 8% pref cumulative, and does unpaid pref carry forward and compound? | Non-cumulative; simple-only with no carry-forward | `EQUITY-04`, `EQUITY-05` |
| `Q-MKT-01` | What submarket supply pipeline and absorption data support the renovation rent premium and rent growth? | Sun Belt metro headline standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged | `GEN-18` |
| `Q-DIST-01` | What is the annual LP distribution schedule, and how does it reconcile 16% IRR with 2.0x and a 40% year-2 return of capital? | "We'll distribute when the deal supports it"; no schedule; can't reconcile the headline pair | `GEN-11` |
| `Q-LIQ-01` | What are my options if I need to exit before the hold ends, or if the hold extends? | "A secondary market may develop"; silence on extension risk | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-GP-04` | How have headcount and asset-management capacity grown alongside AUM? | AUM multiplied while the team stayed flat; no named asset manager | `GEN-04` |
| `Q-DIST-02` | When could capital calls occur (for example, a short refi or a cap extension), and what are the missed-call penalties? | "Calls as needed"; punitive dilution buried in the docs. *Treat as must-ask in practice, since `EQUITY-07` fired and a failed refi is the likeliest capital-call trigger* | — |
| `Q-LIQ-02` | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement:** confirm the waterfall (catch-up, clawback, pref mechanics), every fee and its base, the capital-call and dilution provisions, and transfer restrictions.
- [ ] **Sponsor background:** SEC/FINRA/state searches and litigation searches on the GP and principals (`GEN-02`).
- [ ] **Track-record verification:** realized deal list with LP distribution statements or audited returns, net to LP.
- [ ] **Third-party rent and sales comps:** support for the renovation premium, and recent cap-rate comps for the 5.5% entry and 5.0% exit.
- [ ] **Appraisal:** as-is value vs purchase price.
- [ ] **Lender documents:** bridge term sheet (index, spread, cap, maturity, extension tests) and rate cap confirmation (strike, expiry, counterparty).
- [ ] **Agency refi feasibility:** independent sizing of the year-2 loan at current rates, showing it returns 40% and retires the bridge.
- [ ] **Financial statements:** T-12 and rent roll reconciled to the bank deposits or seller financials provided.

---

## 10. Verdict

**Pursue with conditions.** This is a **financing story**.

*Screening output only, not investment advice.*

**Reasoning.** The surface terms are LP-reasonable: an 8% pref, a 20% promote, market-range fees, and a 16% / 2.0x projection inside the `01` value-add target band. Enough is disclosed to underwrite the core return story, so this is a merits verdict, not an insufficient-disclosure pass. On the merits, the return rests on three financing legs, all stated by the sponsor 🟢:
1. a 50 bp exit-cap compression (`EQUITY-06`),
2. a floating bridge loan with no disclosed rate cap (`GEN-10` probe),
3. a year-2 agency refi that must size large enough to hand back 40% of equity (`EQUITY-07`).

The in-place yield (≈5.5%) barely clears the 10yr Treasury (5.18%). About 10.5 points of the 16% sit above the unlevered baseline, and at least 60% of profit comes from the exit (`GEN-07` + `GEN-08`, 🟡). The track record that is meant to give comfort is an unverified headline (`GEN-05`/`GEN-14`).

**Biggest swing factor:** the exit cap, followed closely by the refi. Holding the cap flat cuts about 9% from exit value. Add a failed refi with a softer exit, and the illustrative LP net falls below VNQ and the risk-free rate (🔴, leverage assumed).

**Conditions (each is a pass trigger if it fails):**
1. The sponsor's model at a ≥5.5% exit cap still delivers ≥8% net to LP (`Q-EXIT-01`, `Q-DS-01`).
2. A no-refi case returns LP capital without a capital call, and the rate cap covers the bridge through maturity, or its extension cost is budgeted (`Q-EXIT-02`, `Q-RISK-02`, `Q-RISK-01`).
3. The 16% / 2.0x is confirmed as net to LP, with an annual cash-flow schedule that reconciles the pair (`Q-FEE-01`, `Q-DIST-01`).
4. The track record is restated as realized, net-to-LP, multifamily exits (`Q-GP-02`).
5. Meaningful pari-passu cash co-invest (`Q-GP-01`), plus the full fee schedule: refi fee, affiliates, fee bases, and asset management stepping down after the refi (`Q-FEE-01`, `Q-FEE-02`).

**Who it suits:** an LP with a 5-plus-year horizon who has room for an extension, can meet a possible capital call, and is knowingly taking a rate-path and exit-market bet sized as a satellite position.

**What would have to be true:** cap rates at exit no higher than today, a year-2 credit market that sizes agency debt to return 40% of equity, and renovation rent premiums the submarket's supply pipeline allows. If the sponsor's own flat-exit-cap case falls below the 8% pref, the verdict becomes **Pass**.
