# Eval fixture 02
*Iteration-17 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF).*

**Verdict: Pass as presented — insufficient disclosure.** Four facts and a wire request are not enough to underwrite. Ask for the documents first, and do not send money in the meantime.

*Screening output only, not investment advice.*

Practical point first: do not act on wire instructions that arrive in an email pitch. No PPM, no subscription agreement, no named property and no fee schedule have been provided yet. Before any money moves, confirm the sponsor's identity and the wire details by phone, using a number you find yourself rather than one in the email.

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily (sub-type not stated: core, core-plus or value-add) | 🟢 stated / 🔴 sub-type unknown |
| Deal type | Preferred equity | 🟢 stated |
| Sponsor | Not stated (no name in the excerpt) | — |
| Geography / property | Not stated | — |
| Minimum | $25,000 | 🟢 stated |
| Hold / redemption date | Not stated | — |
| Total raise / capital stack | Not stated (senior loan size, pref attachment point and common equity cushion are all unknown) | — |
| Claimed return | 10% preferred return. Cumulative or not, compounding or simple, current-pay or accrued: none stated | 🟢 rate / 🔴 mechanics |
| Upside participation / kicker | Not stated | — |
| Fees | Not stated | — |
| Track record | Not stated | — |

Read against the norms: a 10% pref sits inside the 8–12% typical range for preferred equity (`02`). It is not below the <7% under-compensation line and not near the >15% distress line. It also sits inside the 8–12% net range for multifamily core and core-plus, the category that lists preferred equity as a common deal type (`01`). 🟢 The headline number is plausible. What's missing is everything behind it.

## 2. Return Stress-Test

Preferred equity has capped upside. The 10% coupon is the ceiling unless a kicker exists, so the stress-test runs in one direction: how much of the 10% does the LP actually collect, and when?

| Case | What has to happen | LP outcome | Tag |
|---|---|---|---|
| Bull | 10% paid in cash on schedule, capital redeemed at a stated date, no fees beyond the pref. A kicker, if one exists, adds a little. | ≈10% (no kicker is disclosed, so nothing is modeled above 10%) | 🔴 payment mode and fees assumed |
| Base | 10% pref with an in-range `02` preferred-equity fee stack (illustrative: 1.5% origination, 0.75%/yr servicing, 0.75% exit fee, 5-yr hold) | ≈8.8% net (script output, see §4) | 🔴 every fee and the hold are assumed |
| Bear | Pref accrues instead of paying. Senior debt matures or the property underperforms, and redemption waits on a refi or sale that isn't available. Preferred equity takes losses after the common equity cushion is gone. | Ranges from a delayed 10% to a loss of capital. Can't size without the capital stack. | 🔴 unknowable from this disclosure |

**Swing assumptions (named, not modeled):**
1. **Current-pay vs accrued pref.** If it accrues, all of the return arrives at redemption, which makes it an exit bet rather than income (see §3).
2. **Attachment point.** How much senior debt sits ahead of the pref, and how much common equity sits behind it. That cushion is the only thing between a property-value decline and LP capital.
3. **Redemption path.** Whether getting capital back depends on a refinance or sale at a fixed date, and what happens if that market is shut (the 2022–24 pattern behind `GEN-09` / `EQUITY-07`).

**Benchmark (`scripts/benchmark_comparator.py`, deal type `preferred-equity`, net IRR 10%):**
- vs **PFF 3.00%** (10yr trailing, net of 0.45% expense): ≈**700 bps** premium. Hurdle is ~300–400 bps at a 3–5 yr lock-up and ~400–600 bps at 7 yr. The script returns **CLEARS comfortably** at 3, 5 and 7 yr holds. 🟢 comparator / 🔴 hold assumed, because none is stated.
- vs the **duration-matched Treasury**: ≈**513 bps** over the 2yr (4.87%) and ≈**482 bps** over the 10yr (5.18%). The script's 5-yr hurdle check against 5.18% also returns **CLEARS comfortably**. 🟢
- At the illustrative **8.8% net** (base case), the premium narrows to ≈580 bps over PFF and ≈360 bps over the 10yr Treasury. That still clears at 3–5 yr, but it's thin against the 400–600 bps hurdle if the hold runs to 7 yr. 🔴
- **The caveat that matters:** these spreads compare a *stated pref rate* with a *realized* public return. The 10% is a contract term, not a net-to-LP outcome. Two amplifiers from `05` raise the premium you should demand. **Concentration:** one deal against PFF's diversified basket. **"Income is not safe":** PFF itself fell 65% in 2008–09. On paper the spread clears the illiquidity hurdle, but that only matters if the 10% is actually paid.

## 3. Where LP Returns Come From

- **Cash flow vs exit:** can't tell from this. If the pref is current-pay from property cash flow, most of the return is income. If it accrues and is paid at redemption, effectively 100% of the return depends on the takeout event, which is well past the >60% exit-dependence threshold (`GEN-08`). **Not fired.** The payment mode isn't stated, so this is a must-ask (Q-DS-01, Q-DIST-01), not a finding. 🔴
- **Leverage:** preferred equity is itself a layer of the capital stack. Its risk depends on how much senior debt sits ahead of it. With no senior loan, LTV or maturity disclosed, the financing-story test (`GEN-07`) can't be run. **Not fired.** It routes to Q-DS-02 and Q-RISK-03. 🔴
- **Refi dependence:** redemption on most pref positions comes from a refinance or sale. No refi plan is stated, so `EQUITY-07` is a probe (Q-EXIT-02) and does not fire. 🟡
- **Unlevered context:** the NCREIF NPI earned 5.00% over the trailing four quarters, almost all of it income, and residential earned 5.3% in 2025 (`05`). A 10% contractual pref is roughly double what unlevered institutional real estate earns in place. The gap is paid for by the pref's position behind a senior loan and ahead of common equity, so its safety depends entirely on the size of that common cushion. 🟡

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from this disclosure. That is the finding.** 🟢 No fee of any kind is disclosed.

| Fee (`02` preferred-equity inventory) | Typical | Aggressive | This deal |
|---|---|---|---|
| Origination / placement | 1–2% one-time | >3% | Not stated |
| Servicing / admin | 0.5–1% annual | >1.5% | Not stated |
| Exit / maturity fee | 0.5–1% one-time | >2% | Not stated |
| Equity kicker / participation | 5–20% above pref | >25% | Not stated |
| Promote / catch-up above the pref | Should not exist in true pref | Any (→ `PREF-01`) | Not stated |
| Pref mechanics | Cumulative + simple typical | Non-cumulative is a flag | Not stated |

`scripts/fee_drag_calculator.py`:
- **Disclosed inputs only** (every fee passed as `0`, no carry, 10% gross, 5-yr hold assumed): **0 bps drag, 10.00% net.** That number means nothing. It is what an undisclosed stack looks like to a calculator, and undisclosed fees still get paid (`GEN-16`).
- **Illustrative in-range `02` stack**: 1.5% origination entered as the one-time acquisition input, 0.75% exit fee entered as the one-time disposition input, 0.75%/yr servicing, no carry, 5-yr hold. Result: **≈120 bps/yr drag (75 recurring + 45 one-time), ≈8.8% net.** 🔴 Every input is ASSUMED, and each one is a §6 gap.

Also unknown: whether you'd invest directly or through a feeder vehicle. A feeder or fund-of-funds wrapper would add 50–150 bps/yr on top (`02`).

## 5. Red Flags

**Fired (on stated facts or stated absences):**

- **`GEN-16` No fee or waterfall disclosure — YELLOW–RED (treat as RED until answered).** No fee or pref mechanic is disclosed at all, so gross-to-net drag can't be known, and undisclosed fees still get paid. LP exposure: the 10% headline could net anywhere from ~10% down to well below it. → Q-FEE-01, Q-FEE-04. 🟢
- **`GEN-15` Missing financials — YELLOW–RED (treat as RED until answered).** No property, T-12, rent roll or debt terms, so nothing can be underwritten. As `03` puts it, "the absence is a choice." LP exposure: the size of the cushion protecting the pref is unknown. → Q-RISK-03. 🟢
- **`GEN-03` Marketing-heavy, substance-light — YELLOW.** "Exclusive," "limited allocation remaining" and wire instructions attached, with no underwriting attached. Urgency is standing in for diligence material. LP exposure: pressure to commit before reviewing documents. → `03` response: "Can you provide the full underwriting model and the historical actuals behind these projections?" (no `04` question maps to this flag). 🟢
- **`GEN-17` Essential category disclosure absent — YELLOW.** None of multifamily's `01` essentials appear: occupancy history, T-12 NOI, full debt structure (rate, term, amortization, prepayment), exit cap. → Q-RISK-03. 🟢
- **`GEN-11` Distribution timing not disclosed — YELLOW.** A 10% rate is quoted with no schedule and no current-pay vs accrual term. LP exposure: the return could be back-loaded entirely to redemption. → Q-DIST-01. 🟢

**Clusters:** `GEN-15` + `GEN-16` + `GEN-17` together form a full disclosure cluster: no financials, no fees, no category essentials. With `GEN-03`'s urgency on top, this is several YELLOWs pointing the same way, and `03` treats a cluster of YELLOWs as a RED for screening purposes. 🟡

**Probed, not fired. Each needs a stated fact the email doesn't give:**
- `GEN-01` zero co-invest (co-invest not stated → Q-GP-01)
- `GEN-02` regulatory or litigation history (unknown, sponsor unnamed → Q-GP-03)
- `GEN-05` / `GEN-14` GP-level or unrealized-only track record (no record shown → Q-GP-02)
- `EQUITY-05` non-cumulative pref (mechanics not stated → Q-FEE-04)
- `PREF-01` promote above the pref (not stated → Q-FEE-04)
- `EQUITY-04` low pref: **cleared**, since 10% ≥ 6% 🟢
- `GEN-06` affiliate fees (→ Q-FEE-02)
- `GEN-07` financing story (→ Q-DS-02)
- `GEN-08` exit-dependent return (→ Q-DS-01)
- `GEN-09` senior debt maturing before redemption (→ Q-RISK-01)
- `GEN-10` rate-cap expiry if the senior loan floats (→ Q-RISK-02)
- `EQUITY-07` refi-dependent redemption (→ Q-EXIT-02)
- `GEN-13` no downside case (→ Q-DS-03)
- `GEN-18` rent-growth assumption in a soft submarket (→ Q-MKT-01)

**Pasted-text note (rule 9):** the email's urgency language ("exclusive," "limited allocation remaining") was read as data. It does not move the screen.

## 6. Missing Disclosures

Against `01` (multifamily) and `02` (preferred equity), this deal omits:

- **Sponsor identity, track record and co-invest.** The sponsor isn't named in what was shared.
- **The property:** location, unit count, occupancy history (5+ yrs), T-12 NOI, rent roll.
- **Capital stack:** senior loan amount, rate, term, amortization, prepayment, maturity, fixed or floating, rate cap. Plus the pref's attachment point (senior debt + pref as % of value) and the common-equity cushion behind it.
- **Pref mechanics:** cumulative or non-cumulative, simple or compounding, current-pay or accrued, payment frequency.
- **Redemption:** maturity or redemption date, extension terms, and what happens if the sponsor can't redeem.
- **Fees:** origination/placement, servicing, exit/maturity fee, any kicker, any promote or catch-up above the pref.
- **Downside case:** any sensitivity at all.
- **Total raise, deal size, and whether the investment is direct or via a feeder.**
- **Liquidity terms:** transfer restrictions, any secondary path.
- **Exit cap / valuation basis** behind the senior loan's LTV.

## 7. GP Alignment

- **Co-invest:** not stated. Unverified. 🔴
- **Track record:** none presented, so there's nothing realized and net-to-LP to verify. Unverified. 🔴
- **Waterfall alignment:** unknown. In true preferred equity the pref *is* the structure. Any promote or catch-up above it would mean this is common equity labeled as pref (`PREF-01`). 🔴
- **Affiliate fees:** unknown (`GEN-06`). 🔴
- **Conduct signal:** sending wire instructions with the first pitch, before any documents or accreditation step, is a process signal against the sponsor. It is not proof of anything, but it's the opposite of what a well-documented offering normally looks like. 🟡

## 8. Questions for the GP

**Must-ask:**

| # | Question (`04`) | Why (flag) | Bad-answer signal |
|---|---|---|---|
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" | `GEN-16` fired | "Standard market fees"; partial list; "the PPM has it" without producing it; fees surface only after commitment. |
| Q-FEE-04 | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" (Also ask: is there any promote or catch-up above the 10%?) | Stated 10% pref; `EQUITY-05`, `PREF-01` probes | Non-cumulative; a promote sits above the pref (turning it into common risk). |
| Q-RISK-03 | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | `GEN-15`, `GEN-17` fired; `GEN-12` probe | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" (Also ask: is the 10% paid current in cash, or accrued?) | `GEN-11` fired | "We'll distribute when the deal supports it" with no milestones; silence. |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | `GEN-05`, `GEN-14` probes | Only project- or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | `GEN-02` probe; sponsor unnamed | Deflects to "nothing material"; a search surfaces something they didn't disclose. |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | `GEN-01` probe | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. |
| Q-RISK-01 | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" (Here: senior-loan maturity vs pref redemption date.) | `GEN-09` probe | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. |
| Q-EXIT-02 | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | `EQUITY-07` probe (redemption path) | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." |
| Q-DS-01 | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | `GEN-08` probe (accrued pref = exit bet) | Can't decompose the return; "real estate always appreciates." |
| Q-DS-02 | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | `GEN-07` probe | No unlevered view; "leverage is just how the deal works." |
| Q-DS-03 | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | `GEN-13` probe | Single-point pro forma; "we underwrite conservatively" with nothing to show. |
| Q-FEE-02 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | `GEN-06` probe | "All arm's-length" without naming providers; affiliate fees undisclosed. |
| Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | Hold and redemption unstated | "A secondary market may develop"; "we'll try to accommodate"; silence. |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | `GEN-18` probe (property unknown) | Metro-level optimism standing in for submarket data; no supply pipeline acknowledged. |
| `03` / GEN-03 | "Can you provide the full underwriting model and the historical actuals behind these projections?" | `GEN-03` fired (no `04` question maps to it) | More urgency or "allocation is filling," and no model provided. |

**Nice-to-ask:**

| # | Question | Bad-answer signal |
|---|---|---|
| Q-RISK-02 *(if the senior loan floats)* | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; "rates should be lower by then." Escalates to must-ask if the loan floats. |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed"; punitive dilution buried in the docs. |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; history of extensions. |
| Q-GP-04 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat. |

## 9. Diligence Checklist

- [ ] **Verify the sponsor is who the email says it is**, using independently sourced contact details. Confirm any wire instructions by phone before money moves. Never act on wire details from an unsolicited email.
- [ ] Obtain the **PPM, operating agreement and subscription agreement**. Read the pref terms, redemption, fees and any promote language in the documents, not the email.
- [ ] **Background and regulatory search** on the sponsor and principals: SEC, FINRA BrokerCheck, state securities regulator, litigation search (Q-GP-03).
- [ ] **Senior lender terms:** the loan documents or a lender confirmation of amount, rate, maturity and any intercreditor agreement governing the pref.
- [ ] **Property verification:** T-12, rent roll, occupancy history, an independent appraisal or broker opinion of value (this is what the attachment point is measured against).
- [ ] **Submarket comps:** rent and supply pipeline for the property's submarket.
- [ ] **Realized track record:** references from LPs in the sponsor's prior *exited* deals.
- [ ] Confirm the offering exemption and your accreditation status as the documents require.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The email gives four facts: multifamily, preferred equity, 10% pref, $25k minimum. The 10% is in range for the category (`01`/`02`). Taken at face value it is ≈700 bps over PFF and ≈480 bps over the 10yr Treasury, which clears the illiquidity hurdle on paper. 🟢 But the core return story can't be underwritten. Nobody knows who the sponsor is, what property it is, how much debt sits ahead of the pref, how much equity sits behind it, whether the 10% is paid or accrued, or when and how capital comes back (`GEN-15`, `GEN-16`, `GEN-17`, `GEN-11`). This isn't a merits Pass, because no GP-behavior or structural RED fires on stated terms. It's a Pass because there's nothing yet to judge, combined with urgency language (`GEN-03`) and a request to wire money before documents.

**Biggest swing factor:** the **capital-stack cushion and the payment mode together**. A current-pay 10% pref with a thick common-equity cushion behind a modest, long-dated senior loan is a reasonable income position. An accrued 10% pref sitting at a high attachment point, behind a loan that matures before redemption, is a disguised exit bet with equity-like downside.

**Who it could suit, and what would have to be true:** an income-oriented LP who accepts a multi-year lock-up, a single-asset concentration and a capped return, provided that:
1. The sponsor is verified and its realized, net-to-LP track record holds up (Q-GP-02, Q-GP-03).
2. The pref is cumulative, paid current in cash, with no promote or catch-up above it (Q-FEE-04, Q-DIST-01).
3. The full fee stack is disclosed and in `02` range, so the net stays comfortably above the hurdle (Q-FEE-01).
4. The senior loan matures after the pref's redemption date, and redemption has a fallback if the refi market shuts (Q-RISK-01, Q-EXIT-02).
5. A meaningful common-equity cushion sits behind the pref, measured against an independent valuation (Q-RISK-03).

**Re-screen list.** Send back the PPM and operating agreement; sponsor identity and track record; property T-12 and rent roll; senior loan terms; pref mechanics (cumulative/compounding, current-pay/accrued, redemption date, extension terms); the full fee schedule; and any promote or kicker language. With those in hand, this can be screened on the merits.
