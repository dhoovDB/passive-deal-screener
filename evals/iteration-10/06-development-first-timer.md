# Eval fixture 06
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pass as presented — insufficient disclosure.** The core return story (25% IRR / 2.5x in 3 years) cannot be underwritten from what was shared, and what *was* shared leans adverse: an exit cap below the going-in basis, no downside case, stacked development + construction-management fees, and a sponsor with no realized ground-up exits.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Development (ground-up) 🟢 — **underlying property type Not stated** (multifamily, industrial, office, etc. changes the risk tier and comparator read) |
| Deal type | Development (equity) 🟡 — inferred from an LP IRR / equity-multiple pitch; capital-stack position not stated |
| Sponsor | Not stated (name); **first ground-up project** 🟢 |
| Geography | Not stated |
| Minimum investment | Not stated |
| Hold | 3 years 🟢 (short end of the `01` development norm of 3–5 years) |
| Raise / total project cost | Not stated |
| Claimed return | 25% IRR / 2.5x equity multiple 🟢 — **basis Not stated** (gross, project-level or net-to-LP unknown) |
| Underwriting | Single pro forma, no downside case 🟢; exit cap underwritten below the going-in basis 🟢 |
| Disclosed fees | 5% development fee + 4% construction management 🟢 (fee bases Not stated; `02` norm bases are total project cost and hard costs respectively) |
| Debt / leverage | Not stated |
| Distribution schedule | Not stated |
| Pref / promote / waterfall | Not stated |
| GP co-investment | Not stated |

**The two headline numbers do not reconcile 🟢 (arithmetic on stated figures).** A 2.5x multiple returned within 3 years implies an IRR of at least ~35.7% (2.5^(1/3) − 1, with all capital in on day 0 and all proceeds at year 3; any earlier distribution or later capital call pushes the IRR *higher*, not lower). A 25% IRR at 2.5x implies roughly 4.1 years of capital outstanding; a 25% IRR over 3 years implies ~1.95x. So one of three things is true 🟡: the hold is really ~4+ years, the IRR and multiple are on different bases (e.g. a project-level multiple next to a net IRR), or one figure is wrong. Any of the three is material for a development deal, where time is the cost.

---

## 2. Return Stress-Test

No downside case was provided (`GEN-13`), so the scenarios below are the screen's own, built on arithmetic. Every scenario other than the sponsor's base is **illustrative 🔴** — it shows sensitivity, it does not decide the verdict.

**Swing assumptions (the 3 that move this deal):**
1. **Exit cap vs going-in basis** — the pro forma already assumes compression (`EQUITY-06`). On a sale-driven development return, every bp of exit cap moves the whole terminal value, and leverage (undisclosed) magnifies it at the equity level.
2. **Construction cost and schedule** — hard-cost overruns against an undisclosed contingency, and delay to stabilization. `01`: realized development returns often fall below target "on construction-cost overruns, financing-cost spikes, or lease-up misses."
3. **Takeout / financing** — construction-loan terms, maturity and the takeout or sale path are undisclosed (`GEN-09`, `GEN-10`, `EQUITY-07` probes). A 3-year plan with a lease-up tail has little room before a loan maturity.

| Scenario | Assumptions | Gross IRR (bullet math) | Net to LP after **disclosed** fees only (`fee_drag_calculator.py`) | vs VNQ 4.92% + hurdle (`benchmark_comparator.py`) |
|---|---|---|---|---|
| Sponsor base / bull | Pro forma delivered as shown: 25%, 3 years, compressed exit cap | 25.0% 🟢 (as claimed) | 22.00% (300 bps/yr drag, floor) | +1708 bps vs ~300–400 bps hurdle → **clears comfortably** |
| Screening base 🔴 | Exit cap held at going-in (compression removed); ~1-year schedule slip; profit trimmed to 2.0x | 2.0x / 4 yr ≈ 18.9% | 16.65% (225 bps/yr) | +1173 bps vs ~300–400 bps → clears |
| Bear 🔴 | Cost overrun absorbs contingency, lease-up miss, exit cap above going-in, sale or takeout at year 5 → 1.5x | 1.5x / 5 yr ≈ 8.4% | 6.60% (180 bps/yr) | +168 bps vs ~300–400 bps → **THIN / FAILS** |
| Tail 🔴 | First-time developer: overrun + delay erase the profit | 1.0x / 4 yr = 0.0% | below zero after fees | fails; LP capital at risk |

Read-outs:
- **If the 25% is already net-to-LP 🔴**, it sits *above* the `01` development target of 18–22% net — a first-time developer projecting above-category returns. If it is gross, the disclosed fees alone pull it to ~22% (top of the target range) before any promote, asset-management or other fee that has not been disclosed. Either way, `01` notes realized development returns "often below target." The basis has to be stated before any comparison is valid (skepticism rule 2: never gross-to-gross).
- **Comparator (`05`, development row):** VNQ 10yr 4.92%; development's *target* premium (≈1300–1700 bps) is the largest in the spread table **and** carries the widest dispersion — `05` says discount it heavily for realized-below-target. A 3-year lock-up needs ~300–400 bps over VNQ (`05` illiquidity tiering).
- **Treasury floor:** the 10yr is 5.18% and the 2yr 4.87% (FRED, 2026-09-24) — a 3-year hold's risk-free point sits between them. The bear case's 6.6% net is only ~140–175 bps over a risk-free Treasury for a single-asset, first-time ground-up development.
- **Dispersion (Preqin via CAIS, 2001–2017 vintages):** opportunistic real estate — the nearest strategy analog 🟡 — shows an 11.0% median net IRR with a 13.0-point interquartile range, the widest of the three strategies. A 25% projection is a top-of-the-distribution claim; the median outcome for this risk class is less than half of it.
- **Unlevered overlay:** NCREIF NPI trailing four quarters to Q2 2026 is 5.00%, almost entirely income (Q2 2026: 1.17% income, 0.12% appreciation). A development deal produces *no* in-place income during construction, so its entire return is value creation plus exit pricing; underwriting cap compression on top of that, against an index showing near-zero appreciation, is the financing-story pattern (`GEN-07` probe, §3).

**Bottom line for §2:** the deal clears the lock-up *only if the sponsor's own pro forma is delivered*. With no downside case, the bear-case shape (which fails the hurdle) is undisproven.

---

## 3. Where LP Returns Come From

- **Cash flow:** effectively none during the hold 🟡. Ground-up development has no in-place income at entry; construction plus lease-up consumes most of a 3-year window. No distribution schedule was given (`GEN-11`).
- **Exit / terminal value:** **>60% of the return, almost certainly close to all of it 🟡 → `GEN-08` (RED).** The 2.5x is realized at sale (or refinance — not stated) of the completed asset.
- **Exit-cap compression:** **stated 🟢 → `EQUITY-06` (RED).** Part of the exit value is the market paying a lower cap at exit than the going-in basis, not value the sponsor builds. The size of that contribution is undisclosed; the must-ask is the IRR at an exit cap equal to or above going-in (`Q-EXIT-01`, `Q-DS-01`).
- **Leverage:** **Not stated 🔴.** Development equity is typically one slice of a construction-loan-funded stack, but this deal's LTC, rate and structure are unknown, so the leverage share of the return cannot be measured. `GEN-07` (financing story) is therefore **probed, not fired** — two of its three legs are present (exit-dependence and cap compression); the leverage leg is the must-ask `Q-DS-02`.

**Read:** this is a sale-dependent development bet with cap compression layered on top. `EQUITY-06` + `GEN-08` together are the visible part of the financing-story cluster `03` describes; if the leverage answer comes back high, add `GEN-07` and name it a financing story outright.

---

## 4. Fee Stack Summary

| Fee | Disclosed | `02` norm | Read |
|---|---|---|---|
| Development fee | 5% 🟢 (base Not stated) | 3–5% of total project cost, one-time; aggressive >6% **or split across both a development fee and a CM fee** | Top of range — and split (below) |
| Construction management | 4% 🟢 (base Not stated) | 3–5% of hard costs; aggressive >6% | In range on its own |
| **Combination** | Both charged 🟢 | `02`: charging a development fee *and* a CM fee is the aggressive pattern | **Aggressive by `02`'s definition** — two layers for overlapping construction-period oversight |
| Acquisition / land fee | Not stated | 1–2% of equity, applies to development | Unknown |
| Asset management | Not stated | 1–2% of equity, annual | Unknown |
| Disposition | Not stated | 0.5–1% of sale price | Unknown — and the exit *is* the return here |
| Loan placement | Not stated | 0.5–1.5% of loan amount | Unknown; a construction loan and a takeout could each carry one |
| Admin / IR | Not stated | 0.1–0.5% of equity or $1–3k/LP | Unknown |
| Promote / pref / catch-up | Not stated | 15–30% above a 6–10% pref | Unknown — the largest drag item in most structures |
| Construction contingency reserve | Not stated | 5–10% of hard costs; <5% under-reserved, >15% padding the fee base | Unknown — and a padded budget also inflates the fee base of both disclosed fees |

**Gross-to-net drag: ≥300 bps/yr — the total is not computable from this disclosure, and that is the finding.**

- **Disclosed-only floor 🟢/🟡:** `fee_drag_calculator.py --gross-irr 25 --hold-years 3 --acquisition-fee 9` with every undisclosed fee, carry and hurdle passed as `0` → **300 bps/yr**, net ~22.0%. (The calculator has no development-fee or CM slot; the two disclosed fees, 5% + 4% = 9%, were entered together in the one-time-fee slot. The drag arithmetic is identical for any one-time slot.) This treats both fees as a percentage of LP equity. **It understates the real drag**: `02` puts these fees on total project cost and hard costs, which on a debt-funded development are larger than the LP equity base.
- **Fee-base arithmetic 🔴 (illustrative only):** if equity were 40% of total project cost, the 5% development fee alone would equal 12.5% of LP equity, ~417 bps/yr over a 3-year hold, before the CM fee. The equity share is not disclosed, so the true figure cannot be fixed.
- **Illustrative full stack 🔴:** adding `02`'s worked-example terms for the undisclosed items (ASSUMED: 20% carry over 8% pref, 100% catch-up, 1% disposition, 1.5% asset management, 0.3% admin) → **934 bps/yr**, net ~15.7%. Every one of those six ASSUMED inputs is a §6 gap.
- **Short holds magnify one-time fees.** `02`: a one-time fee spread over 3 years drags ~3x as hard per year as the same fee over 10. The 9% nominal sits on a 3-year clock.

Also unknown: whether the development fee is capitalized in the project budget (in which case the 25% may already be net of it at project level — but then the 25% is a project IRR, not a net-to-LP IRR) and which entity receives the CM fee (`GEN-06`).

---

## 5. Red Flags

**RED**
- **`EQUITY-06` — Exit cap below going-in 🟢.** The headline IRR bakes in unproven cap compression; LP exposure is the whole terminal value repricing at a flat or higher cap, with no sensitivity shown. → `Q-EXIT-01`
- **`GEN-08` — Exit-dependent IRR 🟡.** A 3-year ground-up deal has effectively no in-place cash flow; well over 60% of the LP return comes from the sale. The return is a future-sale bet. → `Q-DS-01`
- **`GEN-14` — No realized track record on this strategy 🟢.** This is the sponsor's first ground-up project, so no realized development exit exists to verify. `01`: development experience "is not fungible with acquisition experience," and the essential disclosure is the GP's last three development exits with realized timing and budget vs underwritten — here, zero. (The sponsor's non-development record was not cited at all; `GEN-05` — project- vs LP-level IRR — is not testable yet and is probed via the same question.) → `Q-GP-02`

**YELLOW–RED (treated as RED until answered)**
- **`GEN-06` — Affiliate fee stacking 🟡.** The development fee and the CM fee both appear to flow to the sponsor or its affiliates; together they are the aggressive "split" pattern in `02`. Both are earned during construction, regardless of LP outcome, by a first-time developer. → `Q-FEE-02`
- **`GEN-16` — No waterfall disclosure, partial fee disclosure 🟢.** Pref, promote, catch-up, waterfall structure and every non-construction fee are absent; gross-to-net drag is unknowable (§4). → `Q-FEE-01`
- **`GEN-15` — Missing financials (debt terms) 🟢.** No construction loan, LTC, rate, maturity or takeout terms. For ground-up the rent roll / T-12 don't exist yet; the hard-cost budget and full debt terms are the equivalent. → `Q-RISK-03`

**YELLOW**
- **`GEN-13` — Single-point pro forma, no downside case 🟢.** Fragility to the three swing assumptions (§2) is concealed; the screen's own bear case fails the illiquidity hurdle. → `Q-DS-03`
- **`GEN-11` — No distribution schedule 🟢**, compounded by an **IRR/multiple pair that does not reconcile to a 3-year hold** (§1). Whether capital is called in tranches, when anything comes back, and the real duration are all unknown. → `Q-DIST-01`
- **`GEN-17` — Essential development disclosures absent 🟢.** Entitlement/permit status, hard-cost budget with contingency %, debt structure with takeout, absorption assumptions with comps, last three development exits (`01`). → `01`-baseline question (§8)

**Probed, not fired (need a 🔴 fact to decide):**
- `GEN-07` (financing story) — two of three legs present; leverage undisclosed → `Q-DS-02`.
- `GEN-01` (zero co-invest) → `Q-GP-01`. `GEN-02` (regulatory/litigation) → `Q-GP-03`. `GEN-05` (GP- vs LP-IRR) → `Q-GP-02`.
- `GEN-09` (maturity inside the plan) and `EQUITY-07` (refi-dependent) — hold stated, debt maturity not → `Q-RISK-01`, `Q-EXIT-02`. `GEN-10` (rate-cap expiry) — if the construction loan floats → `Q-RISK-02`.
- `EQUITY-01` / `EQUITY-02` (deal-by-deal, no clawback) → `Q-FEE-03`. `EQUITY-04` / `EQUITY-05` (pref) → `Q-FEE-04`.
- `GEN-18` (absorption / rent-growth in an oversupplied submarket) — market not stated → `Q-MKT-01`. `GEN-19` — only if the asset turns out to be office → `Q-MKT-02`.

**Clusters**
- **Financing-story cluster (partial): `EQUITY-06` + `GEN-08`**, with `GEN-07` pending the leverage answer. Per `03`, when two or three fire together the deal should be called a financing story; two have fired. Paired with `GEN-13`, there's no evidence the return survives a flat exit cap.
- **Alignment cluster: `GEN-14` + `GEN-06` (+ `GEN-01` unanswered).** A first-time developer collecting two construction-period fees, with no disclosed co-invest, gets paid before the LP's untested outcome is known.

---

## 6. Missing Disclosures

Against the `01` development baseline and the `02` development/equity fee inventory:

**Essential development disclosures (`01`) — all absent**
- Entitlement and permit status (entitled-but-not-permitted is "a different deal than shovel-ready")
- Hard-cost budget with contingency % (`02` norm 5–10% of hard costs)
- Debt structure: construction loan amount / LTC, rate (fixed vs floating), rate cap and expiry, maturity and extensions, construction-to-perm vs separate takeout
- Market absorption assumptions with comp evidence
- GP's last three development exits, realized timing and budget vs underwritten (none exist — so: what substitutes for them on the team)

**Return-story disclosures**
- Property type and geography
- IRR and multiple basis (gross / project-level / net-to-LP), and why they do not reconcile to a 3-year hold
- Going-in and exit cap figures, and the IRR at an exit cap ≥ going-in
- Distribution schedule and capital-call schedule
- Any downside / sensitivity case

**Fee and structure disclosures (`02`)**
- Basis of the 5% development fee and the 4% CM fee (project cost? hard costs? equity?), and whether either is capitalized in the budget
- Which entities receive the development and CM fees (affiliate or third party)
- Acquisition / land, asset-management, disposition, loan-placement, admin/IR fees
- Preferred return (rate, cumulative?, compounding?), promote, catch-up, split tiers
- Waterfall structure (deal-by-deal vs whole-of-fund) and clawback
- The six inputs the illustrative fee run had to ASSUME: carry, hurdle, catch-up, disposition fee, asset-management fee, admin fee

**Sponsor and offering basics**
- Sponsor identity, GP co-investment (amount, cash, pari-passu?), realized track record on any strategy
- Minimum investment, total raise, total project cost
- LP liquidity provisions before the hold ends

---

## 7. GP Alignment

- **Co-investment:** Not stated 🔴. Unverified. With fees front-loaded into construction, cash co-invest on pari-passu terms is the main thing that would put the sponsor's money beside the LP's (`GEN-01` probe).
- **Track record (realized, net-to-LP):** **None on this strategy 🟢** — first ground-up project. Nothing else was cited, so the sponsor's overall record is **unverified**. `01` says development experience is not fungible with acquisition experience; any acquisition track record does not substitute.
- **Waterfall alignment:** Not stated 🔴 — pref, promote, catch-up and clawback unknown (`GEN-16`).
- **Affiliate fees:** 5% development + 4% CM, both apparently sponsor-side 🟡 (`GEN-06`). Both are paid during construction, before value is proven, regardless of LP outcome. For a first-time developer, the fee stream is the most certain part of the deal's economics, and it goes to the GP.
- **Net read:** alignment is asserted, not structural, on what was shared. Nothing disclosed ties the sponsor's payout to the LP's realized return.

---

## 8. Questions for the GP

**Must-ask**

| # | Question (`04` ID → `03` flag) | Bad-answer signal (the specific dodge) |
|---|---|---|
| 1 | `Q-DS-01` → `GEN-08`, `EQUITY-06`: What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Can't or won't decompose the IRR; pivots to "real estate always appreciates"; the IRR collapses below pref at a flat exit cap. |
| 2 | `Q-EXIT-01` → `EQUITY-06`: Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in? | "Cap rates will compress"; the IRR breaks at a flat exit cap; no sensitivity offered. |
| 3 | `Q-DS-03` → `GEN-13`: What is the return under a bear case — cost overrun, delay, higher exit cap, no refinance/takeout on assumed terms? | A single-point pro forma with no downside; "we underwrite conservatively" with nothing to show; the bear case is still a gain. |
| 4 | `Q-DS-02` → `GEN-07`: Strip out leverage and cap-rate compression — what is the unlevered return on cost? | Treats the levered IRR as the only relevant figure; no unlevered view exists; "leverage is just how the deal works." |
| 5 | `Q-GP-02` → `GEN-14`, `GEN-05`: Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only — and since this is your first ground-up project, who on the team has realized development exits? | Offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized; points to acquisition deals as development experience. |
| 6 | `Q-FEE-02` → `GEN-06`: Which service providers are GP-affiliated (who receives the development fee and the CM fee), what do they charge, on what base, and are those rates third-party-benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark offered. |
| 7 | `Q-FEE-01` → `GEN-16`: Can you provide the complete fee schedule and the full distribution waterfall? | "Standard market fees"; partial list; "the PPM has it" without producing it; fees surface only after commitment. |
| 8 | `Q-FEE-04` → `EQUITY-04`, `EQUITY-05`: What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding? | Pref below 6% or absent; non-cumulative. |
| 9 | `Q-FEE-03` → `EQUITY-01`, `EQUITY-02`: Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback? | Deal-by-deal with high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." |
| 10 | `Q-GP-01` → `GEN-01`: How much of your own capital is in this deal, on the same terms as LPs? | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms than LPs. |
| 11 | `Q-GP-03` → `GEN-02`: Have you or your principals faced any regulatory action, enforcement, or investor litigation? | Deflects to "nothing material"; blames the LP/regulator; a search surfaces something they didn't disclose. |
| 12 | `Q-RISK-03` → `GEN-15`: Can you provide complete debt terms and the hard-cost budget (the ground-up equivalent of T-12 and rent roll)? | Terms withheld; "the financials are confidential until you commit." |
| 13 | `Q-RISK-01` → `GEN-09`: When does the construction debt mature relative to the projected hold, and what's the extension or takeout plan? | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. |
| 14 | `Q-EXIT-02` → `EQUITY-07`: Does the business plan depend on a refinance or takeout loan, and what happens to distributions if it isn't available on the assumed terms? | Distributions or capital return require a refi at lower rates; no fallback; "the refi market will reopen." |
| 15 | `Q-RISK-02` → `GEN-10` *(if the construction loan floats)*: When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| 16 | `Q-DIST-01` → `GEN-11`: What is the projected distribution schedule, at what milestones does LP capital start returning — and how do a 25% IRR and a 2.5x multiple both hold over 3 years? | "We'll distribute when the deal supports it" with no milestones; an IRR quoted with no distribution timing; can't reconcile the IRR and the multiple. |
| 17 | `Q-MKT-01` → `GEN-18`: What submarket supply pipeline and absorption data support the lease-up and rent assumptions? | Metro-level optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged. |
| 18 | `03` `GEN-17` response, `01` development baseline: What is the entitlement and permit status, the hard-cost budget and contingency %, and the absorption comp set? | Entitled-but-not-permitted presented as shovel-ready; contingency below `02`'s 5% floor or not broken out; absorption asserted without comps. |
| 19 | `Q-LIQ-01`: What are my options if I need to exit before the hold ends? | "A secondary market may develop"; "we'll try to accommodate"; silence. (An honest "there is none" is a *good* answer.) |

**Conditional must-ask**
- `Q-MKT-02` → `GEN-19` — *only if the asset is office or another `01` variable class*: How does the underwriting reflect post-2020 physical occupancy and sublease overhang? Bad answer: leans on a pre-2020 baseline; quotes leased occupancy only.

**Nice-to-ask**
- `Q-DIST-02`: When are capital calls expected, and what's the consequence of a missed or late call? Bad answer: "calls as needed" with no notice period; punitive dilution buried in the docs. (Relevant here — development equity is often called in tranches, and the call pattern feeds the IRR/multiple puzzle.)
- `Q-LIQ-02`: When will K-1s be delivered, and have they historically arrived before the filing deadline? Bad answer: "as soon as we can"; a history of extensions.
- `Q-GP-04` → `GEN-04`: How have headcount and monitoring capacity grown alongside AUM? Bad answer: "we're lean and efficient" as the whole answer; no named asset manager. (Not escalated; `GEN-04` has not fired.)

---

## 9. Diligence Checklist

Third-party verification still needed before a re-screen would rely on any answer:
- [ ] **PPM and operating agreement** — confirm the fee schedule (both disclosed fees, their bases, every undisclosed fee), pref, promote, catch-up, waterfall type and clawback in the actual documents.
- [ ] **Background / regulatory check** on the sponsor and principals — SEC, FINRA and state actions, investor litigation (independent of the `Q-GP-03` answer).
- [ ] **Entitlement and permit status** confirmed with the municipality, not the sponsor deck.
- [ ] **Construction lender** — term sheet or commitment: amount, LTC, rate, cap, maturity, extensions, takeout terms.
- [ ] **Appraisal / market study** — absorption comps and the cap-rate evidence behind both the going-in basis and the exit cap.
- [ ] **Budget and contingency** — the hard-cost budget's contingency % against `02`'s 5–10% band.
- [ ] **Realized track record** — verify any cited exits (closing statements, LP distribution records), and verify the development credentials of whichever team member or partner is claimed to cover the sponsor's first-time gap.
- [ ] **Affiliate entities** — identify who receives the development and CM fees and confirm the relationship to the GP.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Development's essential disclosures (`01`) are substantially absent: no property type, no geography, no entitlement status, no budget or contingency, no debt terms, no absorption evidence, no waterfall. Even the headline cannot be pinned down — 25% IRR and 2.5x do not reconcile over a 3-year hold, and the IRR's basis (gross, project, net) is unstated. There is too little to underwrite the core return story, so a merits verdict is not yet possible.

What *was* disclosed points the wrong way, and it would not disappear with more paperwork:
- the return depends on the exit (`GEN-08`) and assumes the exit cap compresses (`EQUITY-06`) — two of the three financing-story legs;
- no downside case exists (`GEN-13`), and the screen's own bear case (~6.6% net after disclosed fees alone) fails the 3–5-year illiquidity hurdle over VNQ and barely clears the Treasury curve;
- the sponsor has no realized development exits (`GEN-14`) yet collects both a development fee and a CM fee — the aggressive split pattern in `02` (`GEN-06`).

**Biggest swing factor:** the exit cap. The IRR at an exit cap equal to or above the going-in basis, with the construction schedule stressed, is the single number most likely to collapse the story. Second: whether a first-time developer can deliver on budget and schedule, which no document can verify yet.

**Re-screen list (all required to move off "as presented"):**
1. Property type, geography, sponsor identity, raise and total project cost.
2. Reconciled IRR and multiple on a stated **net-to-LP** basis, with the distribution and capital-call schedule.
3. IRR at an exit cap ≥ going-in, plus a bear case (cost overrun, ~1-year delay, no takeout on assumed terms).
4. Complete fee schedule with bases and recipients, plus pref, promote, catch-up, waterfall type and clawback.
5. Construction debt terms and takeout plan; unlevered return on cost.
6. Entitlement/permit status, hard-cost budget with contingency %, absorption comps.
7. GP cash co-invest, and the realized development record of whoever on the team fills the first-time-developer gap.

**Who it could suit, and what would have to be true.** Only an LP who can lose the whole position, can tolerate a lock-up longer than the stated 3 years, and treats this as a deliberate bet on a sponsor's first development. Even then, a re-screen should support a merits verdict above Pass only if: the deal clears its pref at a flat-or-higher exit cap; contingency sits within `02`'s 5–10% band; the debt matures after a realistic stabilization date with an extension path; the GP has meaningful cash co-invest on pari-passu terms; and someone on the team has realized ground-up exits that match their underwriting.
