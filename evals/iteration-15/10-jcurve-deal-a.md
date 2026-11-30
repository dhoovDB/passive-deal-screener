# Eval fixture 10
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Mode: Compare two deals.** Deal B hasn't arrived yet. Deal A is screened in full below. The comparison frame at the end has Deal A's column filled in, so Deal B can be contrasted line by line once you send it.

---

# Deal A — Multifamily, 14% projected IRR, 7% CoC from Year 1

**Verdict: Pass as presented — insufficient disclosure.** The distribution profile is the strongest stated feature (cash from Year 1, capital returned during the hold, not only at exit). Nothing else needed to underwrite the 14% has been disclosed: gross vs net, hold, debt, exit cap, fees, waterfall and sponsor.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Deal A | Tag |
|---|---|---|
| Asset class | Multifamily. Sub-type (value-add vs core/core-plus) not stated | 🟢 / 🟡 |
| Sub-type read | 14% IRR falls in the value-add band (12–18% target), above core/core-plus (8–12%). But a 7% Year-1 cash-on-cash looks more like a stabilized asset: value-add CoC is 5–8% *after* stabilization (`01`). The two numbers point in different directions. | 🟡 |
| Deal type | Equity syndication, inferred from IRR + cash-on-cash language. Not stated | 🟡 |
| Sponsor | Not stated | — |
| Geography / submarket | Not stated | — |
| Minimum investment | Not stated | — |
| Hold period | Not stated (value-add norm is 5–7 yrs; core/core-plus is 7–10 yrs, per `01`) | — |
| Total raise / equity | Not stated | — |
| Claimed return | 14% projected IRR. **Gross or net-to-LP not stated** | 🟢 / 🔴 |
| Distributions | 7% cash-on-cash, paid quarterly, starting Year 1 | 🟢 |
| Capital return | "Progressively over the hold." Mechanism (operating surplus, refinance, partial sales) not stated. Whether 7% is on original or remaining capital not stated | 🟢 / 🔴 |
| Equity multiple | Not stated | — |
| Debt / leverage | Not stated | — |
| Fees, pref, waterfall | Not stated | — |

---

## 2. Return Stress-Test

**Swing assumptions:**
1. **Exit value / exit cap.** Not disclosed, and the biggest swing in most multifamily pro formas (`01`).
2. **Whether the Year-1 7% comes from operations.** In value-add, 5–8% CoC is a post-stabilization figure (`01`). A full 7% in Year 1 is either a stabilized asset or a payout funded from raised capital or reserves.
3. **How capital is "progressively" returned.** From operating surplus, from refinance proceeds (which turns this into a financing bet; see §3), or from partial sales.

| Case | Assumption | LP IRR | vs VNQ (4.92% 10yr) | Illiquidity hurdle | Read | Tag |
|---|---|---|---|---|---|---|
| **Bull** | 14% is already net-to-LP and is delivered | 14.0% | +908 bps | 5-yr ~300–400 / 7-yr ~400–600 bps | **Clears comfortably** | 🟢 figure / 🔴 net basis |
| **Base (if 14% is gross)** | 14% gross less a `02`-typical fee stack (see §4) | ~9.3% (5-yr) / ~9.7% (7-yr) | +440 bps / +479 bps | 5-yr ~300–400 / 7-yr ~400–600 bps | 5-yr: **clears comfortably**; 7-yr: **clears (thin)**, lower half of band | 🔴 |
| **Bear: flat exit** | 7% distributions sustained, capital back at par (1.0x) at exit, no appreciation | ~7.2% | +227 bps | 5-yr ~300–400 / 7-yr ~400–600 bps | **Thin / fails** at either hold | 🟡 |
| **Severe bear** | 7% sustained, exit returns 85% of equity | ~4.4% (5-yr) / ~5.3% (7-yr) | ≈ VNQ or below | — | Below or ≈ the 10yr Treasury (5.18%) | 🟡 |
| **Severe bear, deeper** | 7% sustained, exit returns 70% of equity | ~1.2% (5-yr) / ~3.2% (7-yr) | below VNQ | — | Below risk-free | 🟡 |

**Reads:**
- **Treasury floor.** The 10yr Treasury is 5.18% (`05`), above VNQ's trailing 4.92%. The 14% headline is about 882 bps over it. The flat-exit case is only about 200 bps over a risk-free bond, which isn't enough pay for a multi-year illiquid single-asset position.
- **The 7% distribution sets a soft floor, not a guarantee.** If the 7% is sustainable *and comes from operations*, the LP's downside at a flat exit is roughly 7%. That's a real structural cushion compared with a back-loaded deal. If the 7% is partly return of capital funded from the raise, the floor isn't real.
- **Dispersion.** For multifamily value-add, the realized blended net IRR is closer to 12–15% than the 14–18% marketing range (`01`). Value-added private RE shows a 12.4% median net IRR with a **12.2-point interquartile range** (Preqin via CAIS, `05`). A 14% projection sits above the median. Top quartile is a narrow door.

*(`benchmark_comparator.py`, deal type `multifamily-equity`. The hold isn't disclosed, so 5- and 7-yr runs bracket the value-add norm.)*

---

## 3. Where LP Returns Come From

| Source | What the disclosure supports | Tag |
|---|---|---|
| In-place cash flow | 7 of the 14 headline points are the stated cash yield | 🟢 |
| Exit / terminal value | Whatever the 7% doesn't cover. Size depends on the undisclosed capital-return mechanism | 🔴 |
| Leverage | Not disclosed. Can't be separated out | 🔴 |

**The exit-dependence math** (🟡: arithmetic on the stated 7%/14%; 🔴: the hold and capital-return shape). Suppose the 7% CoC were the *only* interim distribution. To reach a 14% IRR, the exit would have to return:

| Hold | Exit proceeds needed (× equity) | Implied equity multiple | Share of IRR (PV) from exit |
|---|---|---|---|
| 5 yrs | ~1.44x | ~1.79x | ~75% |
| 7 yrs | ~1.71x | ~2.20x | ~68% |
| 10 yrs | ~2.28x | ~2.98x | ~62% |

On any hold up to 10 years, that is over the 60% line in `GEN-08`. The deal says capital comes back "progressively," which would move the share earlier, but how depends on the source:
- **Operating surplus above the 7%:** genuinely lowers exit dependence. That's the good answer.
- **Refinance proceeds:** this turns the "progressive return" into a leverage event, so the return becomes a financing bet (`GEN-07`, `EQUITY-07`). The capital still comes back early, but only if the refi market is open on the assumed terms. In 2022–24 it wasn't (`03`).
- **Partial sales:** an exit bet in installments. Still exit-dependent.

Since distribution shape is a 🔴 input, **`GEN-08` is not fired**. It's the top must-ask (`Q-DS-01`, `Q-DIST-01`).

**Unlevered overlay.** The NCREIF NPI trailing four quarters is 5.00%, almost all income (residential 5.3% in 2025) (`05`). A 14% levered IRR puts about 9 points above the unlevered, in-place baseline. That gap is leverage plus assumed appreciation, not operations. That doesn't condemn the deal, since leverage is how RE equity works. But with no debt disclosed, the LP can't tell how much of the 14% is a financing bet. **`GEN-07` is not fired** (leverage is 🔴), and it's routed to `Q-DS-02`.

---

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from the disclosure.** No acquisition, asset management, disposition, financing, admin or promote terms are disclosed, so the calculator returns 0 bps on a disclosed-only basis. That is the finding (`GEN-16`).

**Illustrative only** (🔴, every input ASSUMED): `02`'s typical equity-syndication stack (2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% annual admin, 20% promote over an 8% pref with 100% catch-up) applied to a 14% gross IRR:

| Hold | Recurring | One-time | Promote | **Total drag** | Net LP IRR |
|---|---|---|---|---|---|
| 5 yrs | 180 bps | 60 bps | 228 bps | **~468 bps/yr** | ~9.3% |
| 7 yrs | 180 bps | 43 bps | 206 bps | **~429 bps/yr** | ~9.7% |

**What this means for the comparison:** whether the 14% is gross or net is worth roughly **430–470 bps**. That's the single largest unknown in Deal A, and it has to be pinned down on both deals before any IRR-vs-IRR contrast means anything (never gross-to-gross).

Fee layers to confirm:
- Is the 7% CoC paid after the asset management fee?
- If capital returns via refinance, does a refinance fee apply? `02` puts it at 0.5–1% of the new loan per event; watch for two refis in one hold.
- Are there any GP-affiliated property-management or construction-management fees (`GEN-06`)?
- Is there a feeder or fund-of-funds wrapper (+50–150 bps/yr per `02`)?

*(`fee_drag_calculator.py`. Every ASSUMED input above is a §6 gap.)*

---

## 5. Red Flags

**RED:** none fired on stated facts.

**YELLOW–RED (treat as RED until answered)**
- **`GEN-16` No fee or waterfall disclosure.** No fees, pref, promote, catch-up or waterfall structure. Gross-to-net drag can't be known, and §4 shows it's worth about 430–470 bps here. *(Subsumed probes: `EQUITY-01`/`EQUITY-02` waterfall and clawback, `EQUITY-03` catch-up, `EQUITY-04`/`EQUITY-05` pref level and cumulative status, `GEN-06` affiliate fees.)* → `Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`, `Q-FEE-02`
- **`GEN-15` Missing financials.** No rent roll, T-12 or debt terms. The Year-1 7% can't be tested against actual NOI. → `Q-RISK-03`

**YELLOW**
- **`GEN-17` Essential multifamily disclosures absent.** Missing: exit cap with sensitivity, debt structure and maturity, refi assumptions, and the GP's record on prior multifamily *exits* (`01`). → `Q-DS-01`, `Q-EXIT-01`, `Q-RISK-01`, `Q-EXIT-02`, `Q-GP-02`
- **`GEN-13` Single-point projection, no downside case.** One 14% figure with no sensitivity. §2 shows the flat-exit case cuts it roughly in half (~7.2%). → `Q-DS-03`

**Cluster:** `GEN-15` + `GEN-16` + `GEN-17` + `GEN-13` form a disclosure cluster. Per `03`, a cluster of YELLOWs reads as RED. This cluster drives the verdict.

**Considered, not fired.** Each depends on a 🔴 input and is routed to a must-ask:
- **`GEN-08` exit-dependent IRR.** If 7% is the only interim distribution, the exit share is 62–75% (§3). But the "progressive" capital return is undefined. → `Q-DS-01`
- **`GEN-07` financing story.** About 9 points above the NPI with no leverage disclosed. → `Q-DS-02`
- **`EQUITY-06` aggressive exit cap.** No exit cap disclosed. → `Q-EXIT-01`
- **`EQUITY-07` refi-dependent plan.** Fires only on a stated refi plan. "Progressive capital return" may be a refi. → `Q-EXIT-02`
- **`GEN-09` debt maturity inside hold, and `GEN-10` rate cap expiry.** No debt disclosed at all. → `Q-RISK-01`, `Q-RISK-02`
- **`GEN-11` J-curve undisclosed. Not fired.** The distribution shape is disclosed in outline (quarterly, from Year 1, capital returned during the hold). What remains open is the capital-return milestones. → `Q-DIST-01`
- **`GEN-01` zero co-invest, `GEN-05` GP-vs-LP IRR, `GEN-14` unrealized-only record.** The sponsor is unnamed and no co-invest or track record is stated. That's an absence, not a stated zero or a stated marks-only record. → `Q-GP-01`, `Q-GP-02`
- **`GEN-18` rent-growth assumption in a soft submarket.** No market or rent-growth assumption stated. → `Q-MKT-01`
- **`GEN-12` T-3/T-6 only.** No financials of any kind, so it's covered by `GEN-15`.

---

## 6. Missing Disclosures

Measured against `01` (multifamily essentials) and `02` (equity-syndication fee inventory):

**Return story**
- Whether the 14% IRR is gross or net-to-LP
- Hold period
- Equity multiple
- How capital is returned progressively (operations / refi / partial sales), with a schedule
- Whether the 7% CoC is on original or remaining capital, and what share of it is return *of* capital
- Pro forma exit cap, going-in cap, and exit-cap sensitivity
- Rent-growth assumption and submarket
- Downside case

**Financials:** rent roll; T-12 actuals.

**Debt:** loan amount / LTV, fixed vs floating, maturity, rate cap and expiry, extension options, refi assumptions.

**Fees and structure:** acquisition, asset management, disposition, loan placement / refinance, admin/IR fees; pref rate, cumulative or not; promote and catch-up; waterfall type and clawback; affiliate service providers.

**Sponsor:** identity; GP co-invest (cash, pari-passu?); realized net-to-LP track record on prior multifamily exits; regulatory and litigation history.

**Offering terms:** minimum investment, total raise, LP liquidity / transfer provisions, capital-call provisions.

Each illustrative input in §2 and §4 (hold 5/7 yrs, the full `02`-typical fee stack) was ASSUMED because of these gaps.

---

## 7. GP Alignment

- **Co-investment:** not stated. Unverified. Can't tell whether the GP has cash at risk on pari-passu terms.
- **Track record:** not stated. **Unverified.** No realized, net-to-LP multifamily exits cited. Until there are, the GP has no validated record for this screen (`GEN-05`/`GEN-14` lens).
- **Waterfall alignment:** not stated. No pref, promote, catch-up or clawback terms to assess.
- **Affiliate fees:** not stated.
- **Distribution profile:** quarterly cash from Year 1, with capital returned during the hold. This is LP-friendly *if funded from operations*: the GP has to produce cash early rather than defer everything to a sale. If Year-1 payouts come from raised capital or reserves, it's a marketing feature, not alignment. That's 🟡 until the source is confirmed.

---

## 8. Questions for the GP

**Must-ask**

| # | ID | Question (Deal A framing) | Bad-answer signal (the dodge) |
|---|---|---|---|
| 1 | `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; pivots to "real estate always appreciates"; IRR collapses below the pref at a flat exit cap. |
| 2 | `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Specific to A: Is the Year-1 7% paid from property NOI, or from raised capital / reserves? Is the 7% on original or remaining capital? | "We'll distribute when the deal supports it" with no milestones; no answer on where Year-1 cash comes from; "progressive" with no schedule. |
| 3 | `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Also confirm whether 14% is gross or net-to-LP. | "Standard market fees"; a partial list; "the PPM has it" without producing it; fees surface only after commitment. |
| 4 | `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return or distributions require a refi at lower rates; no fallback; "the refi market will reopen." |
| 5 | `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. |
| 6 | `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" (if floating) | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| 7 | `Q-DS-02` | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." |
| 8 | `Q-DS-03` | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | A single-point pro forma with no downside; "we underwrite conservatively" with nothing to show; the bear case is still a gain. |
| 9 | `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| 10 | `Q-EXIT-01` | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" (first: what are both caps?) | Exit cap below going-in with "cap rates will compress"; IRR breaks at a flat exit cap; no sensitivity offered. |
| 11 | `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Deal-by-deal with high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." |
| 12 | `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref below 6% or absent; non-cumulative. |
| 13 | `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark offered. |
| 14 | `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms than LPs. |
| 15 | `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. |
| 16 | `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material"; blames the LP or regulator; a search surfaces something undisclosed. |
| 17 | `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| 18 | `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence, i.e. illiquid with the lock-up undisclosed. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; "we're lean and efficient" as the whole answer. |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

*Not applicable:* `Q-MKT-02` (multifamily isn't a variable class); `Q-RISK-04`/`05`/`06` (debt-fund only).

---

## 9. Diligence Checklist

Third-party verification still needed once the GP answers:
- [ ] **PPM / operating agreement:** confirm the fee schedule, pref, promote, catch-up, waterfall type and clawback match what the GP states. Confirm 14% is net-to-LP.
- [ ] **Background / regulatory search** on the sponsor and principals (SEC, FINRA, state securities regulators, court records for investor litigation).
- [ ] **Rent roll and T-12:** check that Year-1 NOI after debt service supports a 7% distribution without dipping into reserves.
- [ ] **Loan documents / lender term sheet:** maturity, fixed vs floating, rate cap and expiry date, extension options, prepayment terms.
- [ ] **Appraisal and sale comps:** independent check of going-in and exit cap assumptions.
- [ ] **Submarket supply and absorption data:** test the rent-growth assumption.
- [ ] **Prior-deal LP references and K-1s / distribution statements:** verify the realized, net-to-LP track record and that past distributions matched projections.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The core return story can't be underwritten. Whether 14% is gross or net alone is a ~430–470 bps swing (§4). Hold, debt, exit cap, fees and sponsor are all absent. Against the `01` multifamily essentials (rent roll, T-12, exit cap with sensitivity, debt and maturity, refi assumptions, GP exits), essentially nothing is disclosed. The `GEN-15`/`GEN-16`/`GEN-17`/`GEN-13` cluster reads as RED. No merits-based RED has fired: this is a disclosure pass, not a judgment that the deal is bad.

**Biggest swing factor:** *how* capital comes back progressively, and whether the Year-1 7% comes from operations.
- If operating cash funds both, Deal A has a genuinely front-loaded, lower-exit-risk profile with a soft floor near 7% at a flat exit.
- If the source is a refinance, the "early capital return" is a financing bet that depends on an open refi market (`EQUITY-07`, `GEN-07`).
- If the only interim cash is the 7% and the rest comes at sale, 62–75% of the IRR rides on the exit (`GEN-08` territory).

**What would have to be true to Pursue (or Pursue with conditions):**
1. The 14% is net-to-LP. Or, if gross, the fee stack is disclosed and the net still clears the ~400–600 bps hurdle for a 7-yr lock-up.
2. Year-1 distributions are covered by T-12 NOI after debt service.
3. The capital-return mechanism is operating surplus, or a refi with a disclosed fallback, and debt maturity and any rate cap sit beyond the hold.
4. The exit cap is at or above going-in.
5. The GP shows a realized, net-to-LP multifamily exit record and cash co-invest.

**Who it suits, if those hold:** an income-oriented LP who values quarterly cash and earlier capital return over exit upside, and who can still tolerate a multi-year lock-up in a single asset.

**Re-screen list (send these and I'll re-run):**
- Gross/net basis of the 14%
- Hold period and equity multiple
- Capital-return schedule and source
- Debt terms (LTV, rate type, maturity, rate cap)
- Going-in and exit cap with sensitivity
- Full fee schedule and waterfall (pref, promote, catch-up, clawback)
- Rent roll and T-12
- Sponsor name, co-invest, and realized net-to-LP track record

---

# Comparison frame — awaiting Deal B

Send Deal B and it gets the same 10-section screen. The contrast will run on these axes:

| Axis | Deal A | Deal B |
|---|---|---|
| Headline IRR | 14% projected | — |
| Gross or net-to-LP | **Not stated** (~430–470 bps swing) | — |
| Distribution start | Year 1, quarterly | — |
| Cash yield | 7% CoC (source not stated) | — |
| Capital return | Progressive over hold (mechanism not stated) | — |
| Exit share of IRR (PV) | ~62–75% if 7% is the only interim cash; lower if progressive return is operations-funded | — |
| Hold | Not stated | — |
| Fee drag | Not computable (illustrative ~429–468 bps/yr if 14% is gross) | — |
| Leverage / debt maturity / rate cap | Not stated | — |
| Pref / waterfall / clawback | Not stated | — |
| Sponsor track record (realized, net) | Not stated | — |
| Flat-exit IRR | ~7.2% (if 7% sustained) | — |
| vs VNQ + illiquidity hurdle | Clears if 14% net; thin if gross at 7 yrs; fails at flat exit | — |

**The axis to watch.** If Deal B also quotes about 14% but pays little or nothing until a sale, the two IRRs are not equivalent. A back-loaded deal puts all of its return risk on the exit (`GEN-11`), while Deal A's stated profile returns cash and capital along the way. That advantage only counts if Deal A's early cash comes from operations rather than from the raise or a refinance. So the gross/net basis and `Q-DIST-01` have to be answered on both deals before the comparison can be decided.
