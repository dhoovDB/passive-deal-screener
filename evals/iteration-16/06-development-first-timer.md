# Eval fixture 06
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Passive Deal Screen: Ground-up development (sponsor's first)

**Verdict: Pass as presented — insufficient disclosure.** Every essential disclosure for a ground-up development deal is missing. What *is* stated points the wrong way: the return depends on the exit, the exit cap sits below the going-in basis, there is no downside case, fees are charged at both the development and construction layers, and the sponsor has never completed a ground-up exit. The IRR, multiple and hold also don't reconcile with each other.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Development (ground-up). Product type (multifamily, industrial, etc.) **not stated** 🟢 |
| Deal type | Development (equity) 🟡 (inferred; the capital position is not stated) |
| Sponsor | **Not stated.** This is the sponsor's **first ground-up project** 🟢 |
| Geography / submarket | **Not stated** |
| Minimum investment | **Not stated** |
| Total raise / total project cost | **Not stated** |
| Hold | 3 years 🟢. That is the **short end** of the 3–5 yr development norm (`01`) |
| Claimed return | 25% IRR / 2.5x equity multiple 🟢. **Gross or net to LP: not stated** |
| Projections | Single pro forma, no downside or sensitivity case 🟢 |
| Exit cap | Underwritten **below the going-in basis** 🟢. Neither number is stated |
| Disclosed fees | 5% development fee, 4% construction management fee 🟢. Bases not stated (the `02` norm is total project cost and hard costs respectively) |
| Leverage / debt | **Not stated** (no LTC, lender, rate, maturity, extension or takeout) |
| Pref / promote / waterfall | **Not stated** |
| GP co-invest | **Not stated** |
| Distribution schedule / capital calls | **Not stated** |

**Arithmetic check 🟢. The headline numbers don't reconcile.** A 2.5x multiple over 3 years, with all capital in at day one and all proceeds out at year 3, implies a **~35.7% IRR**. A 25% IRR over 3 years implies a **~1.95x multiple**. A 25% IRR paired with a 2.5x multiple implies an effective capital duration of **~4.1 years**, which is longer than the stated hold. Phased equity draws during construction would *widen* the gap, not close it. So one of three things is true: the hold really runs longer than 3 years, the multiple is overstated, or the figures are mismatched (for example, one gross and one net). Each of these changes the screen. This goes to a must-ask (§8, `Q-DIST-01`).

---

## 2. Return Stress-Test

**Swing assumptions:** (1) **exit cap / exit value**, (2) **hard-cost overrun against contingency**, (3) **construction and lease-up timeline**, which a first-time developer is least equipped to hold. Financing is a fourth swing, but leverage is undisclosed, so it can't be named precisely.

All bear figures below are 🔴 **illustrative**. They assume 70% loan-to-cost with overruns funded by LP equity, and they ignore construction interest, fees and promote (all of which make the bear case worse). They show the *shape* of the risk. They are not a forecast and they don't drive the verdict.

| Case | Assumptions | Equity multiple | IRR (gross) |
|---|---|---|---|
| **Bull** | Pro forma delivered on time and on budget, and the below-basis exit cap is achieved | 2.5x (sponsor) | 25% as stated (35.7% if truly a 3-yr bullet) |
| **Base (sponsor)** | Single pro forma, as presented | 2.5x 🟢 | 25% 🟢 |
| **Bear** 🔴 | Exit value −15% (an exit cap ~18% higher in relative terms than underwritten, roughly a move from "below basis" to "at or above basis"), 10% cost overrun funded by equity, 12-month delay | ~1.33x over ~4 yrs | ~7.4% |
| **Severe** 🔴 | Exit value −25%, 15% overrun, 18-month delay | ~0.86x (≈14% capital loss) | ~−3.3% |

At 70% LTC, the 2.5x implies a stabilized value of ~1.45x total project cost 🔴. The less leverage the deal uses, the more value creation the pro forma has to manufacture: at 60% LTC it is ~1.6x cost. The more leverage it uses, the thinner the equity cushion. **Either way, LP equity is the first-loss slice of a development capital stack.** Exit-value and cost shocks hit it with leverage-multiplied force (`GEN-13`, `EQUITY-06`, `GEN-08`).

The bull case has almost no upside beyond base. The base already assumes cap compression, so the distribution of outcomes is skewed to the downside.

**Benchmark (`05`, `scripts/benchmark_comparator.py`, development → VNQ 4.92% 10yr; 3-yr lock-up hurdle ~300–400 bps):**

| Net-to-LP IRR input | Premium over VNQ | Script read |
|---|---|---|
| 25% (best case: *if* the headline were net) | ≈2008 bps | Clears comfortably |
| 18% (bottom of the `01` development *target*) | ≈1308 bps | Clears comfortably |
| ~7.4% (illustrative bear, 4-yr lock-up) 🔴 | ≈248 bps | **Thin / fails**: below the ~300–400 bps illiquidity hurdle |
| ~−3.3% (illustrative severe, 4.5-yr) 🔴 | ≈−822 bps | **Fails outright** |

Read this with three cautions:

1. The 25% is **not confirmed net**, so it can't be compared to a net benchmark yet. That would be gross-to-gross, and the net figure must be demanded.
2. `05` says to **discount the development target premium heavily**. Development carries the widest dispersion (opportunistic IQR ~13 pts per the Preqin note), and `01` notes that realized results often land below target on overruns, financing spikes and lease-up misses.
3. The **10yr Treasury (5.18%) out-yields VNQ's trailing 10yr**, so the Treasury is the tighter floor. The 3-yr point sits between the 2yr (4.87%) and the 10yr.

The bear case doesn't need a disaster to fail the lock-up. It only needs a modest exit-cap miss plus a typical overrun.

---

## 3. Where LP Returns Come From

- **Exit: effectively all of it 🟡.** Ground-up construction has no in-place cash flow at entry. Over a 3-yr hold, construction and lease-up consume most of the period, so the 2.5x has to come almost entirely from the sale. That is far above the 60% terminal-value threshold. **`GEN-08` fires (RED).**
- **Cap rate: assumed compression 🟢.** The exit cap is underwritten below the going-in basis. That bakes a pricing gain into the headline IRR on top of whatever the build creates. **`EQUITY-06` fires (RED).** One nuance matters, and it is the first thing to resolve (`Q-EXIT-01`). In development, "going-in basis" can mean yield-on-cost. A yield-on-cost-to-exit-cap spread is the legitimate development thesis. If instead the exit cap is below *today's market cap for comparable stabilized assets*, the deal is betting on market compression. Neither number is disclosed, so the stated relationship stands, and the flag fires on it.
- **Leverage: unknown 🔴.** No LTC or debt terms are disclosed. The unlevered overlay (`05`: NCREIF NPI 5.00% trailing four quarters, almost entirely income, appreciation ~0.1%) puts the gap at roughly **20 points of the 25% headline**. That gap is coming from some mix of the development spread, leverage and assumed cap compression rather than in-place income. The share that is leverage can't be measured without the capital stack.
- **Cluster read:** `GEN-08` + `EQUITY-06` are two of the three legs of the financing-story family. `GEN-07` (financing story) is **probed, not fired**, because leverage is a 🔴 unknown. Until the GP shows the return holds at an exit cap at or above today's market cap with leverage stripped out (`Q-DS-01`, `Q-DS-02`), treat it as **an exit-and-cap-rate bet, not an operations story**.

---

## 4. Fee Stack Summary

| Fee | Disclosed | `02` norm | Read |
|---|---|---|---|
| Development fee | 5% 🟢 (base not stated) | 3–5% of total project cost, one-time; aggressive >6% **or split across both a development fee and a CM fee** | Top of range, and **split, which `02` names as aggressive** |
| Construction management | 4% 🟢 (base not stated) | 3–5% of hard costs; aggressive >6% | In range alone. Stacked on the dev fee, it is the second layer of the same function |
| Asset management | **Not disclosed** | 1–2% of equity, annual | Absence is a flag: either rolled into another line or not disclosed (`02`) |
| Acquisition / land fee | **Not disclosed** | 1–2% of equity | Same |
| Disposition | **Not disclosed** | 0.5–1% of sale price | Likely on a 3-yr sale exit |
| Financing / loan placement | **Not disclosed** | 0.5–1.5% of loan | Construction loans usually carry one |
| Entitlement fee | **Not disclosed** | *Variable*; often inside the dev fee | Ask whether it is separate |
| Contingency reserve | **Not disclosed** | 5–10% of hard costs; <5% under-reserved, >15% padding the fee base | Critical with a first-time developer |
| Admin / IR | **Not disclosed** | 0.1–0.5% of equity or $1–3k/LP | — |
| Pref / promote / waterfall | **Not disclosed** | 15–30% promote over 6–10% pref | The largest drag line, and entirely missing |

**Gross-to-net drag (`scripts/fee_drag_calculator.py`, 25% gross input, 3-yr hold, undisclosed fees and carry passed as 0):**

| Run | Inputs | Drag | Est. net LP IRR |
|---|---|---|---|
| **A. Disclosed fees, stated rates on an equity basis** 🟡 | 9% one-time (5% + 4%) | **≈300 bps/yr** | ≈22.0% |
| B. Disclosed fees on an equity basis 🔴 | 70% LTC, hard costs 70% of cost → dev fee ≈16.7% + CM ≈9.3% of equity = 26% one-time | ≈867 bps/yr | ≈16.3% |
| C. Run A + illustrative 20% promote over 8% pref, 100% catch-up 🔴 | Promote assumed from the `02` range | ≈721 bps/yr (300 fees + ≈421 promote) | ≈17.8% |

**The finding: total drag is not computable from this disclosure.** The headline figure is **≈300 bps/yr on disclosed fees alone**. That is a floor, and it holds only if the fees are read on an equity base. These fees are charged on project cost and hard costs, which in a levered deal are several times the LP equity, so the true equity-basis drag is likely materially higher (Run B, 🔴). The promote is undisclosed and in a typical structure would add several hundred bps more (Run C, 🔴). One caveat on double-counting: if the dev and CM fees are capitalized into the budget *and* the 25% is already computed after them, part of this drag is already inside the headline. That is one more reason to get the net-to-LP figure and the full sources-and-uses. A 3-yr hold concentrates one-time fees into fewer years, which is why the same 9% hits harder here than on a 7-yr deal (`02` total-drag framework). Every 🔴 input above is a §6 gap.

---

## 5. Red Flags

### RED

- **`EQUITY-06`: exit cap below the going-in basis.** 🟢 The headline IRR carries an assumed pricing gain at sale. If the exit cap merely equals the going-in basis, the return compresses. The LP's equity absorbs that compression first. → `Q-EXIT-01`
- **`GEN-08`: exit-dependent IRR.** 🟡 Ground-up with a 3-yr hold means essentially 100% of the 2.5x comes from the sale, far above the 60% threshold. The LP is making a single-point bet on year-3 market pricing with no income cushion. → `Q-DS-01`
- **`GEN-14`: no realized track record in this strategy.** 🟢 This is the sponsor's first ground-up project, so there are no realized development exits by definition. `01` is explicit that development experience is not fungible with acquisition experience, and the essential disclosure (the last three development exits, realized timing and budget against underwriting) cannot exist. The sponsor's other track record is also undisclosed, so `GEN-05` (GP-IRR vs LP-IRR) is probed, not fired. → `Q-GP-02`

### YELLOW–RED (treat as RED until answered)

- **`GEN-06`: fee stacking at the sponsor level.** 🟢/🟡 Both a 5% development fee and a 4% construction management fee are charged. `02` names that split as aggressive. The sponsor is paid twice for overseeing the same build, before any promote, and regardless of LP outcome. Whether the CM goes to a GP affiliate or to a third party is not stated. → `Q-FEE-02`
- **`GEN-16`: no waterfall disclosure.** 🟢 Two fees are disclosed, but there is no pref, promote, catch-up, waterfall type or clawback, so gross-to-net drag is unknowable. (`EQUITY-01`, `EQUITY-02`, `EQUITY-04`, `EQUITY-05` are probed, not fired.) → `Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`
- **`GEN-15`: debt terms absent.** 🟢 No LTC, rate type, maturity, extension options or takeout are given. For development, this is the capital stack the LP equity sits under. (`GEN-09`, `EQUITY-07` and `GEN-10` are probed, not fired; nothing about the debt is stated.) → `Q-RISK-03`, `Q-RISK-01`, `Q-EXIT-02`, `Q-RISK-02`

### YELLOW

- **`GEN-13`: single pro forma, no downside case.** 🟢 The deal is cycle-exposed (development is High risk tier in `01`), the sponsor is unproven, and there is no sensitivity. §2 shows the bear case fails the lock-up hurdle on a modest miss. → `Q-DS-03`
- **`GEN-11`: IRR with no distribution schedule.** 🟢 The return is back-loaded to exit, so the J-curve is the whole hold. It is also unclear when equity is called, and the IRR/multiple mismatch (§1) can't be resolved without the schedule. → `Q-DIST-01`
- **`GEN-17`: essential development disclosures absent.** 🟢 Entitlement and permit status, hard-cost budget with contingency %, debt and takeout, and absorption comps are all missing (see §6). → `Q-RISK-03` and the §9 checklist

**Clusters:**

1. **`EQUITY-06` + `GEN-08` (+ `GEN-07` probed)** is the financing-story family: the return is a bet on exit pricing.
2. **`GEN-14` + `GEN-13`** is an unproven developer with no downside case, where execution risk is both the largest risk and the least measured one.
3. **`GEN-06` + `GEN-16`** is a sponsor paid two development-phase fees while the promote that should align it is undisclosed.

**Probed, not fired:**
- `GEN-07`: leverage unknown.
- `GEN-05`: track-record metric unknown.
- `GEN-01`: co-invest not stated (`Q-GP-01`).
- `GEN-02`: no background stated (`Q-GP-03`).
- `GEN-18`: submarket and absorption unknown (`Q-MKT-01`).
- `GEN-09`, `EQUITY-07`, `GEN-10`: debt terms unknown.
- `EQUITY-01`/`02`/`04`/`05`: waterfall unknown.

No directive language appeared in the pasted text.

---

## 6. Missing Disclosures

**Development essentials (`01`), all absent:**
1. Entitlement and permit status (entitled-but-not-permitted is a different deal from shovel-ready)
2. Hard-cost budget with contingency % (`02`: 5–10% of hard costs typical)
3. Debt structure, including takeout (construction-to-perm vs separate takeout)
4. Market absorption assumptions with comp evidence
5. GP's last three development exits with realized timing and budget against underwriting. None exist, so this must be replaced by a credible substitute (an experienced development partner's record)

**Return and structure:**
- Whether the 25% / 2.5x is gross or net to LP
- A reconciliation of IRR, multiple and hold (§1)
- Exit cap and going-in basis as numbers, plus which "basis" (yield-on-cost or current market cap)
- Total project cost, sources and uses, LTC
- Distribution schedule and capital-call schedule

**Fees (`02`):**
- Bases for the dev and CM fees
- Whether the CM goes to a GP affiliate
- Asset management, acquisition/land, disposition, loan placement, entitlement and admin fees
- Contingency reserve
- Full waterfall: pref rate, cumulative/compounding, promote tiers, catch-up, clawback

**GP:**
- Sponsor identity
- Cash co-invest and whether it is pari-passu
- Realized net-to-LP track record in any strategy
- Regulatory and litigation history

**Deal basics:** product type, geography and submarket, minimum, total raise.

**Assumed inputs (§§2 and 4) that each need a real figure:** LTC, hard-cost share of total cost, fee bases, promote and pref, overrun and delay scenarios.

---

## 7. GP Alignment

- **Co-invest:** not stated 🔴. It is unknown whether there is any cash at risk on LP terms.
- **Track record:** **unverified, and nil in this strategy** 🟢. This is the sponsor's first ground-up project, so there is no realized development exit to verify. Any acquisition or value-add record is a different skill set (`01`) and must still be restated as realized net-to-LP before it counts (`GEN-14`; `GEN-05` probed).
- **Waterfall alignment:** unknowable 🔴. No pref, promote or clawback is disclosed.
- **Fee alignment:** weak on stated terms 🟢. The sponsor earns 5% + 4% during the build, whether or not the LP is ever made whole. A first-time developer collecting two development-phase fees means it gets paid for learning on LP capital (`GEN-06`). That gets better only if the fees are deferred, subordinated to LP capital return, or credited against promote. Ask.

---

## 8. Questions for the GP

### Must-ask

| ID | Question (adapted) | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-DIST-01` | "What is the projected distribution and capital-call schedule? Reconcile 25% IRR, 2.5x and a 3-year hold, which don't fit together." | No schedule; "we'll distribute when the deal supports it"; can't reconcile the three numbers | `GEN-11` |
| `Q-EXIT-01` | "Why is the exit cap below the going-in basis? Is 'basis' yield-on-cost or today's market cap for stabilized comps? What is the IRR at an exit cap equal to or above today's market cap?" | "Cap rates will compress"; IRR breaks at a flat exit cap; no sensitivity | `EQUITY-06` |
| `Q-DS-01` | "What share of projected LP IRR comes from the exit versus cash flow, and what's the IRR at a flat exit cap?" | Won't decompose; "real estate always appreciates"; IRR falls below pref at a flat cap | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression. What is the unlevered return on cost?" | Levered IRR is the only figure; "leverage is just how the deal works" | `GEN-07` (probed) |
| `Q-DS-03` | "What is the return under a bear case: higher exit cap, cost overrun, 12-month delay?" | No downside exists; "we underwrite conservatively" with nothing to show; the bear case is still a gain | `GEN-13` |
| `Q-GP-02` | "This is your first ground-up project. What is your realized net-to-LP track record on exited deals of any kind, and who on the team (or which partner) has completed ground-up exits?" | Project-level or GP-level IRR only; "most deals still performing"; treats acquisition experience as development experience | `GEN-14`, `GEN-05` |
| `Q-GP-01` | "How much of your own cash is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; the dev fee deferred or rolled in counts as "co-invest" | `GEN-01` (probed) |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement or investor litigation?" | "Nothing material"; a background search surfaces something undisclosed | `GEN-02` (probed) |
| `Q-FEE-01` | "Provide the complete fee schedule, with bases, and the full distribution waterfall." | "Standard market fees"; "the PPM has it" without producing it | `GEN-16` |
| `Q-FEE-02` | "Who receives the CM fee? Is it GP-affiliated? Why charge both a dev fee and a CM fee, and are either deferred or credited against promote?" | "All arm's-length" without naming the provider; no benchmark; no explanation of the double layer | `GEN-06` |
| `Q-FEE-03` | "Is the waterfall deal-level with a clawback?" | Can't explain catch-up; high promote with no clawback; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02` (probed) |
| `Q-FEE-04` | "What pref do LPs get before promote? Is it cumulative and compounding?" | Pref below 6% or none; non-cumulative | `EQUITY-04`, `EQUITY-05` (probed) |
| `Q-RISK-03` | "Provide the full construction-loan terms, the hard-cost budget with contingency %, and entitlement and permit status." | Terms withheld until commitment; "financials confidential" | `GEN-15`, `GEN-17` |
| `Q-RISK-01` | "When does the construction loan mature relative to the projected exit, and what are the extension and takeout plans?" | Maturity inside the hold; "we'll refinance" with no terms; no plan if the takeout market is shut | `GEN-09` (probed) |
| `Q-EXIT-02` | "Does capital return depend on a refinance or takeout loan rather than the sale? What happens if it isn't available on assumed terms?" | Capital return requires a refi at lower rates; "the market will reopen" | `EQUITY-07` (probed) |
| `Q-MKT-01` | "What submarket supply pipeline and absorption comps support the lease-up and rent assumptions?" | Metro-level optimism; no supply pipeline acknowledged | `GEN-18` (probed) |
| `Q-LIQ-01` | "What are my options if I need out before exit, and what if the hold runs past 3 years?" | "A secondary market may develop"; silence on extension | — |

### Nice-to-ask

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-RISK-02` | (If floating-rate construction debt) "When does the rate cap expire relative to maturity, and what does extension cost?" | Cap expires before maturity; extension cost not modeled | `GEN-10` (probed) |
| `Q-DIST-02` | "When are capital calls expected, and what happens on a missed call?" Escalate if equity is drawn in stages: overruns are often funded by calls. | "Calls as needed"; punitive dilution buried in docs | — |
| `Q-GP-04` | "How is the team staffed to run a ground-up build alongside existing assets?" | "Lean and efficient" as the whole answer; no named construction lead | `GEN-04` (not fired) |
| `Q-LIQ-02` | "When are K-1s delivered?" | "As soon as we can"; history of extensions | — |

---

## 9. Diligence Checklist

- **PPM / operating agreement:** full fee schedule with bases, waterfall, clawback, capital-call and overrun-funding provisions, key-person terms
- **Sponsor background:** regulatory and litigation search on principals (SEC/FINRA/state, court records); reference checks with LPs from prior deals
- **Development partner / GC:** if an experienced partner fills the track-record gap, verify *its* realized ground-up exits independently
- **Entitlements:** confirm permit status with the municipality, not the sponsor deck
- **Budget:** third-party cost review of the hard-cost budget and contingency %
- **Market:** independent absorption, rent and supply-pipeline comps for the submarket; independent read of current stabilized cap rates against the underwritten exit cap
- **Appraisal:** as-complete / as-stabilized value from a third-party appraiser
- **Lender:** term sheet or commitment letter confirming LTC, maturity, extensions, rate type, completion guarantee and takeout

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Why.** This is a single-pro-forma ground-up deal from a first-time developer. All five `01` development essentials are missing: entitlement status, budget and contingency, debt and takeout, absorption comps, and prior development exits. So are the waterfall, leverage, and whether the return is even net. There isn't enough to underwrite the core return story. No stated term is a GP-behavior or structural RED that an answer couldn't cure, so this is a disclosure Pass, not a merits Pass.

The stated facts still lean against the deal:

- `EQUITY-06` + `GEN-08` make the return a bet on exit pricing.
- `GEN-14` means the execution risk has no track record behind it.
- `GEN-13` means no one has shown what happens when the bet misses.
- `GEN-06` pays the sponsor twice during the build.
- The IRR, multiple and hold don't reconcile.

**Biggest swing factor: exit value.** This means the exit cap actually achieved at sale, compounded by any overrun or delay a first-time developer incurs. §2's illustrative bear (a moderate exit-cap miss, a 10% overrun and a one-year delay) drops the deal below the illiquidity hurdle. A severe case loses LP capital.

**Re-screen list (send these, then re-run):**
1. Net-to-LP IRR and multiple, reconciled to a real distribution and capital-call schedule
2. Exit cap, yield-on-cost and current market cap for stabilized comps, plus a sensitivity table
3. Sources and uses, LTC and full construction-loan terms (maturity, extensions, takeout)
4. Hard-cost budget with contingency %, and entitlement and permit status
5. Full fee schedule with bases, and the full waterfall
6. Sponsor identity, background, cash co-invest, and the realized track record of whoever has actually completed ground-up exits on this team

**What would have to be true to reach Pursue with conditions:**
- The deal clears its pref at an exit cap at or above today's market cap.
- Contingency sits in the 5–10% range or better.
- Debt matures beyond the realistic hold with extensions.
- An experienced development partner with verifiable realized exits is on the team.
- Meaningful pari-passu cash co-invest.
- The dev and CM fees are reduced, deferred or credited against promote.
- A standard cumulative pref under the promote.

**Who it could suit:** an LP with high risk tolerance who sizes development as a small satellite position, can absorb a total loss, and can stay locked up well past 3 years.
