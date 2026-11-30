# Eval fixture 06
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict: Pass as presented — insufficient disclosure.** A first-time ground-up developer is asking LPs to fund a single-scenario, exit-dependent pro forma that assumes cap-rate compression, carries a stacked development + construction-management fee, and discloses almost none of what a development deal must disclose. The two headline figures (25% IRR and 2.5x over 3 years) also do not reconcile with each other.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Development (ground-up) 🟢. Product type (multifamily, industrial, etc.) **Not stated** |
| Deal type | Development (equity) 🟡 (inferred from IRR / multiple framing; position in the capital stack not stated) |
| Sponsor | **Not stated** by name. First ground-up project 🟢 |
| Geography | **Not stated** |
| Minimum investment | **Not stated** |
| Hold | 3 years 🟢 (short end of the 3–5 yr development norm, `01`) |
| Raise / total capitalization | **Not stated** |
| Claimed return | 25% IRR / 2.5x equity multiple 🟢. Gross or net to LP: **Not stated** |
| Underwriting | Single pro forma, no downside case 🟢. Exit cap below going-in basis 🟢 |
| Fees disclosed | 5% development fee + 4% construction management 🟢 (fee bases not stated) |
| Debt | **Not stated** (amount, LTC, rate, maturity, takeout) |
| Waterfall / pref / promote | **Not stated** |
| GP co-invest | **Not stated** |

---

## 2. Return Stress-Test

**The headline figures don't reconcile.** 🟢 (arithmetic on stated figures)
- 25% IRR held for 3 years compounds to **~1.95x**, not 2.5x.
- 2.5x returned at the end of year 3 implies **~35.7% IRR**, not 25%.
- 2.5x at a 25% IRR implies capital is out for **~4.1 years**.

So one of three things is true: the hold is really ~4+ years (construction plus lease-up running past 3), the two figures come from different cash flows (e.g. a project-level multiple next to an LP-net IRR), or the model has an error. Any of the three is material. The GP must reconcile this before anything else is underwritten (`Q-DIST-01`, `GEN-11`).

**Scenarios.** The base case is the sponsor's figure. The bull and bear cases are illustrative, because no cost, leverage or exit-cap inputs were provided. They assume 60% loan-to-cost and all profit realized at sale 🔴. For the pro forma's 2.5x to hold at 60% LTC, exit value must be **~1.6x total project cost** before interest and fees 🔴.

| Case | Swing assumptions | Equity multiple | IRR (equity level, pre-promote) | vs VNQ 4.92% + ~300–400 bps hurdle |
|---|---|---|---|---|
| Bull | Pro forma delivered as written. It already embeds cap compression, so no upside case is credible beyond it | 2.5x (stated) | 25% (stated; see reconciliation) | +2,008 bps, clears |
| Base (fee-adjusted, illustrative) | Pro forma, with the dev + CM fees treated as LP drag (§4) | n/a | ~18.7% (no promote) / ~14.5% (if a 20% promote over 8% pref applies) 🔴 | +1,375 / +954 bps, clears |
| Bear | Exit cap reset to ≈ going-in (exit value −15%), +10% cost overrun funded by equity, 1-year delay | ~1.52x | ~11.0% over 4 yrs | +614 bps, clears, before promote and before the delay's extra interest carry |
| Severe | Exit value −25%, +15% overrun, 1.5-year delay | ~1.09x | ~1.9% over 4.5 yrs | −299 bps, **fails outright** |

**The 2–3 swing assumptions:** (1) **exit cap** (underwritten below going-in, see §3); (2) **hard-cost overrun / contingency** (not disclosed); (3) **schedule and lease-up timing** (a first-time developer on a 3-year ground-up hold).

**Benchmark read** (`scripts/benchmark_comparator.py`, development → VNQ): the claimed 25% clears VNQ's 4.92% 10-yr by ~2,000 bps against a ~300–400 bps hurdle for a 3-year lock-up. But `05` says to discount development's *target* premium heavily. The claim is also **above** the category's own 18–22% target net range (`01`), and realized development returns "often below target." Two more problems: whether 25% is net is unknown, and the bear case shows equity-level returns falling to ~11% (before promote) on ordinary development misses. So the cushion is far thinner than the headline spread suggests. At the 10-yr Treasury (5.18%), the severe case also trails the risk-free rate 🔴.

---

## 3. Where LP Returns Come From

- **Cash flow: ~0%** 🟡. A 3-year ground-up hold spends most of its life in construction and lease-up, with little or no distributable operating cash before sale.
- **Exit: ~100%** 🟡. Essentially the entire return is terminal value. **>60% threshold breached → `GEN-08` (RED).**
- **Cap-rate assumption: stated as favorable** 🟢. The exit cap sits below the going-in basis → **`EQUITY-06` (RED).** One nuance the GP must clear up: in ground-up development, a sale cap below *yield-on-cost* is the normal development spread, which is the thesis itself. A sale cap below *today's market cap for comparable stabilized product* is a cap-compression bet. "Going-in basis" doesn't say which. Until the GP shows the exit cap against current market caps, treat it as compression baked into the headline.
- **Leverage: unknown** 🔴. No debt terms were disclosed. The unlevered overlay (`05`): NCREIF NPI unlevered institutional RE returned **5.00%** (trailing 4 quarters to Q2 2026), almost entirely income. That leaves **~20 points** of the claimed 25% to be explained by construction leverage, the development spread, and the assumed exit cap. That is the **financing-story cluster** (`GEN-07` + `GEN-08` + `EQUITY-06`). `GEN-08` and `EQUITY-06` fire on stated/inferred facts. `GEN-07` is probable 🟡 but needs the leverage disclosure to confirm.

**Read:** this is a sale-price bet with leverage and a compression assumption layered on top, and no downside case to show what happens if any of them miss.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Development fee | 5% 🟢 (basis not stated; `02` convention = total project cost) | 3–5% of total project cost, one-time | Top of range on its own |
| Construction management | 4% 🟢 (basis not stated; `02` convention = hard costs) | 3–5% of hard costs | In range on its own |
| **Dev fee + CM combined** | Both charged 🟢 | `02`: aggressive if ">6% or split across both a development fee *and* construction management fee" | **Aggressive on `02`'s own test.** The GP is paid twice for overseeing the same build |
| Construction contingency | Not stated | 5–10% of hard costs | Unknown. A padded contingency also inflates the fee base the 5% dev fee is charged on |
| Acquisition / land fee | Not stated | 1–2% of equity | Unknown |
| Asset management | Not stated | 1–2% of equity, annual | Unknown |
| Loan placement (construction loan) | Not stated | 0.5–1.5% of loan | Unknown (debt is near-certain in ground-up) |
| Disposition | Not stated | 0.5–1% of sale price | Unknown |
| Promote / pref / catch-up | Not stated | 15–30% over 6–10% pref | Unknown; the largest drag line in most deals |
| Admin / IR | Not stated | 0.1–0.5% of equity | Unknown |
| Fee recipient (affiliate?) | Not stated | — | `GEN-06` probe |

**Gross-to-net drag:** **not computable from disclosure. That is the finding.**
- **On disclosed inputs only:** the calculator returns **0 bps.** Every undisclosed fee was entered as 0, and the script has no input for fees charged on project cost.
- **Illustrative, the two disclosed fees only:** converted to an equity basis at an assumed 60% LTC with hard costs 65% of total cost 🔴, dev + CM ≈ **19% of LP equity**, one-time. Over a 3-year hold that is **≈633 bps/yr** (range ≈507–844 bps/yr across 50–70% LTC 🔴).
- **Illustrative total:** add a market-typical 20% promote over an 8% pref with 100% catch-up 🔴 and total drag ≈ **1,054 bps/yr**, taking a 25% gross to **≈14.5% net**.

Two caveats. If the 25% already capitalizes these fees into the project budget, the drag sits in the cost basis (a lower yield-on-cost) rather than coming off the 25%. Either way, LPs fund the fees, and the fees are paid during construction whether or not the project succeeds. Every input above marked 🔴 is a §6 gap.

---

## 5. Red Flags

**RED**
- **`EQUITY-06` — Exit cap below going-in basis** 🟢. Unproven cap compression is baked into the headline IRR. If the exit cap only reverts to going-in, the bear case cuts the equity multiple from 2.5x to ~1.5x 🔴. LP exposure: the return depends on the market paying a better price at sale than today. (Development nuance in §3: the GP must show whether this is the normal yield-on-cost spread or compression against current market caps.)
- **`GEN-08` — Exit-dependent IRR** 🟡. ~100% of the return comes from terminal value on a 3-year ground-up hold. LP exposure: there is no income cushion. If the sale market is closed in year 3, the LP's capital waits, or is sold into a weak market.
- **`GEN-14` — No realized track record in this strategy** 🟢. This is the sponsor's first ground-up project, so there are zero realized development exits. `01` is explicit that development experience isn't fungible with acquisition experience. LP exposure: entitlement, budget, schedule and lease-up execution are untested by this GP. Every bear-case swing in §2 sits in the GP's least-proven skill set. (The `GEN-05` probe also applies: any prior track record cited must be net-to-LP, realized.)
- **`GEN-07` — Financing story, probable** 🟡. The cluster with `GEN-08` + `EQUITY-06`: ~20 points over the 5.00% unlevered NPI baseline, with leverage undisclosed. Confirmation needs the capital stack (`Q-DS-02`).

**YELLOW–RED** (treat as RED until answered)
- **`GEN-16` — Fee / waterfall disclosure incomplete** 🟢. Two fees were disclosed. Pref, promote, catch-up, asset management and the waterfall were not. LP exposure: the drag in §4 ranges from ~600 to 1,000+ bps/yr depending on undisclosed terms.
- **`GEN-06` — Affiliate fee stacking** 🟡. The dev fee plus the CM fee is the classic layered structure. If construction management flows to a GP affiliate, the GP is paid twice for the same build, regardless of LP outcome. Recipient not stated.

**YELLOW**
- **`GEN-13` — Single pro forma, no downside case** 🟢. The fragility of the return to exit cap, cost and schedule is hidden. Per `03`, pairing this with a cycle-exposed development and a first-time sponsor is sharper than either alone.
- **`GEN-11` — No distribution schedule / J-curve** 🟡. An IRR with no timing, on an asset that is back-loaded by construction. The 25%/2.5x/3-year mismatch (§2) makes this acute: the actual cash-flow timeline is unknown.
- **`GEN-17` — Development essentials absent** 🟢. Entitlement/permit status, hard-cost budget with contingency %, debt structure and takeout, absorption comps, GP's last three development exits. None were disclosed (§6).

**Probed, not fired** (no stated term to fire on): `GEN-09` / `EQUITY-07` (construction loan maturity vs the 3-year hold; takeout or refi plan), `GEN-10` (rate-cap expiry if the construction loan floats), `GEN-01` (co-invest), `GEN-02` (regulatory history), `GEN-18` (absorption / rent assumptions), `EQUITY-01` / `EQUITY-02` / `EQUITY-03` / `EQUITY-04` / `EQUITY-05` (waterfall terms unknown).

**Clusters:** `GEN-07` + `GEN-08` + `EQUITY-06` = **financing story**. `GEN-14` + `GEN-13` = an unproven executor with no downside case on the riskiest asset class in `01`.

---

## 6. Missing Disclosures

**Development essentials (`01`), all absent:**
1. Entitlement and permit status (entitled-not-permitted vs shovel-ready is a different deal).
2. Hard-cost budget with contingency % (`02` norm 5–10%; <5% under-reserved, >15% padding the fee base).
3. Debt structure: amount / LTC, rate (fixed or floating, rate-cap terms), maturity and extensions, construction-to-perm vs separate takeout.
4. Market absorption assumptions with comp evidence.
5. GP's last three development exits with realized timing and budget vs underwritten. **These do not exist (first project).** What has to be disclosed instead: who on the team, or which development partner / GC, has delivered comparable ground-up product.

**Return and structure:**
6. Whether 25% IRR / 2.5x is gross or net to LP, and the cash-flow timeline that produces both figures.
7. Exit cap and going-in basis as numbers (yield-on-cost vs current market cap), with sensitivity.
8. Downside / sensitivity case.
9. Distribution schedule and capital-call schedule.

**Fees and waterfall (`02`):**
10. Basis of the 5% and 4% fees (total project cost? hard costs? equity?) and who receives each.
11. Pref (rate, cumulative?), promote, catch-up, waterfall type, clawback.
12. Acquisition / land, asset management, loan placement, disposition, admin fees.

**Deal basics:**
13. Product type, geography, raise size, minimum, GP co-invest.

**Assumed inputs used in this screen (🔴 → gaps):** 60% LTC (range 50–70%); hard costs = 65% of total cost; 20% promote / 8% pref / 100% catch-up in the illustrative drag; bear/severe cost, delay and exit-value shocks.

---

## 7. GP Alignment

- **Co-invest:** Not stated 🔴. Unknown whether there is any cash at risk, or whether it's pari-passu.
- **Realized net-to-LP track record:** **None in ground-up development** 🟢 (first project). Any prior acquisition / value-add record is **unverified** until produced as net-to-LP on realized deals (`GEN-14`, `GEN-05`). Even then it doesn't transfer to development execution (`01`).
- **Waterfall alignment:** Unknown 🔴. No pref, promote, catch-up or clawback disclosed.
- **Fee alignment:** Weak on stated terms 🟢. A 5% development fee plus a 4% CM fee pays the GP meaningfully during construction, before any exit and whatever the outcome. If the CM fee goes to an affiliate, it's layered (`GEN-06`). The structure pays the GP most heavily for the phase where a first-time developer is least proven.
- **Net read:** alignment is unverified across the board. The only stated economics are front-loaded fees.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question (adapted) | Bad-answer signal | Flag |
|---|---|---|---|
| Q-DIST-01 | "What is the projected distribution schedule, and when does LP capital start returning? Reconcile 25% IRR and 2.5x on a 3-year hold: 25% for 3 years is ~1.95x." | "We'll distribute when the deal supports it" with no milestones; can't produce one cash-flow schedule that yields both figures; the "3-year hold" turns out to start after completion | GEN-11 |
| Q-DS-01 | "What share of projected LP IRR comes from the exit vs in-place cash flow, and what's the IRR at a flat exit cap?" | Can't or won't decompose; "real estate always appreciates"; the IRR collapses below pref at a flat exit cap | GEN-08, EQUITY-06 |
| Q-EXIT-01 | "Why is the exit cap below the going-in basis? Is 'going-in' your yield-on-cost or today's market cap for comparable stabilized product? What's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; the IRR breaks at a flat exit cap; no sensitivity offered | EQUITY-06 |
| Q-DS-02 | "Strip out leverage and cap-rate compression: what is the unlevered return on cost?" | Treats the levered IRR as the only figure; no unlevered view exists; "leverage is just how the deal works" | GEN-07 |
| Q-DS-03 | "What is the return under a bear case: higher exit cap, cost overrun, delayed lease-up?" | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain | GEN-13 |
| Q-GP-02 | "Restate your track record as net-to-LP IRR on fully realized, exited deals. Which team member or partner has delivered ground-up projects, and what were their realized results vs budget and schedule?" | Only project-level or GP-level IRR; "most deals are still performing"; acquisition track record offered as a stand-in for development experience | GEN-14, GEN-05 |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is the dev fee waived or deferred rather than cash; a token amount on better terms | GEN-01 |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP/regulator; a search surfaces something undisclosed | GEN-02 |
| Q-FEE-01 | "Provide the complete fee schedule, including the basis of the 5% and 4% fees, and the full distribution waterfall." | "Standard market fees"; "the PPM has it" without producing it; fees surface after commitment | GEN-16 |
| Q-FEE-02 | "Who receives the construction management fee? Is it a GP affiliate? Why is it charged on top of a development fee, and is it third-party benchmarked?" | "All arm's-length" without naming the provider; affiliate fee undisclosed; no benchmark | GEN-06 |
| Q-FEE-03 | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | High promote with no clawback; can't explain the catch-up; "you get paid when we get paid" | EQUITY-01, EQUITY-02 |
| Q-FEE-04 | "What preferred return do LPs receive before promote, and is it cumulative and compounding?" | Pref below 6% or absent; non-cumulative | EQUITY-04, EQUITY-05 |
| Q-RISK-01 | "When does the construction loan mature relative to the projected hold, and what's the extension or takeout plan?" | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the market is shut | GEN-09 |
| Q-EXIT-02 | "Does the plan depend on a perm takeout or refinance, and what happens to distributions if it isn't available on the assumed terms?" | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen" | EQUITY-07 |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the lease-up and rent assumptions?" | Metro-level optimism instead of submarket data; no supply pipeline acknowledged | GEN-18 |
| GEN-17 (from `03`) | "What is entitlement and permit status, and what is the hard-cost budget with contingency %?" | "Entitlements are a formality"; no line-item budget; contingency <5% or unstated | GEN-17 |
| Q-LIQ-01 | "What are my options if I need to exit before the hold ends?" | "A secondary market may develop"; "we'll try to accommodate" (illiquid, with the lock-up undisclosed) | — |

**Must-ask if the construction loan floats**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| Q-RISK-02 | "When does the rate cap expire relative to loan maturity, and what does it cost to extend at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | GEN-10 |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed call?" (Close to must-ask here: ground-up overruns are typically funded by calls.) | "Calls as needed" with no notice period; punitive dilution buried in the docs | — |
| Q-GP-04 | "How have headcount and monitoring capacity grown, and who is the named construction / development manager?" | "We're lean and efficient"; no named person owns construction oversight | GEN-04 |
| Q-LIQ-02 | "When will K-1s be delivered each year?" | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist

- [ ] **PPM / operating agreement:** confirm fee bases, recipients, waterfall, pref, clawback, capital-call and dilution terms.
- [ ] **Sponsor background:** SEC / FINRA / state regulatory search and litigation search on principals (`Q-GP-03`).
- [ ] **Development team verification:** references and realized project history for any GC, development partner or team member cited as ground-up experience. Confirm the GC's bonding and whether the contract is GMP or cost-plus.
- [ ] **Entitlements:** independent confirmation of zoning, entitlement and permit status with the municipality.
- [ ] **Budget:** third-party cost review of the hard/soft budget and contingency.
- [ ] **Construction lender:** term sheet or commitment letter showing LTC, rate, rate-cap terms, maturity, extensions, completion and recourse guarantees, and takeout conditions.
- [ ] **Market:** independent rent and sale comps, current cap rates for comparable stabilized product, submarket supply pipeline and absorption.
- [ ] **Appraisal:** as-complete / as-stabilized appraisal to test the exit value against the ~1.6x-of-cost the pro forma appears to need 🔴.
- [ ] **Model:** the full cash-flow model, to reconcile IRR vs multiple and rerun the exit-cap / cost / schedule sensitivities.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** No RED fires in `03`'s GP-behavior or Structural sections on stated terms that an answer couldn't cure, so this isn't a merits Pass. But the deal is **substantially un-underwritable**: every one of `01`'s development essentials is absent, the waterfall is absent, and it isn't stated whether the return is gross or net. Even the two return figures that *are* stated contradict each other over the stated hold. What is stated points the wrong way: a financing-story cluster (`EQUITY-06` + `GEN-08`, `GEN-07` probable), no downside case (`GEN-13`), a fee structure `02` calls aggressive (dev fee *and* CM fee), and a sponsor with no realized ground-up exits (`GEN-14`).

**Biggest swing factor:** the **exit cap**, compounded by execution risk. The whole return is a year-3 sale price. A first-time developer controls the cost and schedule that determine whether that sale happens on time and on budget. The illustrative bear case (exit reverts to going-in, 10% overrun, 1-year delay) takes the equity multiple from 2.5x to ~1.5x before promote. A modestly worse case approaches return-of-capital only 🔴.

**Re-screen list:** to move off "as presented," the GP must provide:
1. One cash-flow model that reconciles 25% / 2.5x, stated net to LP.
2. The exit cap vs current market caps and vs yield-on-cost, with a bear case.
3. Entitlement / permit status and a hard-cost budget with contingency.
4. Full construction-debt terms and the takeout path.
5. The complete fee schedule with bases and recipients, plus the full waterfall.
6. Cash GP co-invest, pari-passu.
7. Named development experience on the team (partner, GC, or hires) with realized ground-up results.

**Who it would suit, and what would have to be true.** Even fully disclosed, this suits only an LP who can size it as a small, high-risk, fully illiquid position and can absorb a capital call or a loss of capital. It also needs all of the following to hold:
- The exit cap is at or above current market caps (the development spread, not compression, drives the return).
- Contingency is at least 5–10% of hard costs.
- Construction debt matures well past the 3-year plan, with extensions.
- The CM fee is either dropped, credited against the development fee, or paid to an unaffiliated third party.
- The GP has meaningful cash co-invest.
- An experienced development partner or GC with a realized ground-up record is on the hook for delivery.

Without the experienced-partner piece, the sponsor's first-project status is a fact no disclosure fixes. It would remain the decisive objection on a re-screen.
