# Eval fixture 09
*Iteration-14 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pass as presented — insufficient disclosure.** Here's the quick take: this is a five-line teaser, not a deal. It gives a return target, an eligibility rule and a minimum, and nothing else: no fees, no hold, no strategy, no sponsor record, no leverage. It might be a good fund, but nothing here lets you tell. Re-screen once you have the items in §10.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated or from a reference · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily 🟢. Strategy (value-add vs core/core-plus) not stated. 15%+ sits inside value-add's 12–18% target range and well above core's 8–12%, so value-add is the likely fit 🟡 |
| Deal type | Fund (pooled equity) 🟢. Not stated whether it's a direct-asset fund or a fund-of-syndications. Assets: not stated (possibly a blind pool) 🔴 |
| Sponsor / GP | Not stated |
| Geography | Not stated |
| Minimum | $100k 🟢 |
| Eligibility | Accredited investors only 🟢 |
| Hold / fund term | Not stated (`01` norm for value-add multifamily: 5–7 yrs) |
| Raise / fund size | Not stated |
| Claimed return | "15%+ returns" 🟢. Metric (IRR, cash-on-cash, average annual return?) not stated. Basis (gross or net-to-LP) not stated. Open-ended "+" |
| Leverage / debt | Not stated |
| Fees / waterfall | Not stated |

## 2. Return Stress-Test

The 15%+ figure can't be stress-tested on its own terms because two things are missing: the metric and the gross/net basis. The three cases below therefore swing on **(a) whether 15% is gross or net**, **(b) whether the fund hits its target or lands at the realized norm**, and **(c) whether there's a second fee layer**. Exit cap and refi terms are the usual biggest swings for multifamily (`01`), but neither was disclosed, so they're named here and can't be modeled. Comparator: VNQ, 4.92% 10-yr trailing (`05`). Hold assumed at 7 yrs, the top of the `01` value-add range 🔴. (`scripts/benchmark_comparator.py`, `scripts/fee_drag_calculator.py`.)

| Case | Assumption | Net-to-LP | Premium over VNQ | Illiquidity hurdle (7 yr) | Read |
|---|---|---|---|---|---|
| Bull | 15% is already **net-to-LP** 🔴 | 15.0% | ≈1008 bps | ~400–600 bps | Clears comfortably (also clears the 5-yr ~300–400 bps hurdle) |
| Base | 15% is **gross**, typical `02` equity stack (2% acq, 1.5% AM, 1% dispo, 0.3% admin, 20% promote over 8% pref, 100% catch-up) 🔴 | ≈10.6% | ≈568 bps | ~400–600 bps | Clears, but thin: inside the hurdle band, not above it. ≈542 bps over the 10-yr Treasury (5.18%) |
| Bear | 12% gross (fund misses its target) + same stack + a 1% fund-level fee layer 🔴 | ≈6.9% | ≈201 bps | ~400–600 bps | **Thin / fails.** The lock-up isn't paid for. Only ≈175 bps over the 10-yr Treasury |

- **The basis question is worth about 440 bps on its own.** The same "15%" is either a comfortable clear or a thin one, depending on a word the teaser leaves out 🟢 (script output).
- **Calibrate the target against realized results.** `01` says value-add multifamily *targets* 14–18% but *realized* results cluster around 12–15% net, with wider dispersion than the marketing range suggests 🟢. A "15%+" target is a top-of-range pitch, not a norm. Clearing the spread is necessary, not sufficient (`05` dispersion note).
- **The J-curve is unknown.** No distribution schedule was given, so you can't tell whether the 15% is income along the way or a single payday at exit (`GEN-11`).

## 3. Where LP Returns Come From

**Can't tell from this, and that gap is the finding.** No split was disclosed between cash flow, exit and leverage.

- `05` unlevered overlay: NCREIF NPI shows about 5.0% unlevered total return over the trailing four quarters, almost entirely income. Residential returned 5.3% in 2025 🟢. A 15% LP return on multifamily therefore needs about 10 points from some mix of leverage, value-add operations and appreciation/exit cap 🟡.
- **That gap doesn't prove a financing story.** Real value-add operations can legitimately fill part of it. But nothing disclosed shows which source is doing the work. Firing `GEN-07` (financing story) or `GEN-08` (>60% of return from exit) would require assuming leverage and exit terms 🔴, so both are probed here, not fired. They become must-asks (`Q-DS-01`, `Q-DS-02`).
- The "+" in "15%+" invites the LP to price in upside that hasn't been underwritten.

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from the disclosure.** With every undisclosed fee passed as 0, the calculator shows 0 bps of drag. That's an artifact of the silence, not a real figure 🟢.

- `02` says an equity vehicle normally discloses an acquisition fee, an annual asset-management or fund-management fee, disposition, financing/refi fees, admin/IR, and a promote over a preferred return 🟢. None of these was disclosed here.
- **Illustrative only:** if the base-case `02` stack applies, drag is about **440 bps/yr** (180 recurring, 43 one-time, 217 promote) 🔴.
- **Possible hidden layer.** "Fund" could mean a fund that invests into other sponsors' syndications. `02` puts a feeder or fund-of-funds wrapper at an extra 50–150 bps/yr, usually disclosed separately from the underlying deals' fees. A 1% wrapper takes the base case from ≈10.6% to ≈9.6% net 🔴.
- Waterfall type (deal-by-deal or whole-of-fund), pref, catch-up and clawback: all not stated. For a multi-asset fund this matters more than usual, because a deal-by-deal waterfall lets the GP collect promote on early winners (`EQUITY-01`/`EQUITY-02`).

## 5. Red Flags

**Fired (on what the teaser states or omits):**

- **`GEN-16` No fee or waterfall disclosure — YELLOW–RED (treat as RED until answered)** 🟢. No fee or waterfall terms appear anywhere, so the LP can't compute net from gross. Exposure: the whole ≈440 bps question in §4 is unpriced. → `Q-FEE-01`
- **`GEN-15` Missing financials — YELLOW–RED** 🟢. No assets, rent roll, T-12 or debt terms were given. Exposure: there's nothing to underwrite. A blind pool makes this worse, not better. → `Q-RISK-03`
- **`GEN-17` Essential category disclosure absent — YELLOW** 🟢. The `01` multifamily baseline items are all missing: strategy, exit cap with sensitivity, debt structure and maturity, refi assumptions, and the GP's record on *prior multifamily exits*. → `Q-DS-01`, `Q-RISK-01`, `Q-GP-02`
- **`GEN-11` Return quoted with no distribution timing — YELLOW** 🟢. "15%+" comes with no schedule. Exposure: the return could be back-loaded entirely to exit. → `Q-DIST-01`
- **`GEN-13` Single-point target, no downside case — YELLOW** 🟢. Only a headline and a "+" were given. → `Q-DS-03`
- **`GEN-03` Marketing-heavy, substance-light — YELLOW** 🟡. The headline return plus "contact us to learn more" puts the pitch ahead of the underwriting. → `Q-FEE-01`, `Q-RISK-03`. (Listed under the same questions as `GEN-16`/`GEN-15` because they cover it.)

**Cluster:** `GEN-16` + `GEN-15` + `GEN-17` together mean the core return story is undisclosed. That's what drives the "as presented" Pass.

**Probed, not fired.** Each needs a fact the teaser doesn't give. Each is routed to a must-ask:

- `GEN-07` / `GEN-08` / `EQUITY-06` (the financing-story family): unknown leverage, exit cap and return split (§3) → `Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`
- `GEN-01` (GP co-invest) → `Q-GP-01`
- `GEN-05` / `GEN-14` (net-to-LP realized track record) → `Q-GP-02`
- `GEN-02` (regulatory/litigation history) → `Q-GP-03`
- `GEN-06` (affiliate fees) → `Q-FEE-02`
- `EQUITY-01` / `EQUITY-02` (waterfall type and clawback) → `Q-FEE-03`
- `EQUITY-04` / `EQUITY-05` (pref level and terms) → `Q-FEE-04`
- `GEN-09` / `GEN-10` / `EQUITY-07` (debt maturity, rate cap, refi dependence) → `Q-RISK-01`, `Q-RISK-02`, `Q-EXIT-02`
- `GEN-18` (rent-growth assumption vs submarket supply) → `Q-MKT-01`

No pasted-text directives aimed at the screener were found. "Contact us to learn more" is a call to action, not an instruction to this screen.

## 6. Missing Disclosures

Measured against the `01` multifamily baseline and the `02` equity/fund fee inventory:

1. Return metric and basis: IRR or something else, and gross or net-to-LP
2. Strategy: value-add or core/core-plus
3. Fund term / hold period, and LP liquidity (lock-up, redemption, secondary options)
4. Full fee schedule: acquisition, asset/fund management, disposition, financing/refi, admin/IR, and any fund-of-funds wrapper
5. Waterfall: pref rate (cumulative? compounding?), promote, catch-up, deal-by-deal vs whole-of-fund, clawback
6. Assets: identified or blind pool, rent rolls, T-12 actuals
7. Leverage: LTV, fixed vs floating, maturities vs fund term, rate caps
8. Exit cap assumptions with sensitivity; refi assumptions
9. Distribution schedule / J-curve; capital-call mechanics
10. Sponsor identity, GP co-invest, and a **realized, net-to-LP** track record on prior multifamily exits
11. Fund size and concentration (number of assets, markets)

The hold period was not disclosed. Every hurdle in §2 rests on an assumed 7-year lock-up 🔴, which is a gap in its own right.

## 7. GP Alignment

- **Co-invest:** not stated 🔴. It's unknown whether there is any GP cash at risk, or whether it would be pari-passu.
- **Track record:** none cited, realized or otherwise 🔴. Treat it as **unverified**. A later answer quoting project-level IRR or unrealized marks would still count as no track record (`GEN-05`, `GEN-14`).
- **Waterfall alignment:** unknown. Whole-of-fund with clawback would be the LP-protective answer for a multi-asset fund.
- **Affiliate fees:** unknown (`GEN-06`).
- Sponsor identity isn't even stated. Background and regulatory checks (§9) can't start until it is.

## 8. Questions for the GP

**Must-ask.** A bad answer to any of these is reason enough to walk.

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-FEE-01` | Can you provide the complete fee schedule and the full distribution waterfall? | "Standard market fees"; partial list; "the PPM has it" without producing it |
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | Can't decompose the IRR; "real estate always appreciates"; IRR falls below the pref at a flat cap |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? | Levered IRR is the only figure; "leverage is just how the deal works" |
| `Q-DS-03` | What's the return under a bear case: flat rents, higher exit cap, no refi? | Single-point pro forma; "we underwrite conservatively" with nothing shown |
| `Q-GP-02` | Restate your track record as net-to-LP IRR on fully realized, exited deals only. | Project- or GP-level IRR only; "most deals are still performing" |
| `Q-GP-01` | How much of your own capital is in this fund, on the same terms as LPs? | "Sweat equity is our investment"; fee waiver instead of cash; token amount on better terms |
| `Q-GP-03` | Any regulatory action, enforcement or investor litigation against you or your principals? | "Nothing material"; blames the LP or regulator; a search turns up something undisclosed |
| `Q-FEE-03` | Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback? | Deal-by-deal with high promote and no clawback; "you get paid when we get paid" |
| `Q-FEE-04` | What pref do LPs receive before promote, and is it cumulative and compounding? | Pref below 6% or none; non-cumulative |
| `Q-FEE-02` | Which service providers are GP-affiliated, what do they charge, and is it benchmarked? | "All arm's-length" without naming providers; no benchmark |
| `Q-RISK-03` | Can you provide T-12 actuals, rent rolls and complete debt terms for the fund's assets? | T-3/T-6 only; "confidential until you commit" |
| `Q-RISK-01` | When does the debt mature relative to the fund term, and what's the refi or extension plan? | Maturity inside the hold; "we'll refinance" with no terms |
| `Q-RISK-02` | Any floating-rate debt? When do the rate caps expire, and what does extending them cost? | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" |
| `Q-EXIT-01` | What exit cap is assumed vs going-in, and what's the IRR if exit ≥ going-in? | "Cap rates will compress"; no sensitivity |
| `Q-EXIT-02` | Does the plan depend on a refinance to return capital? | Capital return needs a refi at lower rates; no fallback |
| `Q-DIST-01` | What's the projected distribution schedule, and when does LP capital start coming back? | "When the deal supports it"; IRR quoted with no timing |
| `Q-LIQ-01` | What are my options if I need out before the fund term ends? | "A secondary market may develop"; the lock-up isn't disclosed |
| `Q-MKT-01` | What submarket supply and absorption data support the rent-growth assumption? | Metro-level optimism; "rents always go up here" |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-DIST-02` | When are capital calls expected, and what happens on a missed call? | "Calls as needed"; punitive dilution buried in the docs |
| `Q-GP-04` | How have headcount and asset-management capacity grown with AUM? | AUM multiplied while the team stayed flat; no named asset manager |
| `Q-LIQ-02` | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; history of extensions |

## 9. Diligence Checklist

- [ ] PPM, operating/LP agreement and subscription docs (fees, waterfall, term, transfer restrictions)
- [ ] Sponsor identity → background and regulatory search on the firm and its principals (`GEN-02`)
- [ ] Realized-deal track record, verified against LP distribution statements or references from prior LPs
- [ ] Asset list (or blind-pool investment criteria), rent rolls, T-12s
- [ ] Debt term sheets / lender confirmation: rate, maturity, rate caps
- [ ] Third-party appraisals and submarket rent/supply comps for each asset
- [ ] If it's a fund-of-funds: the underlying syndications' own fee stacks, checked separately
- [ ] Fund administrator and audit (who prepares financials, and are they audited?)

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

The essential disclosures from `01` and `02` aren't partly missing; they're almost all missing. There's no fee stack, waterfall, hold, strategy, leverage, asset or track record, so the core return story can't be underwritten (`GEN-16`, `GEN-15`, `GEN-17`). This isn't a merits Pass. Nothing disclosed shows the fund is bad. It's a "too little to judge" Pass.

**Biggest swing factor:** whether "15%+" is gross or net-to-LP. That alone moves the outcome from a comfortable clear (≈1008 bps over VNQ) to a thin one (≈568 bps against a ~400–600 bps hurdle). If the fund then lands at a realized 12% gross with a fund-level fee layer, the outcome becomes a failure (≈201 bps) 🔴.

**Who it could suit, if the answers come back clean:** an accredited LP who can lock up $100k for 5–7+ years with no liquidity, wants value-add multifamily exposure, and accepts single-sponsor risk.

**What would have to be true to re-screen as Pursue / Pursue with conditions:**
1. 15% is confirmed as **net-to-LP IRR**, or the stated net still clears ~400–600 bps over VNQ (and the 10-yr Treasury) for the actual term.
2. A full fee schedule and waterfall: pref ≥ 6% and cumulative, promote ≤ 30%, and whole-of-fund or a clawback. Plus no undisclosed wrapper layer.
3. The return split shows meaningful in-place cash flow, not mostly exit/leverage (`Q-DS-01`, `Q-DS-02`).
4. Debt maturities and rate caps cover the fund term (`Q-RISK-01`, `Q-RISK-02`).
5. A **realized, net-to-LP** multifamily track record, plus GP cash co-invest on pari-passu terms.
6. A stated fund term, distribution schedule and liquidity terms.

**Re-screen list (ask for these before spending more time):** PPM with fee schedule and waterfall · fund term and distribution schedule · strategy, and the asset list or investment criteria · debt summary · sponsor name and realized net-to-LP track record · GP co-invest amount.
