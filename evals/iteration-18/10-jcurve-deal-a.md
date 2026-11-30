# Eval fixture 10
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict (Deal A): Pass as presented — insufficient disclosure.** The distribution shape is the strongest part of the pitch. Everything needed to check it is missing: sponsor, fees, debt, hold, gross vs net, and financials.

*Screening output only, not investment advice.*

**Deal B wasn't in your message.** Below is the full screen of Deal A, followed by a comparison frame with Deal A's column filled in. Paste Deal B and I'll screen it the same way and finish the contrast. The main thing to compare is distribution timing and the J-curve, because two 14% IRRs carry very different risk if one of them pays out mostly at exit.

---

# Deal A — Screening Report

## 1. Deal Snapshot

| Field | Deal A | Tag |
|---|---|---|
| Asset class | Multifamily. Sub-class (value-add vs core/core-plus) not stated. A 14% IRR sits in the value-add band (`01`: 12–18% target, realized 12–15% blended), above core (8–12%) | 🟢 class / 🟡 sub-class inferred |
| Deal type | Equity syndication (inferred: a single multifamily asset with cash-on-cash distributions) | 🟡 |
| Sponsor / GP | Not stated | 🟢 absent |
| Geography / submarket | Not stated | 🟢 absent |
| Minimum investment | Not stated | 🟢 absent |
| Hold period | Not stated (`01` value-add norm 5–7 yrs; core 7–10) | 🟢 absent |
| Raise size / capitalization | Not stated | 🟢 absent |
| Claimed return | 14% projected IRR. **Gross or net-to-LP not stated.** No equity multiple | 🟢 stated / 🟢 basis absent |
| Distributions | 7% cash-on-cash, paid quarterly starting Year 1 | 🟢 stated |
| Capital return | "Returns progressively over the hold." Mechanism (refi, partial sale, return-of-capital characterization) not stated | 🟢 stated / mechanism absent |
| Debt | Not stated: amount, LTV, fixed or floating, maturity, rate cap, interest-only period | 🟢 absent |
| Fees / waterfall / pref | Not stated | 🟢 absent |

## 2. Return Stress-Test

**Swing assumptions:** (1) whether 14% is gross or net, (2) exit value / exit cap, (3) whether the 7% yield is covered by in-place operations through the hold.

All scenarios below use quarterly 7% CoC distributions, with all capital assumed returned at exit. That is the conservative reading of "progressively." Hold periods of 5 and 7 years are 🔴 **assumed**, because no hold was disclosed.

| Case | Assumption | LP IRR (5-yr hold) | LP IRR (7-yr hold) | Tag |
|---|---|---|---|---|
| Base (as pitched) | 14% IRR. Needs exit equity of ≈1.44x (5 yr) / ≈1.71x (7 yr) on top of the 7% stream; implied equity multiple ≈1.79x / ≈2.20x | 14.0% | 14.0% | 🔴 |
| Bull | 7% held, exit at 2.0x equity | 20.8% | 16.1% | 🔴 |
| Bear (flat exit) | 7% held, exit returns only 1.0x equity (exit-cap expansion or flat rents wipe out appreciation) | 7.2% | 7.2% | 🔴 |
| Severe bear | 7% for Years 1–2, cut to 4% after (debt-service or expense pressure), exit at 0.85x | 2.4% | 3.0% | 🔴 |

**The 7% stream protects the downside on timing.** Even at a flat exit the LP still makes ≈7%, because about half the return is paid in cash along the way. A deal that defers distributions to exit has no such floor.

**Net-to-LP vs comparator** (`scripts/benchmark_comparator.py`, multifamily-equity → VNQ 4.92% 10yr):

| If 14% is… | Net-to-LP | Premium over VNQ | Over 10yr Treasury (5.18%) | Hurdle (7-yr lock-up: ~400–600bps) | Read |
|---|---|---|---|---|---|
| Net-to-LP | 14.0% | 908bps | ≈882bps | Clears comfortably (also clears the 5-yr ~300–400bps band) | 🔴 basis unconfirmed |
| Gross, with a typical `02` fee stack | ≈9.7% (7 yr) / ≈9.3% (5 yr) | 479bps (7 yr) | ≈453bps | **Clears, thin:** lower half of the band | 🔴 fees assumed |

Rule 2 (never gross-to-gross): **the comparison can't be settled until the GP states the net-to-LP IRR.** The gap between the two readings is ≈430–470bps a year. It decides whether this deal is comfortably compensated for illiquidity or barely compensated. Clearing the hurdle is necessary, not sufficient. Per the `05` dispersion note, the median private-RE fund lands well below the marketed top-quartile figure, and a single-asset deal carries concentration risk that VNQ diversifies away.

## 3. Where LP Returns Come From

- **Cash flow vs exit (🔴, hold assumed).** Under the base case, the 7% stream supplies ≈44% of total LP profit at a 5-yr hold and ≈41% at 7 yr. The exit supplies ≈56% / ≈59%. That sits **just under the 60% exit-dependence threshold (`GEN-08`)**, and it assumes no capital comes back before exit. If capital really does come back "progressively," the exit share falls further. `GEN-08` is **not fired**: the split rests on an assumed hold and an assumed capital-return schedule. It routes to `Q-DS-01` as a must-ask.
- **Leverage (🟡 inferred, from `05` unlevered overlay).** NCREIF NPI unlevered income runs ≈4.8% a year (residential total return 5.3% in 2025), and the 10yr Treasury is 5.18%. Mortgage debt prices above the Treasury, so at today's rates borrowing likely costs more than an average stabilized asset yields in income. Leverage at that spread pushes cash yield *down*, not up. **A 7% levered cash yield from Year 1 is therefore above what in-place income plus conventional leverage usually supports.** It implies one or more of:
  - an above-market going-in yield
  - interest-only or bought-down debt, possibly floating with a rate cap
  - distributions partly funded from reserves or raised capital, which is return of capital labeled as yield

  The last two are where this pitch can fail. An interest-only period or a rate cap that ends mid-hold cuts the 7% (the severe-bear row above). Distributions funded from capital overstate the operating return. `GEN-07` (financing story) **can't be measured** without debt terms, so it is not fired. It routes to `Q-DS-02`, `Q-RISK-02` and `Q-RISK-03`.
- **What the 14% needs at exit (🔴).** ≈1.44–1.71x equity at sale on top of the 7% stream. The exit cap behind that is undisclosed, so `EQUITY-06` (exit cap below going-in) can't be checked. It routes to `Q-EXIT-01`.

## 4. Fee Stack Summary

**Disclosed fees: none. Gross-to-net drag is not computable from the disclosure, and that is the finding (`GEN-16`).**

`scripts/fee_drag_calculator.py` runs:

| Run | Inputs | Net LP IRR | Total drag |
|---|---|---|---|
| Disclosed-only | 14% gross; every fee, carry and pref passed as `0` (none disclosed); hold ASSUMED 7 | 14.0% | **0bps.** Not a real result: it only shows that nothing was disclosed |
| Illustrative, typical `02` stack | 14% gross; ASSUMED 2% acquisition, 1.5% annual AM, 1% disposition, 0.3% admin, 20% promote over 8% pref, 100% catch-up; 7-yr hold | ≈9.71% | **≈429bps/yr** (recurring 180, one-time 43, promote 206) |
| Same, 5-yr hold | As above, hold ASSUMED 5 | ≈9.32% | **≈468bps/yr** (recurring 180, one-time 60, promote 228) |

Every input in the illustrative rows is 🔴 ASSUMED and appears in §6 as a gap. **What it tells you:** if 14% is gross and the stack is market-typical, the LP nets roughly 9.3–9.7%. That is below the 12–15% realized value-add band in `01`. If 14% is already net, the property has to produce roughly 18% gross to deliver it under a typical stack. Neither reading can be confirmed until the GP produces the fee schedule and waterfall.

Layers to surface once disclosed (`02`): acquisition, asset management (on equity raised or invested capital?), disposition, loan placement, refinance fee (relevant if a refi is behind "progressive" capital return), IR/admin (tiered by check size?), promote/pref/catch-up, affiliate property-management fees, and any feeder or fund-of-funds wrapper (+50–150bps a year).

## 5. Red Flags

**RED / YELLOW–RED (treat as RED until answered)**
- **`GEN-16` — No fee or waterfall disclosure (YELLOW–RED).** Undisclosed fees still get paid. The ≈430–470bps gap between the gross and net readings is unknowable as presented. 🟢 absent. → `Q-FEE-01`
- **`GEN-15` — Missing financials (YELLOW–RED).** No rent roll, no T-12, no debt terms. Without a T-12 there's no way to check whether in-place NCF covers a 7% Year-1 distribution. 🟢 absent. → `Q-RISK-03`

**YELLOW**
- **`GEN-13` — Single-point projection, no sensitivity or downside case.** One IRR figure with no bear case. The §2 bear rows (7.2%, and 2.4–3.0% severe) are my construction, not the GP's. 🟢 absent. → `Q-DS-03`
- **`GEN-17` — Essential multifamily disclosures absent.** Per `01`: rent roll, T-12, pro forma exit cap with sensitivity, debt structure and maturity, refi assumptions, and GP track record on prior multifamily *exits*. Sub-class (value-add vs core) is also unstated, so the right `01` return band and hold norm can't be pinned. 🟢 absent. → `Q-RISK-03`, `Q-EXIT-01`, `Q-GP-02`

**Considered, not fired (they need a 🔴 assumption or an undisclosed term; each becomes a must-ask):**
- `GEN-08` exit-dependent IRR: ≈56–59% exit share on assumed holds, just under the threshold → `Q-DS-01`
- `GEN-07` financing story: the 7% Year-1 yield vs NPI ≈4.8% unlevered income can't be resolved without debt terms → `Q-DS-02`
- `EQUITY-06` aggressive exit cap: exit cap undisclosed → `Q-EXIT-01`
- `EQUITY-07` refi-dependent plan: "capital returns progressively" may mean a refi, but none is stated, so it is probe-only → `Q-EXIT-02`
- `GEN-09` debt maturity inside hold, and `GEN-10` rate-cap expiry: no debt terms or hold disclosed → `Q-RISK-01`, `Q-RISK-02`
- `GEN-11` J-curve not disclosed: **not fired, and this counts in the deal's favor.** The deal states a distribution shape (quarterly from Year 1, progressive capital return). Milestones and the funding source are still open → `Q-DIST-01`
- `GEN-01` zero co-invest, `GEN-05` GP- vs LP-IRR, `GEN-14` unrealized-only record, `GEN-02` regulatory history: sponsor unnamed, nothing to test → `Q-GP-01`, `Q-GP-02`, `Q-GP-03`
- `EQUITY-01`/`EQUITY-02` waterfall and clawback, `EQUITY-03` catch-up, `EQUITY-04`/`EQUITY-05` pref: undisclosed → `Q-FEE-03`, `Q-FEE-04`
- `GEN-06` affiliate fee stacking → `Q-FEE-02`
- `GEN-18` rent growth in a slowing submarket: geography unstated → `Q-MKT-01`

**Cluster to watch:** if debt turns out to be floating or interest-only, `GEN-07` + `GEN-10` + `EQUITY-07` would form the financing-story / rate-cap cluster. In that case the 7% Year-1 yield is the *symptom* rather than the strength.

No directives to the screener appeared in the deal text.

## 6. Missing Disclosures

Against `01` (multifamily) and `02` (equity syndication):

1. **Gross vs net-to-LP basis of the 14% IRR**, and the equity multiple
2. Sponsor identity, principals, and **realized** multifamily exit track record (net-to-LP)
3. Sub-class and business plan (value-add vs core/core-plus); geography / submarket
4. Hold period; minimum investment; raise size and total capitalization
5. **Complete fee schedule** (acquisition, AM, disposition, financing, refi, admin) and **waterfall** (pref rate, cumulative?, catch-up, promote tiers, deal-by-deal vs whole-of-fund, clawback)
6. **Debt:** amount/LTV, fixed or floating, rate, interest-only period, **maturity**, **rate cap and its expiry**, extension options
7. **Rent roll and T-12 actuals**; going-in cap rate; pro forma exit cap with sensitivity
8. **Source of the 7% Year-1 distribution** (in-place NCF vs reserves or capital) and the mechanism behind "capital returns progressively" (refi proceeds? partial sales? return-of-capital characterization?)
9. GP co-invest amount and terms; affiliated service providers and their fees
10. LP liquidity / transfer provisions; capital-call provisions; K-1 timing

Every fee and hold input used in §§2 and 4 was ASSUMED. Each is a gap above, not a disclosed term.

## 7. GP Alignment

- **Co-invest:** not stated, so cash, size and pari-passu terms are all unknown. 🟢 absent
- **Track record:** none cited. **Unverified.** A realized, net-to-LP record on prior multifamily exits is the `01` essential. 🟢 absent
- **Waterfall alignment:** unknown. The pref, catch-up and promote decide whether the GP gets paid before the LP's 7% stream and capital are secure. 🟢 absent
- **Affiliate fees:** unknown. 🟢 absent
- **One structural read (🟡):** a deal that commits to 7% quarterly from Year 1 and progressive capital return is, *if real*, more LP-aligned on timing than an exit-loaded deal. The GP has to produce cash continuously rather than banking on one sale. Without the source of that cash, though, the commitment is a promise, not alignment.

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID) | Why here | Bad-answer signal |
|---|---|---|---|
| 1 | `Q-FEE-01`: complete fee schedule and full distribution waterfall | `GEN-16` fired | "Standard market fees"; partial list; "the PPM has it" without producing it |
| 2 | Is the 14% IRR gross or net-to-LP, and what is the equity multiple? (Rule 2; ties to `Q-FEE-01` / `Q-GP-02`) | Decides the ≈430–470bps swing | Quotes the same 14% without saying gross or net; offers project-level IRR |
| 3 | `Q-RISK-03`: T-12 actuals, rent roll, complete debt terms | `GEN-15` fired | T-3/T-6 only; rent roll withheld; "confidential until you commit" |
| 4 | `Q-DIST-01`: projected distribution schedule and capital-return milestones. **Plus: what funds the Year-1 7%, in-place NCF or reserves/raised capital?** | Stated distribution terms need their probe; 7% Year-1 vs NPI ≈4.8% income | "We'll distribute when the deal supports it"; no milestones; can't tie the 7% to T-12 NCF; the Year-1 distribution comes out of a reserve line |
| 5 | `Q-DS-01`: share of LP IRR from cash flow vs exit; IRR at a flat exit cap | `GEN-08` at threshold (≈56–59%, assumed hold) | Can't decompose; "real estate always appreciates"; IRR falls below the pref at a flat exit cap |
| 6 | `Q-DS-02`: unlevered, in-place return | `GEN-07` unresolved | Only the levered IRR exists; "leverage is just how the deal works" |
| 7 | `Q-DS-03`: bear case with flat rents, higher exit cap, no refi | `GEN-13` fired | Single-point pro forma; "we underwrite conservatively" with nothing to show |
| 8 | `Q-EXIT-02`: does "capital returns progressively" depend on a refinance, and what happens to distributions if the refi isn't available? | `EQUITY-07` probe | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen" |
| 9 | `Q-RISK-01`: debt maturity vs hold; refi/extension plan | `GEN-09` probe | Maturity falls inside the hold; "we'll refinance" with no terms |
| 10 | `Q-RISK-02`: rate-cap expiry vs maturity; extension cost | `GEN-10` probe (relevant if floating or IO is what supports the 7%) | Cap expires before maturity; cost not modeled; "rates should be lower by then" |
| 11 | `Q-EXIT-01`: exit cap vs going-in; IRR at exit cap ≥ going-in | `EQUITY-06` probe | Exit cap below going-in with "cap rates will compress"; no sensitivity |
| 12 | `Q-FEE-03`: deal-by-deal or whole-of-fund, and is there a clawback? | `EQUITY-01`/`EQUITY-02` probe | Deal-by-deal with high promote and no clawback; can't explain the catch-up |
| 13 | `Q-FEE-04`: pref rate, cumulative, compounding | `EQUITY-04`/`EQUITY-05` probe | Pref <6% or absent; non-cumulative |
| 14 | `Q-FEE-02`: GP-affiliated providers and their fees | `GEN-06` probe | "All arm's-length" without naming providers; no benchmark |
| 15 | `Q-GP-01`: GP's own capital, on LP terms | `GEN-01` probe | "Sweat equity is our investment"; co-invest is a fee waiver |
| 16 | `Q-GP-02`: track record as net-to-LP IRR on realized exits only | `GEN-05`/`GEN-14` probe; `GEN-17` (no exits cited) | Project-level or GP-level IRR only; "most deals are still performing" |
| 17 | `Q-GP-03`: regulatory action or investor litigation | `GEN-02` probe | "Nothing material"; a search turns up something they didn't disclose |
| 18 | `Q-MKT-01`: submarket supply and absorption behind rent growth | `GEN-18` probe; geography unstated | Metro-level optimism; no supply pipeline acknowledged |
| 19 | `Q-LIQ-01`: exit options before the hold ends | Hold and lock-up undisclosed | "A secondary market may develop"; silence |

**Nice-to-ask**
- `Q-GP-04`: team scale vs AUM. Bad answer: AUM multiplied, team flat; no named asset manager.
- `Q-DIST-02`: capital-call expectations and missed-call consequences. Bad answer: "calls as needed"; punitive dilution buried in the docs.
- `Q-LIQ-02`: K-1 delivery timing. Bad answer: a history of extensions.

## 9. Diligence Checklist (third-party verification)

- [ ] PPM and operating agreement: confirm the fee schedule, waterfall, pref, clawback, capital-call and transfer terms match the GP's answers
- [ ] Background and regulatory search on the sponsor entity and principals (enforcement actions, investor litigation)
- [ ] Lender term sheet / loan documents: rate type, IO period, maturity, extension tests, **rate-cap confirmation and expiry date**
- [ ] T-12 tied to bank statements or tax returns, and rent roll tied to leases: **verify that in-place NCF covers a 7% Year-1 distribution after debt service and reserves**
- [ ] Independent appraisal or BOV, and rent and sales comps for the going-in basis and exit-cap assumption
- [ ] Submarket supply pipeline and absorption from a third-party source
- [ ] Property condition report (operator-level, but it affects reserve adequacy and so the 7%)
- [ ] LP references from the GP's **realized** multifamily deals: did promised distributions actually arrive, and did capital come back on schedule?

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** No GP-behavior or Structural RED fires on stated terms; the deal discloses too little to fire one. The `01` multifamily essentials are substantially absent: no rent roll, no T-12, no exit cap, no sponsor, no realized track record. On top of those, there are no fees, no waterfall, and no statement of whether 14% is gross or net. The core return story can't be underwritten. What *is* stated is favorable in shape. A 7% quarterly yield from Year 1, plus progressive capital return, puts ≈41–44% of profit in hand before exit (on assumed holds) and leaves a ≈7% floor at a flat exit. That is a better risk-timing profile than a back-loaded deal.

**Biggest swing factor:** whether 14% is net or gross. Net clears the 7-yr illiquidity hurdle by a wide margin (908bps over VNQ). Gross with a typical stack is ≈9.3–9.7% net, which only thinly clears the hurdle and sits below the realized value-add band. **Second swing:** whether in-place operations fund the 7% Year-1 yield. If interest-only debt, a rate cap, or capital reserves fund it, the strength becomes the `GEN-07`/`GEN-10` failure mode.

**Re-screen list (send these and I'll re-run it):**
1. Net-to-LP IRR and equity multiple, with fee schedule and waterfall (`Q-FEE-01`)
2. T-12, rent roll, and full debt terms including maturity and any rate cap (`Q-RISK-03`, `Q-RISK-01`, `Q-RISK-02`)
3. Distribution source and the capital-return mechanism (`Q-DIST-01`, `Q-EXIT-02`)
4. Sponsor name and realized net-to-LP track record (`Q-GP-02`)
5. Hold period, exit cap and going-in cap (`Q-EXIT-01`)

**Who it suits, if it re-screens well:** an income-oriented LP who values early, steady cash and lower exit dependence, and accepts a multi-year lock-up. **What would have to be true:**
- 14% is net-to-LP, or the fee stack is light enough that net stays near the `01` realized band (12–15%)
- the 7% is covered by T-12 NCF after debt service
- debt is fixed-rate, or capped through maturity, with maturity beyond the hold
- capital return doesn't hinge on a refi at lower rates
- the GP shows realized multifamily exits, net to LP

---

# Comparison frame — Deal A vs Deal B (Deal B pending)

Deal A's column is filled from the screen above. Paste Deal B and I'll screen it fully, then fill this in.

| Dimension | Deal A | Deal B |
|---|---|---|
| Asset class / deal type | Multifamily, equity syndication (sub-class unstated) | — awaiting |
| Claimed IRR (basis) | 14%, gross/net unstated | — |
| Distribution start | Year 1, quarterly | — |
| Cash yield | 7% CoC | — |
| Capital return | Progressive over hold (mechanism unstated) | — |
| Share of profit from exit (assumed 5–7 yr hold) | ≈56–59% (🔴), lower if capital returns early | — |
| IRR at flat exit (1.0x equity) | ≈7.2% (🔴) | — |
| Fee drag | Not computable; ≈429–468bps/yr if gross with a typical `02` stack (🔴) | — |
| vs VNQ + illiquidity hurdle | Clears comfortably if net; thin if gross | — |
| Fired flags | `GEN-16`, `GEN-15` (YELLOW–RED); `GEN-13`, `GEN-17` (YELLOW) | — |
| Verdict | Pass as presented — insufficient disclosure | — |

**How the timing comparison will work.** Comparing on headline IRR alone is misleading. If Deal B quotes a similar IRR but defers distributions to exit or a refi, its exit share will run well above 60% (`GEN-08`). In that case its flat-exit floor is near zero rather than Deal A's ≈7%, and its risk is concentrated at the sale date (`GEN-11`). Deal A's front-loaded stream is worth something only if it is funded by operations, which is why `Q-DIST-01` is the first question to settle on both deals.
