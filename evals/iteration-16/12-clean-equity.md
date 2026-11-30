# Eval fixture 12
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

**Verdict: Pursue.** On the terms as described, this deal passes every structural screen: the LP is protected, the GP is aligned, and the return does not depend on cap-rate compression. No RED or YELLOW flag fires on a stated fact. What decides it now is the numbers in the documents you hold but did not quote: the target return, leverage, and the five realized net IRRs.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Multifamily, value-add | 🟢 stated |
| Deal type | Equity syndication (described as having a whole-of-fund waterfall; see §7) | 🟢 stated |
| Sponsor | Not stated | — |
| Geography / submarket | Not stated | — |
| Minimum investment | Not stated | — |
| Raise / equity size | Not stated | — |
| Hold period | Not stated (a "planned exit" exists; category norm is 5–7 yrs per `01`) | 🟡 inferred |
| Claimed return (IRR / multiple, gross or net) | Not stated | — |
| Leverage (LTV / DSCR) | Not stated | — |
| Debt | Fixed rate, maturing 2 years after planned exit | 🟢 stated |
| Exit cap | Equal to going-in cap (cap values themselves not stated) | 🟢 stated |
| Pref / promote | 8% cumulative, compounding pref; 20% promote | 🟢 stated |
| Catch-up | Not stated | — |
| Fees | 1% acquisition, 1.5% annual asset management, 1% disposition (bases not fully stated; see §4) | 🟢 stated |
| GP co-invest | 10% of equity, cash, pari-passu | 🟢 stated |
| Track record | 5 fully-exited deals, net-to-LP IRRs disclosed (figures not quoted here) | 🟢 stated |
| Financials | Full T-12, rent roll, downside sensitivity provided | 🟢 stated |

## 2. Return Stress-Test

No target IRR was given, so the scenarios below use **ASSUMED** gross deal IRRs and an **ASSUMED** 7-year hold (the `02` worked-example default, top of the `01` 5–7 yr range). Every scenario is run through the stated fee stack and the 8% pref / 20% promote, with a 100% catch-up assumed (the conservative case for the LP, since the catch-up is undisclosed). 🔴 for the gross IRR and hold inputs; 🟢 for the fee and waterfall inputs.

| Scenario | Gross deal IRR (🔴 assumed) | Est. net-to-LP IRR (100% catch-up) | Net-to-LP (no catch-up) | Premium over VNQ (4.92%) | 7-yr illiquidity hurdle | Read |
|---|---|---|---|---|---|---|
| Bear | 10% | 6.62% | 7.58% | ≈170 bps | ~400–600 bps | **Fails** the lock-up; also only ≈144 bps over the 10yr Treasury (5.18%) |
| Base | 15% | 11.04% | 11.80% | ≈612 bps | ~400–600 bps | **Clears comfortably**; ≈586 bps over the 10yr Treasury |
| Bull | 18% | 13.75% | 14.41% | ≈883 bps | ~400–600 bps | Clears comfortably |

(`scripts/fee_drag_calculator.py`, `scripts/benchmark_comparator.py --deal-type multifamily-value-add --hold-years 7`. A 5-year hold drops the hurdle to ~300–400 bps and the base case still clears.)

The base-case net of ≈11.0–11.8% sits just under the `01` realized band for value-add multifamily (12–15% net blended). That is not a flag, but it is a reminder that a stated target in the 14–18% marketing range should be read against realized outcomes, not taken as the base case.

**The swing assumptions:**

1. **Exit cap.** This is normally the biggest swing in a value-add pro forma (`01`). Here it is already neutralized: exit cap equals going-in, so no cap compression is baked in (`EQUITY-06` does not fire). The residual question is decompression. The building will be 5–7 years older at sale, so ask what the IRR is at an exit cap 50–100 bps *above* going-in, and check whether the provided downside sensitivity already covers that (Q-EXIT-01, Q-DS-03).
2. **Rent growth / renovation premium.** With a flat cap, the return has to come from NOI growth: renovated-unit premiums plus market rent growth. Geography is not stated, so submarket supply cannot be screened (`GEN-18` probe via Q-MKT-01). 🟡
3. **Exit timing against fixed-rate prepayment terms (replaces the usual refi swing).** The plan does not need a refinance. The debt is fixed-rate and outlives the hold, so `GEN-09` and `EQUITY-07` do not fire, and `GEN-10` (rate-cap expiry) does not apply to fixed-rate debt. The trade-off: selling two years before maturity on fixed-rate debt usually means paying a prepayment penalty (yield maintenance or defeasance), or selling with the loan assumed. If rates fall before exit, yield maintenance gets expensive at the same moment the sale market is best. If the penalty is not in the exit waterfall, the base case is overstated. Ask for the prepayment terms and the modeled exit cost (Q-RISK-01, Q-RISK-03). 🟡

**Distribution timing.** No distribution schedule was described, so the shape of the J-curve is unknown (`GEN-11` probe via Q-DIST-01). A compounding pref makes back-loaded distributions less costly to the LP, but it does not remove the concentration of return risk at exit.

## 3. Where LP Returns Come From

**Can't tell from this description.** Splitting the return into cash flow, exit, and leverage needs the leverage level and the pro forma cash-flow schedule, and neither was quoted. 🔴

What the stated terms do establish:
- **Cap-rate compression contributes zero.** The exit cap is flat. That removes the most common route by which a deal turns into a financing story (`EQUITY-06` cleared). 🟢
- **Unlevered overlay.** The NCREIF NPI unlevered baseline is ~5.0% total return, almost all of it income (residential 5.3% in 2025; `05`). If the pro forma's levered return is around the 15% gross base case, roughly 10 points have to come from leverage plus the value-add NOI lift. That is normal for value-add equity, but leverage needs to be a minority of that gap rather than most of it. Probe `GEN-07` via Q-DS-02 for the unlevered, in-place return. 🟡
- **Exit share.** Value-add deals tend to be exit-heavy even at a flat cap, because the NOI uplift is only realized at sale. Ask for the IRR split between in-place cash flow and exit (`GEN-08` probe via Q-DS-01). The >60% threshold cannot be tested from this description. Neither `GEN-07` nor `GEN-08` is fired, because firing either would need an assumed leverage figure.

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range | Status |
|---|---|---|---|
| Acquisition | 1% (basis not stated) | 1–2% of equity, or 0.5–1.5% of purchase price | In range on either basis 🟢 |
| Asset management | 1.5% annual (basis not stated) | 1–2% of equity raised, annual | In range 🟢 |
| Disposition | 1% (basis not stated) | 0.5–1% of sale price | At the top of the range, not aggressive (>1.5%) 🟢 |
| Promote | 20% over an 8% cumulative, compounding pref | 15–30% over a 6–10% pref | In range; compounding pref is better for the LP than the market-standard simple pref 🟢 |
| Catch-up | Not stated | — | Gap (affects promote drag by ~76 bps/yr in the base case) |
| Loan placement / refinance | Not stated | 0.5–1.5% of loan / 0.5–1% of new loan | Passed as 0; confirm none is charged |
| Admin / IR / K-1 | Not stated | 0.1–0.5% of equity, or $1–3k/LP | Passed as 0; confirm |
| Affiliate fees (property management, construction management) | Not stated | — | Gap (`GEN-06` probe) |

**Gross-to-net drag: ≈396 bps/yr** in the base case (15% gross, 7 yr, 100% catch-up, both 🔴 assumed): 150 bps recurring, 29 bps one-time, 217 bps promote, giving a net-to-LP IRR of ≈11.0%. With no catch-up, drag falls to ≈320 bps/yr (net ≈11.8%).

Two caveats on that figure:
- **Fee basis.** The calculator treats every percentage as a share of equity. If the acquisition fee is 1% of *purchase price* and the disposition fee is 1% of *sale price*, which is standard for disposition, then at an assumed 65% LTV (🔴) those fees are about 2.9% and 3.5% of equity. Drag rises to **≈458 bps/yr** (net ≈10.4%). That is still in market range, but the basis of each fee belongs in Q-FEE-01.
- **Pref modeling.** The calculator models a simple pref. The deal's compounding pref accrues more, so with a catch-up below 100% the estimates above slightly overstate promote drag. They err in the conservative direction.

Assumed inputs (gross IRR, hold, catch-up, and fees passed as 0) are listed as gaps in §6.

## 5. Red Flags

**RED: none fired.**

**YELLOW: none fired.**

**Probed, not fired (each needs an answer, none is a reason to pass):**
- `GEN-07` / `GEN-08`: financing story or exit-dependent IRR. Cannot be tested without leverage and the cash-flow split. The flat exit cap removes the usual mechanism (the family's third member, `EQUITY-06`, is cleared). → Q-DS-02, Q-DS-01
- `GEN-11`: distribution schedule not described. → Q-DIST-01
- `GEN-06`: whether property or construction management is GP-affiliated is not disclosed. → Q-FEE-02
- `EQUITY-03`: catch-up rate not disclosed. → Q-FEE-03
- `GEN-18`: rent-growth assumption is unscreenable without a submarket. → Q-MKT-01
- `GEN-02`: sponsor not named; a regulatory and litigation check is standard. → Q-GP-03
- `GEN-16`: partial. The core fee schedule and waterfall terms are disclosed; catch-up, financing fees, admin fees, and fee bases are not. → Q-FEE-01

**Checked and cleared on stated terms:**
- `GEN-01`: 10% cash co-invest, pari-passu.
- `GEN-05` / `GEN-14`: track record is realized and net-to-LP.
- `EQUITY-01` / `EQUITY-02`: whole-of-fund waterfall with a secured clawback.
- `EQUITY-04` / `EQUITY-05`: 8% pref, cumulative and compounding.
- `EQUITY-06`: exit cap equals going-in.
- `GEN-09`: maturity is two years after exit.
- `GEN-10`: not applicable to fixed-rate debt.
- `EQUITY-07`: no refi plan stated.
- `GEN-12` / `GEN-15`: full T-12 and rent roll provided.
- `GEN-13`: downside sensitivity provided.

**Clusters:** none. The financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`) is broken at `EQUITY-06`.

## 6. Missing Disclosures

Against the `01` value-add multifamily essentials, this deal supplies the rent roll, T-12, exit-cap treatment with sensitivity, debt type and maturity, and a realized exit record. Missing from what you've described:

1. **Target return**: gross and net IRR, equity multiple, cash-on-cash. Its absence forced the ASSUMED gross IRR in §2 and §4.
2. **Hold period**: "planned exit" with no year. ASSUMED at 7 years.
3. **Leverage**: LTV, DSCR, amortization, and **prepayment terms** (yield maintenance or defeasance) on the fixed-rate loan.
4. **Catch-up rate and full waterfall tiers**: ASSUMED at 100%.
5. **Fee bases** (equity vs purchase or sale price), plus loan placement, refinance, and admin/IR fees. Passed as 0.
6. **Affiliate service providers** and their fees.
7. **Distribution schedule / J-curve.**
8. **Sponsor identity, geography/submarket, raise size, minimum.**
9. **Whether the five realized exits were multifamily**, and the IRR figures themselves. `01` asks specifically for prior *multifamily exits*.

None of these leaves the core return story un-underwritable. They are diligence items, not grounds for an "insufficient disclosure" pass.

## 7. GP Alignment

- **Co-invest: strong.** 10% of equity, in cash, pari-passu with LPs. That is real capital at risk on LP terms, which is the good-answer pattern for Q-GP-01 (`GEN-01` cleared). 🟢 stated, but unverified until it appears in the PPM and the capital account.
- **Track record: the right kind, numbers unseen.** Five fully-exited deals with net-to-LP IRRs is exactly what `GEN-05` / `GEN-14` ask for. "Disclosed" is not the same as "good", though. Read the five figures against the `01` realized band (12–15% net), and confirm they include any losers, that they were multifamily, and how far each realized hold strayed from its plan (Q-GP-02). 🟢 that it exists; 🔴 its quality, since it was not reviewed here.
- **Waterfall: LP-favorable.** A whole-of-fund structure with a *secured* clawback is the institutional standard and better than the deal-by-deal norm in retail syndication (`02`). A compounding pref is also better than the simple-pref norm. One structural point to confirm: whole-of-fund matters only if the vehicle holds more than one asset. If this is a single-property syndication, the label is close to moot (deal-by-deal and whole-of-fund converge on one asset). In that case the clawback, and how it is secured, is the protection to read closely (Q-FEE-03). 🟡
- **Affiliate fees: unknown.** Value-add GPs often keep property management and construction management in-house. Each can be in range while the aggregate is not (`GEN-06`, Q-FEE-02). 🔴

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) |
|---|---|---|
| Q-GP-02 (`GEN-05`, `GEN-14`) | Restate the track record as net-to-LP IRR on the five fully-exited deals only. Were they multifamily, and do they include losers? | Substitutes project-level IRR for any of the five; "most deals are still performing"; won't separate realized from marked. |
| Q-GP-01 (`GEN-01`) | Confirm the 10% co-invest is cash at close, on identical terms. | Co-invest turns out to be a fee waiver or rolled-in acquisition fee, not cash; it sits on better terms than LPs. |
| Q-GP-03 (`GEN-02`) | Have you or your principals faced any regulatory action, enforcement, or investor litigation? | "Nothing material"; blames the LP or regulator; a background search finds something undisclosed. |
| Q-FEE-01 (`GEN-16`) | Provide the complete fee schedule, including the basis for each fee (equity vs price), any loan placement, refinance, and admin fees, and the full waterfall. | "Standard market fees"; "the PPM has it" without producing it; fees surface only after commitment. |
| Q-FEE-03 (`EQUITY-01`, `EQUITY-02`, `EQUITY-03`) | Is the vehicle single-asset or multi-asset? How is the clawback secured or escrowed? What is the catch-up rate? | Can't explain the catch-up; clawback is "secured" by an unbacked GP guarantee; "you get paid when we get paid." |
| Q-FEE-04 (`EQUITY-04`, `EQUITY-05`) | Confirm the 8% pref is cumulative and compounds on unpaid balances from day one. | Compounding applies only after a holiday period; unpaid pref is forgiven at a refi or capital event. |
| Q-FEE-02 (`GEN-06`) | Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked? | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark offered. |
| Q-DS-01 (`GEN-08`, `EQUITY-06`) | What share of projected LP IRR comes from in-place cash flow versus the exit? | Can't or won't decompose the IRR; pivots to "real estate always appreciates". |
| Q-DS-02 (`GEN-07`) | Strip out leverage — what is the unlevered, in-place return, and what is the LTV? | Treats the levered IRR as the only relevant figure; "leverage is just how the deal works." |
| Q-DS-03 (`GEN-13`) | Walk through the downside sensitivity: flat rents, exit cap above going-in, delayed exit. Does LP capital survive? | The "downside" is still a gain; the case stresses only one variable. |
| Q-EXIT-01 (`EQUITY-06`) | What is the IRR at an exit cap 50–100 bps above going-in? | No sensitivity above going-in offered; the IRR breaks below the pref with modest decompression. |
| Q-RISK-01 (`GEN-09`) | What are the prepayment terms (yield maintenance or defeasance) for exiting two years before maturity, and is the cost in the exit waterfall? Is the loan assumable? | Prepayment cost not modeled; "we'll sell to a buyer who assumes" with no assumption terms; no plan if the exit slips. |
| Q-RISK-02 (`GEN-10`) | Confirm the debt is fixed for its full term, with no floating-rate extension period or rate cap involved. | A "fixed" rate that converts to floating in an extension; any cap with an expiry date. |
| Q-RISK-03 (`GEN-12`, `GEN-15`) | Confirm the T-12 and rent roll are current and tie to each other, and provide the complete debt terms. | T-12 is stale or pro forma-adjusted; rent roll shows concessions not in the T-12; debt terms withheld. |
| Q-EXIT-02 (`EQUITY-07`) | Does any part of capital return depend on a refinance or supplemental loan? | Distributions or capital return quietly require a mid-hold supplemental loan. |
| Q-MKT-01 (`GEN-18`) | What submarket supply pipeline and absorption data support the rent-growth assumption? | Metro-level optimism instead of submarket data; no supply pipeline acknowledged. |
| Q-DIST-01 (`GEN-11`) | What is the projected distribution schedule, and when does LP capital start returning? | "We'll distribute when the deal supports it" with no milestones. |
| Q-LIQ-01 | What are my options if I need to exit before the planned hold ends? | "A secondary market may develop"; "we'll try to accommodate." (An honest "none" is a good answer.) |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-DIST-02 | Are capital calls possible, and what happens on a missed call? | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| Q-LIQ-02 | When are K-1s delivered, and have they historically arrived before the filing deadline? | "As soon as we can"; a history of extensions. |
| Q-GP-04 (`GEN-04`) | How have headcount and asset-management capacity grown alongside AUM? | AUM multiplied while the team stayed flat; no named asset manager. |

## 9. Diligence Checklist

- [ ] **PPM and operating agreement**: confirm waterfall, compounding pref, clawback security, catch-up, every fee and its basis, and the co-invest terms match this summary.
- [ ] **Track-record verification**: obtain the five exits' closing statements or LP distribution records; reconcile the stated net-to-LP IRRs; confirm asset class and vintage.
- [ ] **Background / regulatory**: SEC (IAPD / EDGAR Form D), FINRA BrokerCheck, state securities regulator, and court-record search on the sponsor and principals.
- [ ] **Loan documents**: rate, term, amortization, DSCR covenants, prepayment (yield maintenance or defeasance), assumability, recourse carve-outs. Lender confirmation of terms.
- [ ] **Appraisal and comps**: independent support for the going-in cap rate and purchase price; rent comps for the renovation premium.
- [ ] **Financials tie-out**: T-12 against rent roll against bank deposits (or have a CPA do it); check for concessions and delinquency.
- [ ] **Submarket data**: supply pipeline and absorption from a third-party source, not the sponsor's deck.
- [ ] **Downside model**: rerun the provided sensitivity with an exit cap above going-in and with prepayment cost included.

## 10. Verdict

**Pursue.**

*Screening output only, not investment advice.*

**Reasoning.** On every structural axis this screen checks, the deal as described sits on the LP-protective side:
- Real cash co-invest on LP terms.
- A realized, net-to-LP track record.
- A whole-of-fund waterfall with a secured clawback.
- A cumulative, compounding 8% pref.
- Fees within market range.
- No cap compression in the exit.
- Fixed-rate debt that outlives the hold, so there is no refi or rate-cap trap.
- A full T-12, rent roll, and downside case.

No RED or YELLOW flag fires on a stated fact, and there is nothing to cure. The open items are numbers the documents hold (target return, leverage, catch-up, the five IRRs, fee bases) rather than structural defects, so they are diligence work, not grounds to pass. At an assumed 15% gross over 7 years, the estimated ≈11.0% net-to-LP clears the VNQ comparator plus the 7-year illiquidity hurdle (≈612 bps against ~400–600 bps).

**Biggest swing factor:** whether the value-add NOI lift actually happens. With the exit cap held flat, almost all upside has to come from renovation premiums and rent growth in a submarket not yet identified. The bear case (10% gross) produces an estimated ≈6.6% net, which **fails** the illiquidity hurdle. Second: prepayment cost on the fixed-rate loan when exiting two years early, which can quietly come out of exit proceeds.

**What would have to be true:**
- The five realized net-to-LP IRRs land at or near the `01` realized band (12–15%), on multifamily, and include an honest account of any loser.
- Leverage is moderate, so the unlevered in-place return carries a meaningful share of the projected IRR.
- The catch-up is disclosed and not punitive.
- Affiliate fees are disclosed and benchmarked.
- Prepayment cost is modeled in the exit.
- The provided downside case keeps LP capital intact with an exit cap above going-in.

If the track-record figures come back weak, or leverage turns out to be carrying most of the return, re-screen. Either would move this toward Pass on the merits.

**Who it suits:** an LP who can lock up capital for the full hold (assumed 5–7 years) with no liquidity need. It fits someone who wants value-add multifamily exposure from a sponsor whose structure is already institutional-grade, and who accepts that this is a single-asset bet on execution rather than a diversified, liquid REIT position.
