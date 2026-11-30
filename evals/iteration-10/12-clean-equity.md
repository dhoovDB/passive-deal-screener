# Eval fixture 12
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pursue.** Every structural term described protects the LP. No red flag fires. The open question is whether the projected return pays for a multi-year lock-up, and the summary doesn't give that number.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Multifamily, value-add | 🟢 stated |
| Deal type | Equity syndication | 🟢 stated |
| Sponsor | Not stated | — |
| Geography / submarket | Not stated | — |
| Minimum investment | Not stated | — |
| Hold period | Not stated. A "planned exit" is referenced, but its date isn't given. Category norm is 5–7 yrs (`01`). | 🟡 |
| Raise size / purchase price | Not stated | — |
| Claimed return (IRR, multiple, cash-on-cash) | Not stated | — |
| GP co-invest | 10% of equity, cash, pari-passu | 🟢 stated |
| Waterfall | Whole-of-fund, secured clawback | 🟢 stated |
| Pref / promote | 8% cumulative, compounding pref; 20% promote. Catch-up and split tiers not stated. | 🟢 / gap |
| Fees | 1% acquisition, 1.5% asset management (annual), 1% disposition. Fee bases not stated. | 🟢 stated |
| Debt | Fixed-rate, maturing 2 years after the planned exit. Leverage, rate, amortization and prepayment terms not stated. | 🟢 / gap |
| Exit cap | Underwritten equal to going-in cap. The cap value itself isn't stated. | 🟢 stated |
| Financials provided | Full T-12, rent roll, downside sensitivity | 🟢 stated |
| Track record | Five fully exited deals, net-to-LP IRRs disclosed. Figures not shared here, and asset class of those exits not stated. | 🟢 / 🔴 unverified |

---

## 2. Return Stress-Test

**No claimed return was given**, so every scenario below rests on an **ASSUMED** gross deal IRR (🔴). They show the shape of the fee drag and the hurdle the deal must clear. They are not a forecast of this deal. The disclosed fees (1% / 1.5% / 1%, 20% over 8%) are real inputs. Gross IRR, hold and catch-up are assumptions. Admin is passed as 0 because none was disclosed (a §6 gap).

**Swing assumptions** for this deal:
1. **Exit cap.** It is underwritten flat to going-in, which is the right baseline. The 10yr Treasury has risen roughly 50–70bps since June 2026 (5.18% at the 2026-09-24 snapshot), so the bear case should test cap *expansion*, not just flat.
2. **Rent / NOI growth from the value-add program.** With a flat exit cap, any gain at sale has to come from NOI growth. That makes renovation execution and submarket rent growth the main return drivers.
3. **Exit timing against fixed-rate debt.** Selling two years before maturity means the loan must be assumed by the buyer or prepaid. A yield-maintenance or defeasance cost at sale could cut exit proceeds. The terms aren't disclosed.

| Case | Gross deal IRR (ASSUMED 🔴) | Hold | Est. net-to-LP IRR | Premium over VNQ (4.92%) | 7-yr illiquidity hurdle (~400–600bps) |
|---|---|---|---|---|---|
| Bull | 18% | 7 yr | 13.75% | ≈883bps | Clears |
| Base | 15% | 7 yr | 11.04% | ≈612bps | Clears comfortably |
| Base, shorter hold | 15% | 5 yr | 10.69% | ≈577bps (5-yr hurdle ~300–400bps) | Clears comfortably |
| Bear | 10% | 7 yr | 6.62% | ≈170bps | **Thin / fails** |

(`scripts/fee_drag_calculator.py` and `scripts/benchmark_comparator.py`. Catch-up ASSUMED 100%, pref modeled as simple.)

**Breakeven read.** At a 7-year hold, net-to-LP needs about **8.9% to clear the low end** of the illiquidity hurdle and about **10.9% for the top end**. Under this fee stack that requires roughly **12.6–14.9% gross**. That range is the number to check against the GP's model and the downside sensitivity they provided.

**Treasury floor.** At this snapshot the 10yr Treasury (5.18%) out-yields VNQ's trailing 10yr (4.92%), so the Treasury is the tighter floor (`05`). The base case is about 586bps over the 10yr. The bear case is only about 144bps over a risk-free bond, which doesn't pay for a 7-year lock-up.

**Category context** (`01`). Multifamily value-add targets 14–18% net, but realized results cluster at 12–15% net blended. Value-added funds show a 12.2-point interquartile spread (Preqin via CAIS, `05`). The sponsor's realized exits are the best evidence of which quartile this GP lands in.

---

## 3. Where LP Returns Come From

**Can't be decomposed from what was disclosed (🔴).** No IRR split, leverage or distribution schedule is given. What can be said:

- **No cap-compression bet.** A flat exit cap means the underwriting doesn't assume the market pays a richer multiple at exit (`EQUITY-06` cleared). Terminal-value growth must come from NOI growth, which is an operating story, not a financing one. 🟢 / 🟡
- **Exit share still unknown.** Value-add deals often realize much of their return at sale, because the NOI lift is capitalized then. Whether more than 60% of LP IRR comes from the sale (`GEN-08`) can't be tested without the GP's split. → `Q-DS-01`. 🔴
- **Leverage share unknown.** The unlevered institutional baseline (NCREIF NPI) is 5.00% trailing four quarters, almost entirely income. Residential returned 5.3% in 2025 (`05`). If the base-case net is about 11%, roughly 6 points come from leverage plus value-add execution. Without LTV or an unlevered return, the split between leverage and operations is unmeasured (`GEN-07` not testable). → `Q-DS-02`. 🟡
- **Refinance dependence.** Nothing in the summary suggests the plan needs a refinance (fixed-rate debt runs past exit), but this isn't confirmed (`EQUITY-07`). → `Q-EXIT-02`. 🟡

---

## 4. Fee Stack Summary

| Fee | Disclosed | `02` typical range | Read |
|---|---|---|---|
| Acquisition | 1% (basis not stated) | 1–2% of equity, or 0.5–1.5% of purchase price | In range on either basis. On purchase price it's mid-range; on equity, low end. |
| Asset management | 1.5% annual (basis not stated) | 1–2% of equity raised, annual | In range. Equity raised vs invested capital affects drag modestly. |
| Disposition | 1% (presumably of sale price) | 0.5–1% of sale price | Top of range. Confirm no double-charge with the brokerage commission (`02`). |
| Promote | 20% over 8% pref | 15–30% over 6–10% pref | In range. Pref is cumulative **and compounding**, more LP-favorable than the usual simple pref. |
| Catch-up | **Not stated** | 50% / 80% / 100% | Gap. Moves promote drag by about 75bps/yr (below). |
| Loan placement / refinance | **Not stated** | 0.5–1.5% of loan | Debt-financed deal, so ask whether charged. |
| Admin / IR / K-1 | **Not stated** | 0.1–0.5% of equity or $1–3k/LP | Usually present in equity syndications. Absence means rolled in elsewhere or not disclosed. |
| Affiliate property / construction management | **Not stated** | — | → `Q-FEE-02` |

**Gross-to-net drag: ≈396bps/yr** (base case: 15% gross ASSUMED, 7-yr hold ASSUMED, 100% catch-up ASSUMED, admin 0). That splits into 150bps recurring, 29bps one-time and 217bps promote.

- With **no catch-up**, drag falls to about **320bps/yr** (promote 141bps).
- On a **5-year hold**, drag rises to about **431bps/yr**, because one-time fees and promote are spread over fewer years.
- The calculator models a *simple* pref. The disclosed *compounding* pref sets a slightly higher bar before promote, so the promote figure is a modest overstatement (🟡).

The disclosed fees are at or below market norms. Total drag is in line with the `02` worked example (which carries a 2% acquisition fee and 0.3% admin). The residual unknowns are catch-up, admin, loan placement and affiliate fees. Each one is an ASSUMED or zero input above and a §6 gap.

---

## 5. Red Flags

**None fired, RED or YELLOW.** Every flag below was checked against what was disclosed.

**Cleared by disclosed terms (🟢):**
- `GEN-01` Zero GP co-invest: cleared. 10% cash, pari-passu.
- `EQUITY-01` / `EQUITY-02` Deal-by-deal waterfall without clawback: cleared. Whole-of-fund with a *secured* clawback. 🟡 note: for a single-asset syndication, whole-of-fund and deal-by-deal largely converge. The clawback is the operative protection, if promote is paid on interim distributions.
- `EQUITY-04` Low pref: cleared. 8%.
- `EQUITY-05` Non-cumulative or simple pref: cleared. Cumulative and compounding.
- `EQUITY-06` Exit cap below going-in: cleared. Flat.
- `GEN-09` Debt maturity inside the hold: cleared. Matures 2 years after planned exit.
- `GEN-10` Rate-cap expiry: not applicable. Fixed-rate debt.
- `GEN-12` / `GEN-15` Short trailing financials or missing financials: cleared. Full T-12 and rent roll provided.
- `GEN-13` No downside case: cleared. Downside sensitivity provided. Confirm it stresses the three swing assumptions (`Q-DS-03`).
- `GEN-14` / `GEN-05` Unrealized or GP-level track record: cleared on structure. Five realized exits, net-to-LP. The figures still need verifying (§7).
- `GEN-16` No fee or waterfall disclosure: cleared at headline level. Residual gaps (catch-up, admin, placement) in §4 and §6.

**Not testable from this summary. Probe, don't fire (🔴 would require assumption):**
- `GEN-08` Exit-dependent IRR: no return decomposition. → `Q-DS-01`
- `GEN-07` Financing story: no leverage or unlevered return. → `Q-DS-02`
- `EQUITY-07` Refi-dependent plan: not indicated, not confirmed. → `Q-EXIT-02`
- `EQUITY-03` 100% catch-up: catch-up rate not stated. → `Q-FEE-03`
- `GEN-06` Affiliate fee stacking: affiliates not identified. → `Q-FEE-02`
- `GEN-11` Distribution timing / J-curve: no schedule disclosed. No IRR is quoted either, so there's no headline for it to hide behind yet. Becomes live once a return is quoted. → `Q-DIST-01`
- `GEN-18` Rent growth in a slowing or oversupplied submarket: geography and rent-growth assumption not stated. → `Q-MKT-01`
- `GEN-02` Regulatory action or litigation: sponsor not named. → `Q-GP-03`
- `GEN-04` AUM growth without team scale-up: unknown. → `Q-GP-04`

No clusters. The financing-story family (`GEN-07` + `GEN-08` + `EQUITY-06`) has its one testable member cleared.

---

## 6. Missing Disclosures

Measured against the `01` multifamily value-add essential disclosures and the `02` equity-syndication fee inventory. These are residual gaps, not a substantial absence. The `01` essentials (rent roll, T-12, exit cap with sensitivity, debt maturity, realized exits) are all present.

**Return story**
- Projected net-to-LP IRR, equity multiple and cash-on-cash
- Hold period (years to the planned exit)
- Distribution schedule and when capital starts returning (`GEN-11`)
- IRR split between cash flow and exit (`GEN-08`)
- Rent-growth assumption and submarket supply data (`GEN-18`)

**Debt** (`01`: "debt structure and maturity, refi assumptions")
- LTV / leverage, interest rate, amortization, DSCR
- Prepayment terms (yield maintenance / defeasance) and loan assumability. This is material because the planned exit falls 2 years before maturity.
- Refi assumptions, if any (`EQUITY-07`)

**Fees and waterfall** (`02`)
- Catch-up rate and any split tiers above 80/20
- Basis for the acquisition fee (equity vs purchase price) and asset-management fee (equity raised vs invested)
- Admin / IR / K-1 fee
- Loan placement fee
- GP-affiliated service providers and their fees (`GEN-06`)
- Whether promote is paid on interim distributions (sets how much the clawback matters)

**Sponsor and deal identity**
- Sponsor name, geography, raise size, minimum, purchase price, going-in cap rate
- The five exits' actual net-to-LP IRRs, and whether they were **multifamily** exits (`01` asks for prior multifamily exits specifically)

---

## 7. GP Alignment

- **Co-invest.** 10% of equity in **cash, pari-passu**. This is the strong form of alignment: same terms, real dollars (🟢 stated). Confirm the dollar amount and that it isn't funded by fee deferral (`Q-GP-01`).
- **Track record.** Five **fully realized** exits with **net-to-LP** IRRs is the right form of record (`GEN-05`, `GEN-14` cleared on structure). The figures themselves weren't shared, so performance is **unverified** (🔴). Five exits is a modest sample in a strategy with a 12-point interquartile spread (`05`). Check whether the exits were multifamily, which vintages they span (in particular whether any exited through 2022–24), and whether any losers were included or left out.
- **Waterfall alignment.** Whole-of-fund, secured clawback, cumulative compounding 8% pref, 20% promote. These are LP-favorable on every disclosed axis. The catch-up rate is the one waterfall lever not disclosed.
- **Affiliate fees.** Not disclosed either way. Unknown, not cleared.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Why here | Bad-answer signal |
|---|---|---|---|
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | No return decomposition. `GEN-08` untested. | Can't or won't decompose the IRR; "real estate always appreciates." |
| `Q-DS-02` | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | No leverage disclosed. `GEN-07` untested. | Only a levered IRR exists; "leverage is just how the deal works." |
| `Q-DS-03` | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | A downside sensitivity was provided. Confirm it stresses exit-cap *expansion*, not only flat. | The "downside" is still a comfortable gain; exit cap never moves above going-in. |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | No schedule or hold disclosed (`GEN-11`). | "We'll distribute when the deal supports it" with no milestones. |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Stated debt term: 2 years past exit. Confirm the exact dates and ask what happens if the sale slips. | Maturity is "around" the exit; no plan if the hold extends past maturity. |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-12 and rent roll are in hand. **Complete debt terms** (LTV, rate, amortization, prepayment, assumability) are not. | Debt terms withheld until commitment; prepayment terms described only as "standard." |
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | Stated exit cap is flat, so this is a confirmation. Ask for the IRR at going-in plus 50–100bps. | No sensitivity above going-in; IRR breaks at modest expansion. |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Fixed-rate debt runs past exit, but refi dependence isn't confirmed. Also ask about the prepayment cost if the asset sells before maturity. | A mid-hold cash-out refi is quietly baked into the return; no figure for yield-maintenance cost at exit. |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Stated: whole-of-fund, secured clawback. Confirm how the clawback is secured (escrow vs guarantee) and the catch-up rate. | Can't explain the catch-up; "secured" turns out to be an unsecured personal guarantee. |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Stated: 8% cumulative, compounding. Confirm in the PPM language. | PPM language says simple, or compounding only on unpaid balances after a set date. |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | Affiliates not disclosed (`GEN-06`). | "All arm's-length" without naming providers. |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | Fee bases, catch-up, admin and loan placement not stated. | "Standard market fees" (the phrase this summary itself uses) in place of a written schedule. |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | Stated: 10% cash, pari-passu. Confirm the dollar amount and source. | Co-invest funded by deferred acquisition fee rather than new cash. |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Five realized net-to-LP IRRs stated but not shared. Ask for each deal, its asset class and vintage, and any deals not included. | Only the five best exits shown; other deals "still performing"; project-level IRRs mixed in. |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Sponsor not named. Always asked (`GEN-02`). | "Nothing material"; a search finds something undisclosed. |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Value-add return rests on NOI growth (flat exit cap). Geography not given (`GEN-18`). | Metro headline growth in place of submarket supply data. |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | Multi-year lock-up, hold undisclosed. | "A secondary market may develop." |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | A history of extensions forcing LPs to file late. |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement.** Confirm pref compounding language, catch-up rate, whole-of-fund mechanics, clawback security (escrow vs guarantee), and whether promote is paid on interim distributions.
- [ ] **Track record verification.** Deal-by-deal net-to-LP IRRs for the five exits, cross-checked against K-1s or LP distribution statements from a prior investor. Confirm asset class and vintage.
- [ ] **Background / regulatory check.** SEC / FINRA / state actions and litigation search on the sponsor and principals.
- [ ] **Loan documents / lender term sheet.** LTV, rate, amortization, DSCR covenants, prepayment (yield maintenance / defeasance), assumability, extension options.
- [ ] **T-12 and rent roll reconciliation.** Tie T-12 NOI to the pro forma's year-one NOI, and the rent roll to stated occupancy and in-place rents.
- [ ] **Downside sensitivity review.** Confirm it stresses exit-cap expansion, flat rents and the hold extending, and that LP capital survives it.
- [ ] **Market comps.** Submarket rent and sale comps, supply pipeline, and the basis for the going-in cap.
- [ ] **Appraisal / third-party valuation**, if commissioned for the acquisition loan.
- [ ] **Affiliate disclosure.** Property manager and construction manager identity and fee rates vs market.

---

## 10. Verdict

**Pursue.**

*Screening output only, not investment advice.*

**Reasoning.** On every structural term disclosed, this deal sits at or better than market for the LP:
- cash, pari-passu co-invest
- whole-of-fund waterfall with a secured clawback
- cumulative *compounding* 8% pref under a 20% promote
- fees at or below `02` norms
- no exit-cap compression
- fixed-rate debt that outlasts the hold
- full T-12, rent roll and downside case
- a realized net-to-LP track record

Nothing fires on the red-flag library. The `01` essential disclosures for multifamily value-add are present, so this gets a merits verdict, not an "as presented" one. The gaps are the return figures and the debt and fee details listed in §6. They are diligence items, not grounds to pass.

**Biggest swing factor: whether the projected net-to-LP return clears the lock-up.** Under the disclosed fee stack, a 7-year hold needs roughly **12.6–14.9% gross** (≈8.9–10.9% net) to clear the 400–600bps illiquidity hurdle over VNQ. A 10% gross outcome (≈6.6% net) is only about 144bps over today's 10yr Treasury. Second swing: the prepayment cost of selling 2 years before a fixed-rate maturity, which can cut exit proceeds if the loan isn't assumable.

**Who it suits.** An LP who can hold capital for the full term plus a slip (hold undisclosed; `01` norm 5–7 years), wants a sponsor-aligned value-add multifamily exposure, and accepts single-asset concentration.

**What would have to be true:**
- The GP's base case shows a net-to-LP IRR at or above about 11% at a 7-year hold.
- The downside sensitivity keeps LP capital intact with exit-cap expansion.
- The five realized exits are multifamily, net-to-LP figures hold up against LP statements, and the record includes any losers.
- The loan is assumable or its prepayment cost is modeled in the exit.
- The catch-up and affiliate fees, once disclosed, don't erode the LP-favorable structure.
