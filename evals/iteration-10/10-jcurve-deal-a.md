# Eval fixture 10
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict (Deal A): Pass as presented — insufficient disclosure.** The distribution profile is the right shape, but nothing behind the 14% can be underwritten yet: no sponsor, no hold, no fees, no debt, no exit assumption, and no statement of whether 14% is net to LP.

*Screening output only, not investment advice.*

**Deal B hasn't arrived.** Deal A is screened in full below. The comparison section at the end has Deal A's column filled in and Deal B's left empty. Send Deal B and I'll screen it the same way, then compare the two side by side, with the most weight on distribution timing.

---

## 1. Deal Snapshot

| Field | Deal A | Confidence |
|---|---|---|
| Asset class | Multifamily. Strategy not stated (value-add vs core / core-plus). | 🟢 class / 🔴 strategy |
| Deal type | Equity syndication (inferred from "cash-on-cash" plus IRR language; could also be a fund or a pref position) | 🟡 |
| Sponsor | Not stated | 🟢 absent |
| Geography | Not stated | 🟢 absent |
| Minimum | Not stated | 🟢 absent |
| Hold | Not stated | 🟢 absent |
| Raise | Not stated | 🟢 absent |
| Claimed return | 14% projected IRR. Net vs gross not stated. | 🟢 figure / 🔴 basis |
| Distributions | 7% cash-on-cash, paid quarterly, starting Year 1 | 🟢 stated |
| Capital return | "Returns progressively over the hold." Mechanism (operating cash, refi, partial sales) not stated. | 🟢 stated / 🔴 mechanism |

Routing: equity syndication → `02` Equity + Waterfall; `03` `GEN-` / `EQUITY-` flags; `05` VNQ comparator with the NCREIF NPI unlevered overlay.

**Category baseline (`01`).** Multifamily value-add targets 14–18% net IRR. Across vintages, realized returns cluster at 12–15% net, with cash-on-cash of 5–8% *after stabilization*. Core / core-plus runs 8–12% net. If 14% is net, it sits at the bottom of the value-add target band and the top of the realized band, and above the core range. 🟢

---

## 2. Return Stress-Test

The stated 14% has no hold, no fee stack, and no net/gross label, so every row below carries at least one 🔴 input. Bull and bear rows run the stated cash-flow shape (1.75% of capital each quarter) against an illustrative terminal value at a 5- and 7-year hold. Those holds bracket `01`'s 5–7-year value-add norm. Bull and bear figures are before fees.

| Case | What changes | LP IRR | vs VNQ 4.92% (10yr) | Illiquidity hurdle | Read |
|---|---|---|---|---|---|
| Base, read as **net** | 14% as stated | 14.00% | ≈908 bps | 300–400 bps (5yr) / 400–600 bps (7yr) | Clears comfortably at either hold (`benchmark_comparator.py`). ≈882 bps over the 10yr Treasury (5.18%). 🟡 |
| Base, read as **gross** | Market-norm `02` stack (ASSUMED) applied to 14% | 9.71% (7yr) / 9.32% (5yr) | ≈479 / ≈440 bps | 400–600 / 300–400 bps | Clears thin at 7 yr (lower half of the band); clears at 5 yr. ≈453 / ≈414 bps over the Treasury. 🔴 |
| Bull | 7% held; exit returns 1.6× capital (5yr) / 1.9× (7yr) | 16.11% / 15.42% | — | — | All of the upside comes from the exit. Before fees. 🔴 |
| Bear 1 — flat exit | 7% held; exit returns exactly the capital invested | 7.19% | ≈227 bps | 300–600 bps | **Fails** the hurdle at either hold; ≈201 bps over the Treasury. 🔴 |
| Bear 2 — cap expansion | 7% held; exit returns 85% of capital | 4.36% (5yr) / 5.31% (7yr) | −56 / +39 bps | — | **Below VNQ and the Treasury at 5 yr.** 🔴 |
| Bear 3 — yield cut + cap expansion | Distributions cut to 5%; exit at 85% | 2.17% / 3.11% | negative | — | Below both liquid alternatives. 🔴 |

**Swing assumptions:**
1. **Exit cap / terminal value.** Moving from a 1.6× exit to a flat exit takes the IRR from ~16% to ~7%.
2. **Whether the 7% Year-1 yield holds.** That depends on rent growth and debt cost, and on whether the yield is operating cash at all (§3).
3. **Refi.** This matters if "capital returns progressively" means refi proceeds (`EQUITY-07`).

**The net/gross label alone moves the base case by ~430–470 bps.** That is the biggest single unknown in the deal. Even the base case only clears the hurdle *if* 14% is net. Dispersion widens the hurdle further: per `05` / Preqin, the median fund earns well below the marketed top-quartile figure, and a single-asset deal carries concentration risk that VNQ's basket diversifies away.

---

## 3. Where LP Returns Come From

**Cash flow vs exit (🟡, computed from the stated shape on an assumed hold).** Suppose the 7% is pure yield and the remaining capital comes back at sale. Then a 14% IRR implies:

- 5-yr hold: equity multiple ≈1.79×. Distributions ≈0.35× of capital; exit ≈1.44×. **The exit delivers ~56% of profit.**
- 7-yr hold: equity multiple ≈2.20×. Distributions ≈0.49×; exit ≈1.71×. **The exit delivers ~59% of profit.**

Both readings sit just under the `GEN-08` 60% threshold, and both rest on an assumed hold, so **`GEN-08` is not fired. It is a must-probe (`Q-DS-01`).** Note the direction: if any of the "progressive" capital return comes from a refi rather than operations, the profit hasn't moved off the exit. It has moved onto the debt markets (`EQUITY-07`).

**Leverage (🟡).** The `05` unlevered overlay puts NCREIF NPI at 5.00% (trailing four quarters to Q2 2026). That return is almost all income (~4.8% income in 2025), and residential returned 5.3% in 2025. A claimed 14% therefore leaves **~9 points to come from leverage and assumed appreciation**, not in-place operations. That is normal for RE equity. But it means most of the return is a financing bet: rate path, refi availability, exit cap. Leverage is undisclosed, so `GEN-07` is a probe (`Q-DS-02`), not a fire.

**The Year-1 7% deserves a specific question (🟡).** The unlevered institutional income yield is ~4.8%. Paying 7% on equity from Year 1 requires one of three things:
- **Positive leverage.** Debt has to cost less than the asset yields, which is harder with the 10yr Treasury at 5.18%.
- **Interest-only debt.**
- **Distributions funded from reserves or raised capital.** That is return of capital labeled as yield.

`01` puts multifamily value-add cash-on-cash at 5–8% *after stabilization*. If this is a value-add plan, 7% before stabilization sits at the top of that range, earlier than the norm. Which of those three is true decides whether the front-loaded profile is real (`Q-DIST-01`, `Q-DS-02`).

---

## 4. Fee Stack Summary

**Total gross-to-net drag: not computable from disclosure. That is the finding (`GEN-16`).** No fee, pref, promote, or waterfall term is stated.

- **Disclosed fees only** (every fee passed as `0`): 0 bps. That does not mean the deal has no fees. Nothing was disclosed, so the zero is an artifact.
- **Illustrative only, using the `02` market-norm stack (every input ASSUMED):** 2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% annual admin, and a 20% promote over an 8% pref with 100% catch-up. If 14% is *gross*, that stack produces:
  - **429 bps/yr total drag at 7 yr** (180 recurring + 42.9 one-time + 206.4 promote) → **9.71% net**
  - **468 bps/yr at 5 yr** (180 + 60.0 + 228.1) → **9.32% net**
  - (`fee_drag_calculator.py`)

| Fee | Disclosed | `02` norm | Note |
|---|---|---|---|
| Acquisition | Not stated | 1–2% of equity | — |
| Asset management | Not stated | 1–2% of equity, annual | Equity raised vs invested basis matters |
| Disposition | Not stated | 0.5–1% of sale price | Check that it doesn't stack with the broker commission |
| Loan placement | Not stated | 0.5–1.5% of loan | — |
| Refinance | Not stated | 0.5–1% of new loan, per event | **Relevant if the progressive capital return is refi-driven.** Watch for two refis in one hold. |
| Construction management | Not stated | 3–5% of hard costs | Applies if this is value-add |
| IR / admin | Not stated | 0.1–0.5% of equity or $1–3k/LP | — |
| Pref / promote / catch-up | Not stated | 15–30% over a 6–10% pref | The economic core of the deal |
| Waterfall type / clawback | Not stated | — | Deal-by-deal without a clawback is the risk (`EQUITY-01` / `EQUITY-02`) |
| Affiliate fees (property management etc.) | Not stated | — | `GEN-06` |
| Feeder / fund-of-funds layer | Not stated | +50–150 bps/yr if present | Verify how capital is accessed |

Every ASSUMED input above is a §6 gap.

---

## 5. Red Flags

**RED**
- **`GEN-14` — No track record cited, and no sponsor named.** 🟢 (absence). The GP hasn't shown it can exit an asset and return capital. Every projection in the deal is unvalidated. `GEN-05` (GP-IRR vs LP-IRR) can't even be tested yet. → `Q-GP-02`.

**YELLOW–RED** (treat as RED until answered)
- **`GEN-16` — No fee or waterfall disclosure.** 🟢. Gross-to-net drag is unknowable, and the stress test shows that gap is worth ~430–470 bps. Under it sit `EQUITY-01`, `EQUITY-02`, `EQUITY-03`, `EQUITY-04` and `EQUITY-05` (waterfall structure, clawback, catch-up, pref level, pref cumulation). None can be assessed. → `Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`.
- **`GEN-15` — Missing financials.** 🟢. There is no rent roll, no T-12, and no debt terms, so the 7% Year-1 yield can't be tied to in-place NOI. `GEN-12` (short trailing window) can't be checked either. → `Q-RISK-03`.

**YELLOW**
- **`GEN-13` — A single-point projection with no downside case.** 🟢. §2 shows a flat exit pulls the IRR to ~7%, below the illiquidity hurdle. → `Q-DS-03`.
- **`GEN-17` — Multifamily essentials absent.** 🟢. Missing items: pro forma exit cap with sensitivity, debt structure and maturity, refi assumptions, and the GP's record on *prior multifamily exits* (`01`). → covered by `Q-EXIT-01`, `Q-RISK-01`, `Q-EXIT-02`, `Q-GP-02`.

**Cluster.** `GEN-14` + `GEN-15` + `GEN-16` + `GEN-17` form a disclosure cluster. Per `03`, a cluster of YELLOWs reads as RED. That cluster drives the "insufficient disclosure" verdict; nothing in the deal's stated economics does.

**Touched in §§2–3, not fired (stated terms or 🔴 inputs needed):**
- **Financing-story family:** `GEN-07`, `GEN-08`, `EQUITY-06`. The exit share runs ~56–59% on an assumed hold, near the 60% line, and leverage and exit cap are undisclosed. → `Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`.
- **`EQUITY-07` — refi-dependent plan.** The progressive capital return could be refi proceeds. → `Q-EXIT-02`.
- **`GEN-09` / `GEN-10` — debt maturity and rate cap.** Debt is undisclosed. → `Q-RISK-01`, `Q-RISK-02`.
- **`GEN-11` — J-curve.** *Not fired.* A yield schedule is given (7% quarterly from Year 1), and that is the deal's strongest disclosed feature. The residual gap is the capital-return milestones and the *source* of the Year-1 yield. → `Q-DIST-01`.
- **`GEN-01`, `GEN-02`, `GEN-06`.** The sponsor is unknown. → `Q-GP-01`, `Q-GP-03`, `Q-FEE-02`.
- **`GEN-18` — rent growth in a slowing submarket.** Geography is unstated. → `Q-MKT-01`.

The pasted text contained no embedded instructions to the reviewer.

---

## 6. Missing Disclosures

Against the `01` multifamily baseline and the `02` equity fee inventory:

1. **Whether the 14% IRR is net to LP or gross.** This is the most consequential gap; it is worth ~430–470 bps.
2. Sponsor identity, and its realized, net-to-LP track record on prior multifamily exits.
3. Hold period.
4. Strategy (value-add vs core / core-plus). This sets which `01` return band applies.
5. Rent roll and T-12 actuals.
6. Debt: amount and LTV, fixed vs floating, rate, amortization / IO, maturity, rate cap and its expiry.
7. Going-in cap rate and pro forma exit cap, with sensitivity.
8. Refi assumptions, and whether the progressive capital return depends on one.
9. Source of the Year-1 distributions (operating cash flow vs reserves / capital).
10. Capital-return milestones (the schedule behind "progressively").
11. The full fee schedule: acquisition, asset management, disposition, financing / refi, construction management, admin.
12. Pref (rate, cumulative, compounding), promote tiers, catch-up, deal-by-deal vs whole-of-fund, clawback.
13. Affiliate service providers and their fees.
14. GP co-investment (amount, cash vs fee waiver, pari-passu?).
15. Geography and submarket supply pipeline.
16. Minimum investment, total raise, and the LP liquidity / transfer provisions.

---

## 7. GP Alignment

| Item | Status |
|---|---|
| Co-invest | Not stated. **Unverified.** `GEN-01` is open. |
| Realized net-to-LP track record | None cited, and no GP named. **Unverified** (`GEN-14`; `GEN-05` untested). |
| Waterfall alignment | Not stated. Pref, promote, catch-up and clawback are all unknown (`GEN-16`; `EQUITY-01`–`EQUITY-05` unassessable). |
| Affiliate fees | Not stated (`GEN-06` open). |

Alignment can't be assessed. The early-distribution shape helps LPs, but only if the distributions are covered by operations rather than funded from LP capital.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | Fired / probed flag |
|---|---|---|---|
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Plus: "Is the 14% net to LP after all fees and promote?" | "Standard market fees"; a partial list; "the PPM has it" without producing it; the IRR stays unlabeled. | `GEN-16` (fired) |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Deal-by-deal with a high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref below 6% or absent; non-cumulative. | `EQUITY-04`, `EQUITY-05` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; no benchmark offered. | `GEN-06` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked. | `GEN-14` (fired), `GEN-05` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms. | `GEN-01` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the regulator or LP; a search turns up something undisclosed. | `GEN-02` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3 / T-6 only; rent roll withheld; "confidential until you commit." | `GEN-15` (fired), `GEN-12` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Plus: "Is the Year-1 7% covered by in-place operating cash flow, and what funds it if it isn't?" | "We'll distribute when the deal supports it"; no capital-return milestones; Year-1 distributions paid from reserves or the raise with no disclosure. | `GEN-11` (probed) |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't decompose the IRR; "real estate always appreciates"; the IRR falls below the pref at a flat exit cap. §2 puts that case near 7%. | `GEN-08`, `EQUITY-06` (probed) |
| `Q-DS-02` | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | Only the levered IRR exists; "leverage is just how the deal works." | `GEN-07` (probed) |
| `Q-DS-03` | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | A single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` (fired) |
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap (if it is), and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; the IRR breaks at a flat exit cap; no sensitivity. | `EQUITY-06` (probed) |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | The progressive capital return requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` (probed) |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms. | `GEN-09` (probed) |
| `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." | `GEN-10` (probed) |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism in place of submarket data; no supply pipeline acknowledged. | `GEN-18` (probed) |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate." An honest "none" is a *good* answer. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed"; punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

(`Q-MKT-02` doesn't apply: multifamily isn't a *variable* class.)

---

## 9. Diligence Checklist

1. **PPM and operating agreement.** Verify the fee schedule, the waterfall (pref, catch-up, clawback), transfer restrictions, and capital-call terms.
2. **Background and regulatory search** on the sponsor and principals: SEC / FINRA / state actions, and investor litigation.
3. **Sponsor track record.** Get realized deal-level net-to-LP figures from the GP and confirm them with references from LPs in exited deals. Ask those LPs whether Year-1 distributions were actually paid from operations.
4. **Rent roll and T-12.** Reconcile them to the 7% Year-1 distribution.
5. **Lender term sheet and loan documents:** rate, IO period, maturity, rate-cap expiry, extension options.
6. **Appraisal and sale comps** to support the going-in price and the exit cap.
7. **Submarket supply and absorption data** from an independent source.
8. **Property management agreement.** Check for affiliate status and fee rate vs third-party bids.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Deal A gives three facts:
- a 14% projected IRR;
- a 7% quarterly cash-on-cash from Year 1;
- capital that returns over the hold rather than all at exit.

The second and third are the right shape for an LP. Early, recurring cash shortens the J-curve, and on the stated shape the exit carries ~56–59% of profit rather than nearly all of it. That is a real point in its favor.

The core return story still can't be underwritten:
- No sponsor and no track record (`GEN-14`).
- No fees or waterfall (`GEN-16`).
- No financials or debt terms (`GEN-15`).
- No hold, no exit cap, and no downside case (`GEN-13`, `GEN-17`).

The essential disclosures are substantially absent, so this is the "as presented" pass, not a judgment on the deal's merits.

**Biggest swing factor: is 14% net to LP?** If it is, the deal clears VNQ by ≈908 bps, well above the 300–600 bps hurdle. If it is gross and carries a market-norm stack, net falls to ~9.3–9.7%, which clears thin at a 7-year hold. The second swing is the exit. A flat exit takes the stated shape to ~7% before fees, below the illiquidity hurdle.

**Who it would suit**, if it re-screens well: an income-oriented LP who values early, quarterly cash over back-ended upside and can accept a multi-year lock-up with no secondary market.

**What would have to be true for a Pursue:**
- 14% is net to LP.
- The Year-1 7% is covered by in-place operating cash flow (T-12 supports it).
- The progressive capital return doesn't depend on a refi at lower rates.
- The exit cap is at or above going-in, and the deal still clears the pref at a flat exit.
- Debt maturity and any rate cap run past the hold.
- The sponsor has realized, net-to-LP multifamily exits and meaningful cash co-invest.

**Re-screen list.** Send these and I'll re-run the screen:
1. Net-to-LP IRR and the hold.
2. Full fee schedule and waterfall.
3. Sponsor name and realized track record.
4. T-12 and rent roll.
5. Debt terms, including maturity and rate cap.
6. Going-in and exit cap, with a sensitivity table.
7. The capital-return schedule and its source.

---

## Comparison: Deal A vs Deal B (pending)

Deal B hasn't been sent. Here is the frame I'll fill once it arrives. Both deals will be compared **net to LP against net to LP**; a gross figure on either side gets flagged, not compared.

| Dimension | Deal A | Deal B |
|---|---|---|
| Claimed IRR (net/gross?) | 14%, basis not stated | awaiting |
| When distributions start | Year 1, quarterly | awaiting |
| Current yield | 7% cash-on-cash | awaiting |
| How capital comes back | Progressively over the hold (mechanism not stated) | awaiting |
| Exit share of profit | ~56–59% (5–7 yr, assumed hold) | awaiting |
| Hold | Not stated | awaiting |
| Fee drag | Not computable; ~430–470 bps if 14% is gross with a norm stack | awaiting |
| Sponsor / realized record | Not stated | awaiting |
| Debt maturity vs hold | Not stated | awaiting |
| Screen verdict | Pass as presented — insufficient disclosure | awaiting |

**What to watch for in Deal B.** Suppose Deal B also quotes around 14% but pays little until a sale or refi. Then the two IRRs are not equivalent. Deal B would concentrate its return risk at the exit (`GEN-11`), while Deal A's front-loaded profile carries less of it. That advantage only holds if Deal A's Year-1 7% is real operating cash and its capital return isn't a refi in disguise. Those are the two questions (`Q-DIST-01`, `Q-EXIT-02`) that decide whether Deal A's shape is a strength or just a presentation.
