# Eval fixture 08
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pass.** Six RED flags fire on terms the sponsor has already stated: zero GP capital, a principal named in a prior SEC action, a 50% promote in an American waterfall with no clawback, a rate cap that expires before the loan matures, and a track record made only of unrealized marks. No missing disclosure could rescue this structure as described.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | What you told me |
|---|---|
| Asset class | Multifamily 🟢. The subtype isn't stated; it's treated as value-add, the dominant retail-LP syndication category (`01`) 🟡 |
| Deal type | Equity syndication, single asset 🟢 |
| Sponsor | Not stated (name unknown). One principal was named in a prior SEC action 🟢 |
| GP co-invest | None. Sponsor's words: "our expertise is our investment" 🟢 |
| Geography / submarket | Not stated |
| Minimum investment | Not stated |
| Total raise / equity | Not stated |
| Hold period | Not stated |
| Claimed return (IRR / multiple / cash-on-cash) | Not stated. Only an upside case is shown 🟢 |
| Gross vs net basis | Not stated |
| Preferred return | Not stated |
| Waterfall | American (deal-by-deal), 50% promote, no clawback 🟢 |
| Catch-up / split tiers | Not stated |
| Fees (acquisition, asset mgmt, disposition, financing, admin) | Not stated |
| Debt | Floating rate; rate cap expires in 12 months (≈ Nov 2027); loan matures in 2028 🟢. Rate, spread, LTV, cap strike and extension options aren't stated |
| Track record | All current deals, unrealized marks only 🟢 |

---

## 2. Return Stress-Test

**No claimed return was disclosed, so every figure below is illustrative.** Each one rests on 🔴 assumed inputs. A 5-year hold is assumed (the low end of the `01` value-add range, since the loan matures in 2028), along with an 8% simple pref and a 100% catch-up. The only disclosed economic input is the 50% promote. Undisclosed fees are passed as 0, which makes these figures a best case for the LP.

| Case | Assumed gross deal IRR 🔴 | Est. net-to-LP IRR | vs VNQ (4.92% 10yr) | 5-yr illiquidity hurdle (~300–400 bps) |
|---|---|---|---|---|
| Bull: the sponsor's upside case delivers | 20% | 11.77% (promote only) | +685 bps | Clears comfortably |
| Base: delivers a mid-range value-add gross | 15% | 8.53% (promote only) | +361 bps | Clears, thin (lower half of band) |
| Base + market-typical fee stack 🔴 (2% acq, 1.5% AM, 1% dispo, 0.3% admin) | 15% | 6.13% | +121 bps | **Fails** |
| Flat: no value-add uplift | 8% | 6.96% (promote only) | +204 bps | **Fails** |
| Bear: cap expiry → debt-service reset → 2028 maturity into a tight refi market | n/a | Distributions suspended; capital call or rescue capital; principal loss possible | n/a | Fails. Not computable without debt terms |

(`scripts/fee_drag_calculator.py` and `scripts/benchmark_comparator.py`, deal type `multifamily-value-add`, 5-yr lock-up.)

**The 2–3 swing assumptions:**
1. **Debt cost after the cap expires.** This is the dominant swing. Once the cap expires (≈ Nov 2027), the loan floats unhedged for its remaining term, which runs to the 2028 maturity month (not stated). Debt service resets to the market rate, and that rate isn't modeled anywhere you've been shown 🟢/🟡.
2. **Refinance or sale at the 2028 maturity.** The loan comes due roughly 14–25 months from today. For a value-add plan, that is almost certainly inside the business-plan horizon 🟡. The hold isn't stated, so this is a probe, not a fired flag (§5).
3. **Exit cap / rent growth.** These are the usual biggest swing in multifamily pro formas (`01`). They aren't disclosed here, and the upside-only projection means no sensitivity exists 🟢.

**Treasury floor.** The 10yr Treasury is ≈ 5.18% (`05`, FRED 2026-09-24). The base-with-fees case (6.13%) pays ≈ 95 bps over a risk-free bond for a 5-year, single-asset, illiquid, unhedged-after-year-one position. **Concentration** (single asset vs VNQ's basket) and **dispersion** (`05`, Preqin note) both raise the premium you should demand above the table's band.

**Read:** the deal clears the lock-up hurdle only if the upside case lands and the fees turn out to be near zero. The 50% promote means the LP keeps only about half of every dollar of upside the projection relies on.

---

## 3. Where LP Returns Come From

**Can't tell from this, and that is the finding.** Nothing splits the return into in-place cash flow, exit and leverage, and no IRR, exit cap or distribution schedule has been disclosed 🟢.

What can be said:
- **Unlevered overlay (`05`).** NCREIF NPI unlevered private RE returned 5.00% trailing four quarters to Q2 2026, almost entirely income; residential returned 5.3% in 2025. Any upside-case IRR well above ~5% is coming from leverage and assumed appreciation, not in-place operations 🟢 (benchmark) / 🟡 (application). On this deal, the leverage is the part with a known expiry date: the hedge runs out in 12 months.
- **Financing-story family (`GEN-07`, `GEN-08`, `EQUITY-06`).** None can fire, because exit cap, going-in cap and IRR decomposition are all undisclosed. The structure points toward this family: floating debt, a short-dated cap, a near-term maturity and an upside-only projection 🟡. All three flags route to must-ask questions (§8: `Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`). They are not part of the verdict.
- **Distribution timing (`GEN-11`).** No schedule was given. A value-add plan facing a 2028 maturity may back-load LP capital return to a sale or refi event 🟡 (`Q-DIST-01`).

---

## 4. Fee Stack Summary

| Fee (`02` equity-syndication inventory) | Disclosed? | `02` typical | This deal |
|---|---|---|---|
| Promote / carry | Yes 🟢 | 15–30% above 6–10% pref; aggressive >30% | **50%: 20 points above the aggressive threshold** |
| Preferred return | No | 6–10% | Not stated (an absent or <6% pref = `EQUITY-04`) |
| Catch-up | No | 50 / 80 / 100% | Not stated |
| Clawback | Yes, none 🟢 | Rare in deal-by-deal; absence is a major flag | None |
| Acquisition fee | No | 1–2% of equity | Not stated |
| Asset management fee | No | 1–2% annual | Not stated |
| Disposition fee | No | 0.5–1% of sale | Not stated |
| Loan placement / refinance fee | No | 0.5–1.5% / 0.5–1% per event | Not stated, though a 2028 maturity makes a refi event likely 🟡 |
| Admin / IR | No | 0.1–0.5% or $1–3k/LP | Not stated |
| Affiliate fees (PM, construction mgmt) | No | Disclosed and benchmarked | Not stated |

**Gross-to-net drag: not computable from disclosure, and that is the finding** (`GEN-16`). Two illustrative points, both resting on 🔴 assumptions (15% gross, 5-yr hold, 8% pref, 100% catch-up):
- **Promote alone: ≈ 647 bps/yr.** This is a floor, with every undisclosed fee passed as 0. At a 100% catch-up the 8% pref only governs timing, and the GP takes 50% of total profit.
- **Promote + a market-typical fee stack: ≈ 887 bps/yr** (15.00% gross → 6.13% net).

Sensitivity: the drag depends heavily on the undisclosed catch-up. With no catch-up, the promote drag falls to ≈ 373 bps/yr (GP share ≈ 30% of profit). That makes the catch-up rate a must-know term alongside the pref.

Every ASSUMED input here (gross IRR, hold, pref, catch-up, the fee lines) is a §6 gap.

---

## 5. Red Flags

**RED**

| ID | Flag | Mechanism → LP exposure | Basis |
|---|---|---|---|
| `GEN-02` | Prior regulatory action | A principal was named in a prior SEC action. That signals a possible pattern of investor harm or compliance failure, and you'd be trusting this same person with discretionary control of your capital and reporting. | 🟢 stated; nature/outcome 🔴 unknown |
| `GEN-01` | Zero GP co-investment | "Our expertise is our investment" is the exact bad-answer signal in `Q-GP-01`. The GP earns fees and a 50% promote with no capital at risk: it's paid on the way up and loses nothing on the way down. | 🟢 stated |
| `EQUITY-01` | American waterfall with high promote | 50% is far above the 30% aggressive line in `02`. With one asset, the cross-deal "early winners / late losers" mechanism is muted, but the live exposure is promote paid on interim events (operating cash above the pref, refi or supplemental-loan proceeds) before the final outcome is known. | 🟢 terms stated; single-asset mechanism 🟡 |
| `EQUITY-02` | No clawback | If promote is paid on interim distributions or a refi and the 2028 maturity or the exit then goes badly, you have no right to recover it. | 🟢 stated |
| `GEN-10` | Rate cap expiry risk | The cap expires ≈ Nov 2027 and the loan runs to 2028 unhedged. This is the 2022–24 pattern: cap expires, rates stay elevated, debt service spikes and erases distributions, and the refi needed at maturity is priced off the same rates. | 🟢 stated |
| `GEN-14` | Unrealized-only track record | Every deal is current and carried at marks. The GP has never shown it can exit and return LP capital, so the track record is unverified. The `GEN-05` twin (project- vs net-to-LP IRR) is untested; if the marks are also project-level, this becomes a RED cluster with no validated LP-outcome data at all. | 🟢 stated (`GEN-05` 🔴 unknown) |

**YELLOW–RED** (treat as RED until answered)

| ID | Flag | Mechanism → LP exposure | Basis |
|---|---|---|---|
| `GEN-16` | No fee / incomplete waterfall disclosure | Fees and the pref/catch-up are absent, so gross-to-net drag can't be known. Undisclosed fees are still paid. | 🟢 absent from what you shared |
| `GEN-15` | Missing financials | No rent roll, no T-12, and incomplete debt terms (rate, spread, LTV, cap strike, extensions), so the asset can't be underwritten. | 🟢 absent from what you shared |

**YELLOW**

| ID | Flag | Mechanism → LP exposure | Basis |
|---|---|---|---|
| `GEN-13` | Projections with no downside case | Upside-only projections hide how fragile the return is, which matters most on a deal with an expiring hedge and a near-term maturity. The pattern also overlaps with `GEN-03` (projections standing in for underwriting), cited here and not fired separately. | 🟢 stated (`GEN-03` 🟡) |
| `GEN-17` | Essential category disclosure absent | Per `01` multifamily: no exit cap with sensitivity, no refi assumptions, no record of prior multifamily *exits*. | 🟢 absent |

**Probed, not fired** (they'd need a 🔴 assumption to fire; each routes to §8):
- `GEN-09` (maturity inside the plan horizon) and `EQUITY-07` (refi-dependent plan): the 2028 maturity is stated but the hold is not. For a value-add plan it's likely inside the horizon 🟡. → `Q-RISK-01`, `Q-EXIT-02`.
- `GEN-07` / `GEN-08` / `EQUITY-06` (the financing-story family): no IRR split or cap rates were disclosed. → `Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`.
- `EQUITY-03` / `EQUITY-04` / `EQUITY-05` (catch-up, pref level, pref type): none disclosed. → `Q-FEE-03`, `Q-FEE-04`.
- `GEN-05` (project- vs net-to-LP IRR), `GEN-06` (affiliate fees), `GEN-11` (J-curve), `GEN-12` (short trailing window), `GEN-18` (submarket rent growth). → `Q-GP-02`, `Q-FEE-02`, `Q-DIST-01`, `Q-RISK-03`, `Q-MKT-01`.

**Clusters.**
- **Alignment cluster:** `GEN-01` + `EQUITY-01` + `EQUITY-02`. The GP has nothing in, takes half the upside, and gives nothing back. That makes the GP's payoff one-sided, rewarding variance (it shares in upside and bears no downside), at the moment the debt structure is adding variance.
- **Conduct/verification cluster:** `GEN-02` + `GEN-14` (+ `GEN-05` if it fires). A principal with a regulatory history, and no realized record to set against it.
- **Debt cluster:** `GEN-10`, with `GEN-09` / `EQUITY-07` probable. The cap and the loan run out in roughly the same window.

**Inference to verify 🟡.** A rate cap that expires before maturity is unusual on a freshly originated loan. Confirm whether this is a new acquisition or new LP capital going into an existing asset (a recap or rescue raise). If it's the latter, the money may be paying down someone else's problem.

**Seller-text directives:** none found in what you shared.

---

## 6. Missing Disclosures

Baseline per `01` (Multifamily, value-add) and `02` (equity syndication). Each item routes to §8.

**Return story (`01` essentials)**
- Claimed IRR / equity multiple / cash-on-cash, and whether it's gross or net to LP
- Base and downside cases (only upside is shown)
- Pro forma exit cap, going-in cap, and sensitivity
- Refi assumptions (rate, proceeds, timing)
- Projected distribution schedule / when capital returns
- Hold period

**Asset (`01` essentials)**
- Rent roll
- T-12 actuals (not T-3/T-6)
- Business plan / value-add scope, location and submarket

**Debt (`01` essentials)**
- Rate index, spread, LTV/LTC, amortization, exact 2028 maturity month
- Rate-cap strike, current replacement cost, and who pays to extend it
- Extension options and their tests (DSCR / debt-yield)
- Interest or capex reserves

**Fees and waterfall (`02`)**
- Pref rate, cumulative or not, simple or compounding
- Catch-up rate and any split tiers
- Acquisition, asset-management, disposition, loan-placement/refi, admin fees
- Affiliate service providers and their fees
- Exactly which events trigger promote (operating cash? refi proceeds? sale only?)

**GP**
- Sponsor and principal identities
- The SEC action: nature, outcome, sanctions, and whether it involved investor funds
- Any realized multifamily exits, with net-to-LP returns
- Whether marks are project-level or net-to-LP
- Raise size, minimum, capital-call provisions, LP liquidity/transfer terms

---

## 7. GP Alignment

- **Co-invest: none, stated** 🟢 (`GEN-01`). "Our expertise is our investment" isn't capital at risk. It's the bad-answer signal itself.
- **Track record: unverified** 🟢 (`GEN-14`). It consists entirely of unrealized marks, with no exited deal and no realized net-to-LP figure. It isn't known whether the marks are project-level (`GEN-05`). Per the skepticism contract, this is treated as **no track record**.
- **Waterfall alignment: poor** 🟢 (`EQUITY-01`, `EQUITY-02`). The 50% promote is far above market (`02`: 15–30%). In an American waterfall with no clawback, the GP can bank promote on interim cash before the deal's outcome is settled. The pref and catch-up are unknown, so even the LP's priority position is unconfirmed.
- **Regulatory history: present** 🟢 (`GEN-02`). Details unknown 🔴.
- **Affiliate fees: unknown** 🔴 (`GEN-06`). With no capital in, the GP's economics run entirely through fees and promote. That makes the undisclosed fee lines more consequential, not less 🟡.

**Net read:** the GP's economics don't depend on yours. It makes money if the deal works, collects fees if it doesn't, and has nothing to lose if the 2028 maturity goes badly.

---

## 8. Questions for the GP

Must-ask questions are ordered by severity of the fired flag. A bad answer on any of the first six confirms the Pass.

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | Flag |
|---|---|---|---|
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation? Give me the SEC matter's nature, outcome and sanctions." | Deflects to "nothing material"; blames the regulator; a search surfaces something they didn't volunteer. | `GEN-02` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | **Already given:** "our expertise is our investment." Any follow-up offering a fee waiver or token amount instead of pari-passu cash confirms it. | `GEN-01` |
| `Q-GP-02` | "Restate your track record as net-to-LP IRR on fully-realized, exited deals only." | Only project- or GP-level IRR; "most deals are still performing"; can't separate realized from marked. | `GEN-14`, `GEN-05` |
| `Q-FEE-03` | "The waterfall is deal-by-deal with a 50% promote and no clawback. What events pay promote (operating cash, refi proceeds, sale), and what protects LPs if the exit underperforms after promote is paid?" | Can't explain the catch-up or the trigger events; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` (`EQUITY-03`) |
| `Q-RISK-02` | "When exactly does the rate cap expire relative to the 2028 maturity, what's the current cost to extend or replace it, and who funds that?" | Extension cost not modeled; "rates should be lower by then." | `GEN-10` |
| `Q-RISK-01` | "What's the projected hold relative to the 2028 maturity, and what's the refinance or extension plan?" | "We'll refinance" with no terms; no plan if the refi market is shut. | `GEN-09` (probe) |
| `Q-EXIT-02` | "Does capital return depend on a 2028 refinance, and what happens to distributions if it's not available on the assumed terms?" | Requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` (probe) |
| `Q-FEE-04` | "What preferred return do LPs receive before promote, and is it cumulative and compounding?" | Below 6% or absent; non-cumulative. | `EQUITY-04`, `EQUITY-05` |
| `Q-FEE-01` | "Provide the complete fee schedule and the full distribution waterfall." | "Standard market fees"; "the PPM has it" without producing it. | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are rates third-party-benchmarked?" | "All arm's-length" without naming providers. | `GEN-06` |
| `Q-DS-03` | "What is the return under a bear case: flat rents, higher exit cap, no refinance, cap not extended?" | "We underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Won't decompose; "real estate always appreciates." | `GEN-08`, `EQUITY-06` (probe) |
| `Q-DS-02` | "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | No unlevered view exists; "leverage is just how the deal works." | `GEN-07` (probe) |
| `Q-EXIT-01` | "What exit cap is assumed vs going-in, and what's the IRR at an exit cap equal to or above going-in?" | Exit below going-in on "cap rates will compress"; no sensitivity offered. | `EQUITY-06` (probe) |
| `Q-RISK-03` | "Provide T-12 actuals, the current rent roll, and complete debt terms." | T-3/T-6 only; "financials are confidential until you commit." | `GEN-12`, `GEN-15` |
| `Q-DIST-01` | "What's the projected distribution schedule, and when does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones. | `GEN-11` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism; no supply pipeline acknowledged. | `GEN-18` |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold ends?" | "A secondary market may develop"; silence. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed call?" Escalate if the cap-extension or refi answer implies new equity. | "Calls as needed"; punitive dilution buried in the docs. | — |
| `Q-GP-04` | "How have headcount and monitoring capacity grown with AUM?" | AUM multiplied, team flat; no named asset manager. | `GEN-04` |
| `Q-LIQ-02` | "When are K-1s delivered, and have you met the filing deadline historically?" | "As soon as we can"; history of extensions. | — |

---

## 9. Diligence Checklist

These are third-party checks, independent of what the GP tells you.

- [ ] **Regulatory/background:** pull the SEC action (SEC litigation releases and administrative proceedings), FINRA BrokerCheck, state securities regulators, and court dockets on every principal. Confirm the outcome independently.
- [ ] **PPM and operating agreement:** promote trigger events, pref terms, catch-up, fee schedule, affiliate fees, capital-call and dilution provisions, GP removal rights, transfer restrictions.
- [ ] **Loan documents / lender:** maturity date, extension options and tests, rate-cap agreement (strike, expiry, extension requirement), reserves, recourse, and any lender-required cap purchase.
- [ ] **Rate-cap replacement quote** from a third-party hedge advisor at current pricing.
- [ ] **Financials:** T-12 and rent roll, ideally reconciled to bank statements or audited/reviewed statements.
- [ ] **Valuation:** independent appraisal or broker opinion of value, plus sale and rent comps in the submarket.
- [ ] **Track-record verification:** offering documents and investor reports for prior deals; confirm whether any deal has exited and what LPs actually received.
- [ ] **Transaction context:** confirm whether this is an acquisition or a recap/rescue raise into an existing asset.

---

## 10. Verdict

**Pass.**

*Screening output only, not investment advice.*

**Reasoning.** This is a merits verdict, not "Pass as presented — insufficient disclosure." The core return story is also undisclosed (no IRR, exit cap, fees or financials), but the decision doesn't rest on that. It rests on six RED flags that are all stated facts 🟢:
- **Alignment is inverted.** The GP has zero capital in (`GEN-01`), takes a 50% promote far above the 30% aggressive line, and is paid through an American waterfall with no clawback (`EQUITY-01`, `EQUITY-02`).
- **Conduct is unverified.** A principal has a prior SEC action (`GEN-02`), and the track record is unrealized marks only (`GEN-14`), so there's no realized history to offset it.
- **The debt has a dated failure point.** The rate cap expires ≈ 12 months out, before a 2028 maturity (`GEN-10`). This is the specific mechanism behind the 2022–24 multifamily-syndication capital calls.

On top of that, the only projection is an upside case (`GEN-13`). Even granting the upside, the illustrative math gives the LP about half of it, and with market-typical fees the base case fails a 5-year illiquidity hurdle (≈ 121 bps over VNQ vs ~300–400 bps needed; ≈ 95 bps over the 10yr Treasury). All of those figures are 🔴 assumed.

**Biggest swing factor:** debt cost after the cap expires, and the refinance or sale terms available at the 2028 maturity. On an unhedged, floating, single-asset deal, that one variable decides whether LPs get distributions, face a capital call, or lose principal. Under this waterfall, the GP doesn't share the downside.

**Who it might suit:** an investor who can afford a total loss of the allocation, has independently cleared the SEC matter, and is deliberately speculating on a falling-rate path. Even then, the 50% promote takes half of any win.

**What would have to be true to re-screen.** All of the following, not some:
1. The SEC matter is independently verified as minor, fully resolved, and not involving investor harm, and the principal has no ongoing control role.
2. The GP commits meaningful cash co-invest, pari-passu with LPs.
3. The promote comes down into the 15–30% market range above a cumulative pref of 6% or more, with promote paid on sale only, or a secured/escrowed clawback is added.
4. The rate cap is extended or replaced to maturity, fully funded, and a credible refi or extension path for 2028 is shown with terms.
5. Base and bear cases are provided, the bear case preserves LP capital, and the net-to-LP base case clears VNQ by the illiquidity premium after all fees.
6. Realized, net-to-LP results on exited deals exist, or the GP's inexperience is priced into the terms.

Without items 1–4, the Pass stands no matter what the remaining disclosures show.
