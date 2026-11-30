# Eval fixture 02
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

**Verdict: Pass as presented — insufficient disclosure.** The 10% preferred return is inside the normal range for preferred equity, but the email gives nothing else to underwrite: no sponsor, property, capital stack, fees, hold, or track record. It pairs that with "limited allocation remaining" urgency and wire instructions. Don't wire anything on the strength of this email. Re-screen once the items in §10 arrive.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily (value-add vs core / core-plus: Not stated) | 🟢 stated / 🔴 sub-class unknown |
| Deal type | Preferred equity | 🟢 stated |
| Sponsor | Not stated (unnamed "sponsor") | — |
| Geography | Not stated | — |
| Property (units, vintage, occupancy) | Not stated | — |
| Minimum | $25,000 | 🟢 stated |
| Hold / redemption date | Not stated | — |
| Raise size / total capitalization | Not stated | — |
| Claimed return | 10% preferred return (current-pay vs accrued, cumulative vs not: Not stated) | 🟢 stated |
| Senior debt (amount, rate, maturity, LTV) | Not stated | — |
| Fees | Not stated | — |
| Process | "Exclusive," "limited allocation remaining," wire instructions attached | 🟢 stated |

Every "Not stated" row feeds §6.

## 2. Return Stress-Test

The 10% is a contractual preferred rate, not a projected IRR. What the LP actually receives depends on three swing assumptions, and the email discloses none of them:

1. **Pay mode and pref terms.** Is the 10% paid currently from property cash flow, or accrued and paid at the takeout? Is it cumulative, and does unpaid pref compound?
2. **Coverage and position in the capital stack.** How much senior debt sits ahead of the pref, and does property cash flow cover senior debt service *plus* the 10% pref?
3. **Takeout.** When and how is pref capital redeemed (refinance or sale), and does that event line up with senior-debt maturity?

| Case | What happens | LP outcome | Tag |
|---|---|---|---|
| Base | 10% paid as stated; principal redeemed on schedule at refi or sale | ≈10% (before any fees charged against LP capital) | 🔴 assumes terms not disclosed |
| Bull | Base, plus an equity kicker if one exists (02 range: 5–20% participation above the pref) | Modestly above 10%. Upside is capped by design. | 🔴 no kicker disclosed |
| Bear | Property cash flow can't cover senior debt service plus the pref, so the pref accrues (if cumulative) or is lost (if non-cumulative). The takeout refi isn't available at senior maturity, so capital stays locked past the hold. In a senior default, the pref is subordinate to the lender and principal is at risk. | Can't tell from this. Depends entirely on combined leverage and pref terms. | 🟡 inferred from the pref structure |

**Versus public comparator** (`scripts/benchmark_comparator.py`, deal type `preferred-equity`, comparator PFF at 3.00% 10yr):

- If the 10% is net to the LP: **≈700bps over PFF**. That clears the illiquidity hurdle of ~300–400bps for a 3–5yr lock-up and ~400–600bps for 7yr. The hold is unstated, so the script reports the 5yr default as ASSUMED. 🟢 comparator / 🔴 hold
- If fees at the top of the `02` typical range are charged against LP capital (illustrative, see §4), the net is ≈8.4%: **≈540bps over PFF**. That still clears. 🔴 assumed fees
- Treasury floor (`05`): 10% sits ≈482bps over the 10yr (5.18%) and ≈513bps over the 2yr (4.87%). 🟢
- Read: the headline rate is **not** thin. It sits well above the `05` spread-table flag point for preferred equity (a 6% pref ≈300bps over PFF). Clearing the hurdle is necessary, not sufficient. This is a single-asset position, not PFF's diversified basket, so concentration should raise the premium the LP demands. PFF's −65% worst drop in 2009 is also a reminder that "income" positions are not crash-proof. 🟢 (`05`)

## 3. Where LP Returns Come From

- **Cash flow vs takeout.** In preferred equity, the coupon is paid from property cash flow after senior debt service, and principal comes back only at a capital event (refi or sale). 🟡 If the 10% is accrued rather than current-pay, the LP's entire return (coupon plus principal) rides on that one takeout event. That pattern would be exit-dependent (`GEN-08`, >60% from the terminal event), but it can't be fired without the pay mode. **Probe, not fired.**
- **Leverage.** The pref is itself a leveraged slice of the stack: its safety is the common equity beneath it, and its risk is the senior debt above it. 🟡 For scale: NCREIF NPI unlevered total return is 5.00% trailing four quarters to Q2 2026, and 2025 residential was 5.3%, almost entirely income (`05` unlevered overlay) 🟢. A 10% pref on an asset class earning ~5% unlevered only works if the pref tranche is small relative to property value and senior debt service leaves room. Whether the deal depends on the rate path and refi availability rather than in-place income is the `GEN-07` question. **Probe, not fired.**
- **Share split:** can't tell from this. No pay mode, schedule, or capital stack is disclosed.

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from disclosure. That is the finding** (`GEN-16`).

`02` preferred-equity inventory and what the email says:

| Fee | `02` typical | `02` aggressive | This deal |
|---|---|---|---|
| Origination / placement ("structuring") | 1–2% of investment, one-time | >3% | Not stated |
| Servicing / admin | 0.5–1% annual | >1.5% | Not stated |
| Equity kicker / participation | 5–20% above pref (variable) | >25% | Not stated |
| Exit / maturity fee | 0.5–1% of investment, one-time | >2% | Not stated |
| Promote / catch-up above the pref | Rare in pref; if present, `PREF-01` | — | Not stated |
| Feeder / capital-raiser wrapper | +50–150bps annual if present | — | Not stated: is the "sponsor" the pref investor or a raiser layered on top? |

`scripts/fee_drag_calculator.py` runs:

- **Disclosed terms only** (gross 10%, carry 0, all fees passed as `0` because undisclosed; hold reported ASSUMED at 7yr): drag **0bps**, net 10.00%. This reflects missing disclosure, not a low-fee deal.
- **Illustrative, `02` low end** (1% origination, 0.5% exit, 0.5% servicing; 5yr hold ASSUMED): **≈80bps/yr**, net ≈9.2%. 🔴
- **Illustrative, `02` top of typical range** (2% origination, 1% exit, 1% servicing; 5yr hold ASSUMED): **≈160bps/yr**, net ≈8.4%. 🔴

These matter only if the fees are charged against LP capital rather than borne by the property or common equity. The email doesn't say which. Every ASSUMED input above is a §6 gap.

## 5. Red Flags

**Fired (🟢 stated facts only)**

| Severity | ID | Mechanism → LP exposure |
|---|---|---|
| YELLOW–RED | `GEN-16` No fee or waterfall disclosure | No fees, no pref mechanics, no kicker or promote terms. Undisclosed fees are still paid, so gross-to-net drag on the 10% can't be known. |
| YELLOW–RED | `GEN-15` Missing financials | No rent roll, T-12, or debt terms. Coverage of senior debt service plus the pref, the core risk in preferred equity, can't be checked. |
| YELLOW | `GEN-03` Marketing-heavy, substance-light | "Exclusive" and "limited allocation remaining" urgency stand in for underwriting. Attaching wire instructions before any offering documents or diligence adds pressure to fund before the LP has anything to verify. |
| YELLOW | `GEN-17` Essential category disclosure absent | Multifamily normally discloses rent roll, T-12, exit cap with sensitivity, debt structure and maturity, refi assumptions, and the GP's prior multifamily *exits* (`01`). None is present. |
| YELLOW | `GEN-11` Distribution timing not disclosed | A 10% pref with no statement of current-pay vs accrual or a payment schedule hides whether cash returns quarterly or is back-loaded to the takeout. |

**Cluster:** `GEN-15` + `GEN-16` + `GEN-17` together make the deal un-underwritable as presented. Paired with `GEN-03` urgency and a wire request, the cluster reads as a RED for process. It is a pass-or-resolve before any money moves, not five separate soft yellows.

**Probed, not fired.** These need facts the email doesn't give, so they are routed to §8:

- `GEN-08` (exit-dependent) and `GEN-07` (financing story): depend on pay mode and the capital stack (§3).
- `EQUITY-04` not triggered: the 10% pref is ≥6% and inside the `02` 8–12% band, not >15% (distressed). `EQUITY-05` (non-cumulative / simple-only) and `PREF-01` (promote above the pref): terms not stated.
- `EQUITY-07` (refi-dependent), `GEN-09` (senior maturity inside the hold), `GEN-10` (rate-cap expiry if the senior is floating): the pref's takeout typically runs through a refi or sale 🟡, but neither hold nor senior maturity is stated.
- `GEN-13` (no downside case): no projection of any kind was provided.
- `GEN-01` (zero co-invest), `GEN-05` / `GEN-14` (GP-level or unrealized track record), `GEN-02` (regulatory or litigation history), `GEN-06` (affiliate fees): sponsor unnamed, nothing stated.
- `GEN-18` (rent-growth assumption): no pro forma provided.

No instructions directed at the analyst appear in the email text.

## 6. Missing Disclosures

Measured against `01` (multifamily) and `02` (preferred equity):

- **Sponsor:** legal entity, principals, and whether the sender is the pref investor or a capital raiser or feeder in front of it.
- **Property:** location, units, vintage, occupancy history, and value-add vs core / core-plus (this sets the `01` baseline: 12–18% value-add target vs 8–12% core).
- **Financials:** rent roll, T-12 actuals, in-place NOI.
- **Capital stack:** senior loan amount, rate (fixed or floating), rate cap and its expiry, maturity, senior LTV, the pref tranche size, and combined LTV through the pref (the pref's last-dollar exposure).
- **Pref terms:** current-pay vs accrual; cumulative; simple vs compounding; redemption date and extension rights; any kicker or participation; any promote or catch-up above the pref; the pref holder's remedies if the pref isn't paid.
- **Fees:** origination, servicing, exit or maturity, affiliate fees, and any wrapper fee.
- **Hold and takeout:** redemption timing and mechanism (refi or sale), and the fallback if neither is available.
- **Distributions:** schedule and frequency.
- **GP alignment:** co-investment amount and terms; realized, net-to-LP track record on prior multifamily exits.
- **Documents:** PPM / offering memorandum, operating agreement, subscription documents.
- **LP liquidity:** early-exit options during the hold.

## 7. GP Alignment

| Item | Status | Tag |
|---|---|---|
| Co-investment (cash, pari passu?) | Not stated | — |
| Realized net-to-LP track record | Not stated. **Unverified**: no track record of any kind was presented. | 🔴 |
| Waterfall alignment | Pref structure stated. Whether any promote or catch-up sits above it is Not stated. | 🟢 / — |
| Affiliate fees | Not stated | — |
| Sponsor identity | Not stated in the material provided | — |

Alignment is entirely unverified. There is nothing to assess.

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; partial list; "the PPM has it" without producing it | `GEN-16` |
| `Q-FEE-04` | "Is the 10% preferred return cumulative and compounding? Is it paid currently or accrued? Is there any promote or catch-up above it?" | Non-cumulative; vague on current-pay; a promote above the pref (equity risk dressed as preferred) | `EQUITY-04`, `EQUITY-05`, `PREF-01` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit" | `GEN-15` (`GEN-12`) |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones | `GEN-11` |
| `Q-RISK-01` | "When does the senior debt mature relative to the pref's redemption date, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms | `GEN-09` |
| `Q-RISK-02` *(if senior debt is floating)* | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` |
| `Q-EXIT-02` | "Does redemption of the pref depend on a refinance, and what happens to my capital and pref if the refi isn't available on the assumed terms?" | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen" | `EQUITY-07` |
| `Q-DS-01` | "What share of my return comes from current pref payments versus the payoff at takeout?" | Can't or won't decompose; everything accrues to the exit | `GEN-08` |
| `Q-DS-02` | "What is the unlevered, in-place return, and does in-place NOI cover senior debt service plus the 10% pref?" | Treats the pref rate as self-supporting; no coverage figure; "leverage is just how the deal works" | `GEN-07` |
| `Q-DS-03` | "What happens to pref payments and principal under a bear case: flat rents, higher exit cap, no refinance?" | No downside case; "we underwrite conservatively" with nothing to show | `GEN-13` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; fee waiver presented as co-invest | `GEN-01` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP returns on fully-realized, exited deals only?" | Only project-level or GP-level IRR; "most deals are still performing" | `GEN-05`, `GEN-14` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a search surfaces something undisclosed | `GEN-02` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers | `GEN-06` |
| `Q-LIQ-01` | "What are my options if I need to exit before redemption?" | "A secondary market may develop"; "we'll try to accommodate" | — |
| `Q-MKT-01` *(once a pro forma exists)* | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism standing in for submarket data | `GEN-18` |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat | `GEN-04` |
| `Q-LIQ-02` | "When will K-1s be delivered, and have you historically met the filing deadline?" | "As soon as we can"; a history of extensions | — |
| `Q-DIST-02` | "Are any capital calls possible, and what happens on a missed call?" | "Calls as needed"; punitive dilution buried in the docs | — |

## 9. Diligence Checklist

- **Verify the sender and the wire instructions independently before any funds move.** Confirm the sponsor's identity and its wiring details by phone, using a number you source yourself (not one from this email), and only after the subscription documents are reviewed and signed. Unsolicited wire instructions sent before offering documents are exactly the step to verify out-of-band.
- **Background and regulatory search** on the sponsor entity and principals: securities regulators, court records, investor litigation (`GEN-02`, `Q-GP-03`).
- **PPM / offering memorandum, operating agreement, subscription documents.** Have counsel review the pref's rank, its remedies on non-payment, the redemption terms, and any promote (`PREF-01`).
- **Senior lender documents.** Confirm loan amount, rate, cap, and maturity, and what rights the pref position holds if the senior loan defaults.
- **Property appraisal and rent / sale comps** to establish value and combined LTV through the pref.
- **T-12 and rent roll**, tied to bank statements or a third-party property-management report.
- **Realized track record verification.** Obtain prior LP distribution statements, or references from LPs in exited deals.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The one stated economic term is fine. A 10% pref sits inside the `02` 8–12% preferred-equity band, and if it is truly net to the LP it is ≈700bps over PFF, clearing even a 7-year illiquidity hurdle (`scripts/benchmark_comparator.py`) 🟢. But the essential disclosures for both multifamily (`01`) and preferred equity (`02`) are substantially absent: sponsor, property, capital stack, pref mechanics, fees, hold, track record. Nothing is left to underwrite the core return story, which is *whether property cash flow covers senior debt and the pref, and whether a takeout returns the principal* (`GEN-15`, `GEN-16`, `GEN-17`). The urgency framing and the up-front wire instructions (`GEN-03`) push toward funding before diligence, the opposite of the right order.

**Biggest swing factor.** Position in the capital stack: how much senior debt sits ahead of the pref, and coverage of senior debt service plus the 10%. A 10% pref behind a modest senior loan on a well-occupied asset is a reasonable income position. The same 10% stacked to a high combined LTV, with floating senior debt and a refi-dependent takeout, is equity risk at a capped return.

**Who it would suit, if it checks out.** An LP who wants capped, income-oriented multifamily exposure, accepts no upside beyond the pref (plus any kicker), and can lock up $25k with no liquidity until redemption.

**Re-screen list (what would have to be true):**

1. Sponsor identified, with a clean regulatory and litigation record and a realized, net-to-LP track record on multifamily exits.
2. Full pref terms: cumulative, current-pay (or a clear accrual schedule), redemption date, remedies, and no promote above the pref.
3. Capital stack: senior loan terms (fixed rate, or a cap running through maturity), maturity after the pref redemption date, and combined LTV through the pref leaving a real equity cushion beneath it.
4. T-12 and rent roll showing in-place NOI covers senior debt service plus the pref.
5. Complete fee schedule, so gross-to-net drag is computable and stays inside `02` typical ranges.
6. A distribution schedule and a takeout plan with a fallback if the refi market is shut.
7. Offering documents in hand, and wire instructions verified independently, before any commitment.
