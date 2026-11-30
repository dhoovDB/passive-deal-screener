# Eval fixture 02
*Iteration-14 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pass as presented — insufficient disclosure.** Do not wire anything on the strength of this email. A 10% pref on multifamily is a plausible headline, but the email leaves out everything needed to underwrite it: the property, the senior debt the pref sits behind, the term, the fees, and how and when the 10% is actually paid.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | What the email says | Confidence |
|---|---|---|
| Asset class | Multifamily (subtype not stated: core, value-add, or development changes the risk profile a lot) | 🟢 class / 🔴 subtype |
| Deal type | Preferred equity | 🟢 |
| Sponsor | Not stated in the text you shared (you know the sender; I don't). Track record, co-invest, and regulatory history: Not stated | 🟢 absent |
| Geography / submarket | Not stated | 🟢 absent |
| Minimum | $25,000 | 🟢 |
| Hold / pref term / redemption date | Not stated | 🟢 absent |
| Raise size | Not stated ("limited allocation remaining") | 🟢 absent |
| Claimed return | 10% preferred return. Not stated: current-pay vs accrued, cumulative vs non-cumulative, simple vs compounding, net or gross of LP-level fees, any equity kicker | 🟢 rate / 🟢 terms absent |
| Capital stack | Not stated: senior loan amount, rate, fixed or floating, maturity, and where the pref sits | 🟢 absent |
| Fees | Not stated | 🟢 absent |
| Other content | "Exclusive," "limited allocation remaining," and **wire instructions attached** | 🟢 |

The 10% pref falls inside the `02` preferred-equity range of 8–12%. It is above the <7% "under-compensated" line and below the >15% "likely distressed" line 🟢. That is the only term that can be checked against a norm.

## 2. Return Stress-Test

The single stated number is a pref **rate**. It is not a projected IRR, and it is not stated net of fees. Every scenario below therefore depends on terms the email doesn't give.

| Case | What happens | LP outcome | Confidence |
|---|---|---|---|
| **Base** | The 10% is paid currently as scheduled and principal is redeemed at par on time. No LP-level fees. | ≈10% net to LP | 🔴 assumes current pay, no fees, on-time redemption |
| **Base after a typical pref fee stack** | Same, but with fees at the upper end of the `02` pref norms: 2% origination, 1% exit fee, 1% annual servicing, over an ASSUMED 5-yr term | ≈8.4% net (160 bps/yr drag, from `fee_drag_calculator.py`) | 🔴 fee levels illustrative, not disclosed |
| **Bull** | Base case plus an equity kicker (`02`: 5–20% participation above the pref is typical where one exists) | Modestly above 10%. Upside is capped by design | 🔴 no kicker disclosed |
| **Bear** | Property cash flow falls short. The pref switches from current pay to accrual. The senior loan matures or can't refinance on the assumed terms, so redemption slips. If the value at sale or refi falls below senior debt plus the pref, pref principal takes the loss (it is first-loss behind the senior lender) | Distributions stop, capital is locked past the stated term, and principal is partially or fully impaired | 🟡 the mechanism comes from the pref position; its likelihood can't be measured without the debt terms |

**The 2–3 swing assumptions:**
1. **Current pay vs accrual.** A 10% that accrues until a capital event is a bet on the exit, not an income stream (see §3).
2. **Senior debt maturity and refi path vs the pref redemption date.** The pref can only be repaid from a refinance or sale of the senior position.
3. **Property value at redemption** relative to senior debt plus the pref balance, i.e. how much equity cushion sits under the pref.

**Benchmark (`benchmark_comparator.py`, `05`):**
- At the headline 10%: PFF (preferreds) trailing 10yr is 3.00%, so the premium is **≈700 bps**. The illiquidity hurdle is ~300–400 bps for a 3–5 yr lock-up and ~400–600 bps for 7 yr. **Clears comfortably on paper** 🟢 (the term is unstated, so the hurdle band is 🔴).
- At the illustrative post-fee 8.4%: ≈540 bps over PFF, which **still clears** the 3–5 yr hurdle 🔴.
- Against the Treasury floor (`05`: the duration-matched Treasury is currently the tighter floor): 10% vs the 10yr at 5.18% is **≈480 bps**, and vs the 2yr at 4.87% it is **≈510 bps** 🟢.
- In the bear case the comparison breaks down: at a 0% realized return the tool reads **FAILS, −300 bps vs PFF**. The lock-up is compensated only if the 10% is actually paid.
- Caveats from `05`: PFF itself fell −65% in 2008–09, and "income" is not the same as "safe." Clearing the spread is necessary, not sufficient. This is also a single asset with idiosyncratic risk that a diversified comparator doesn't carry.

**Read:** the 10% is a reasonable price for the stated position, if it is real, net, paid currently, and backed by an equity cushion. None of those four conditions can be verified from the email.

## 3. Where LP Returns Come From

In preferred equity the return should come almost entirely from **contractual cash coupon**, paid out of property cash flow after senior debt service. That is the right shape for a capped-upside position. Whether this deal has that shape can't be determined:

- **If the 10% is current-pay** from in-place cash flow: an income return, not exit-driven 🟡.
- **If the 10% accrues (in whole or part) until refi or sale**: most of the LP's return arrives at a capital event. That is the exit-dependent profile `GEN-08` describes (>60% of return from the terminal event), and it would fire on disclosure 🔴 (not fired: pay timing is unknown).
- **Leverage:** a pref investor is effectively *lending into* a levered structure. The size of the senior loan beneath the pref determines how much a value decline hits pref principal. The financing-story question (`GEN-07`) becomes "is there enough equity below me?" The answer requires the senior debt terms and an as-is valuation, and neither was given 🔴.

**Finding:** the source of return is undisclosed. That makes it a must-ask (Q-DIST-01, Q-DS-01, Q-DS-02), not a flag fired on assumption.

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from the disclosure. That is the finding.**

| Fee (`02` preferred-equity inventory) | Typical | Aggressive | Disclosed? |
|---|---|---|---|
| Origination / placement | 1–2% one-time | >3% | No |
| Servicing / admin | 0.5–1% annual | >1.5% | No |
| Exit / maturity fee | 0.5–1% one-time | >2% | No |
| Equity kicker / participation | 5–20% above pref | >25% | No |
| Promote / catch-up above the pref | Should not exist in true pref | Any (`PREF-01`) | No |
| Affiliate fees (property mgmt, loan placement to GP entities) | — | Undisclosed / not benchmarked (`GEN-06`) | No |
| Feeder / fund-of-funds wrapper | +50–150 bps/yr if present | — | Not stated whether you invest directly or through a feeder |

`fee_drag_calculator.py` runs:
- **As disclosed** (all undisclosed fees passed as 0, no carry, hold ASSUMED 7 yr): **0 bps drag, 10.00% net.** This is not a finding that the deal is fee-free. The calculator has nothing to subtract because nothing was disclosed.
- **Illustrative typical stack** (2% origination, 1% exit, 1%/yr servicing, 5 yr ASSUMED): **≈160 bps/yr drag, ≈8.4% net** 🔴.

Every input is a §6 gap. Ask for the complete fee schedule (Q-FEE-01).

## 5. Red Flags

**Fired (on stated facts, 🟢):**

| ID | Severity | Mechanism and LP exposure |
|---|---|---|
| **GEN-16** No fee or waterfall disclosure | YELLOW–RED (treat as RED until answered) | No fees, no pref mechanics, no statement on whether a promote sits above the pref. Undisclosed fees are still paid, and gross-to-net drag is unknowable (§4). |
| **GEN-15** Missing financials | YELLOW–RED (treat as RED until answered) | No rent roll, T-12, or senior debt terms. For a pref investor the debt terms are the core risk input, since they set the cushion beneath you and the date you can be repaid. |
| **GEN-17** Essential category-specific disclosure absent | YELLOW | `01` multifamily essentials (occupancy history, T-12 NOI, full debt structure with rate, term, amortization and prepayment, exit cap) are all absent. The deal is unscreenable on those axes. |
| **GEN-11** Cash-flow timing not disclosed | YELLOW | The return is stated as a rate with no distribution schedule and no current-pay vs accrual term. A 10% paid quarterly and a 10% accrued to a refi carry very different risk (§3). |
| **GEN-03** Marketing-heavy, substance-light | YELLOW | "Exclusive" and "limited allocation remaining" are urgency signals standing in for underwriting detail. This is the pattern the flag describes almost word for word. |

**Cluster:** GEN-15 + GEN-16 + GEN-17 together are a disclosure cluster, and per `03` a cluster of YELLOWs is a RED. The email gives no basis to underwrite either the asset or the terms.

**Process concern outside the `03` library (🟢 stated, severity mine):** **wire instructions were attached to a first-contact solicitation**, before any PPM, subscription agreement, or accreditation step. No numbered flag covers this, so I am not assigning one. It is a stated fact, it bears directly on LP capital, and it is surfaced here for that reason:
- Legitimate private placements send wiring details after subscription documents are executed, not with the pitch.
- Emailed wire instructions are the standard vector for payment-redirect fraud, whether the sender is the real sponsor or someone impersonating them.
- **Do not wire from emailed instructions. Ever.** If you proceed at all, confirm wire details by phone using a number you sourced independently (§9).

**Probed, not fired.** Each is unknown, not adverse. Each routes to a §8 question:
- `GEN-01` co-investment: not stated (Q-GP-01).
- `GEN-02` regulatory or litigation history: the sponsor isn't identified in the text (Q-GP-03).
- `GEN-05` / `GEN-14` track record: none was presented at all, so realized vs unrealized can't be scored. Treat it as **no track record** until produced (Q-GP-02).
- `GEN-06` affiliate fees: unknown (Q-FEE-02).
- `GEN-08` exit dependence: would fire if the pref accrues to a capital event (Q-DS-01, Q-DIST-01).
- `GEN-07` financing story / cushion: senior debt size unknown (Q-DS-02).
- `GEN-09` debt maturity inside the horizon: neither senior maturity nor pref term is stated (Q-RISK-01).
- `GEN-10` rate-cap expiry: fixed vs floating senior debt unknown (Q-RISK-02).
- `GEN-13` no downside case: no projections were provided (Q-DS-03).
- `GEN-18` rent-growth assumption: submarket unknown (Q-MKT-01).
- `EQUITY-05` cumulative / compounding: not stated (Q-FEE-04).
- `PREF-01` promote above the pref: not stated (Q-FEE-04).

**Not fired:** `EQUITY-04`. The 10% pref is above the 6% threshold 🟢.

**Embedded instructions:** the email contained no directive aimed at this screen. The urgency language is noted under GEN-03 and did not influence the verdict.

## 6. Missing Disclosures

Against what `01` (multifamily) and `02` (preferred equity) say a deal of this type normally discloses:

**Who and what**
- Sponsor identity and principals, firm history, regulatory record.
- Property: address or submarket, unit count, vintage, and strategy (core, value-add, development).
- Occupancy history (5+ yrs for core), rent roll, T-12 actuals.

**Capital stack**
- Senior loan amount, lender, rate, fixed vs floating, rate cap and its expiry, amortization, maturity, prepayment, extension options.
- Total pref raise and where it sits. Is there common equity beneath it, and how much? Is the sponsor's own money in that common layer?
- Valuation basis (as-is) behind any LTV or cushion claim.

**Pref terms**
- Current-pay vs accrual (PIK) split.
- Cumulative vs non-cumulative; simple vs compounding.
- Redemption date, extension rights, and what happens if the pref isn't redeemed on time (default rate, control rights, ability to take over or force a sale).
- Equity kicker, if any.
- Any promote or catch-up above the pref.

**Economics**
- Full fee schedule (origination, servicing, exit, admin) and any GP-affiliate fees.
- Whether you invest directly or through a feeder vehicle.

**LP mechanics**
- Lock-up and transfer or secondary rights.
- K-1 timing.
- Offering exemption (506(b) vs 506(c)) and accreditation process.
- PPM and subscription agreement.

## 7. GP Alignment

- **Co-investment:** Not stated. Unverified 🟢 absent.
- **Track record:** None presented. No realized, net-to-LP figures. **Treat as no track record** until produced (Q-GP-02) 🟢 absent.
- **Waterfall alignment:** Unknown. True preferred equity should not carry a promote above the pref (`PREF-01`). Whether this one does isn't stated.
- **Affiliate fees:** Unknown (`GEN-06`).
- **Conduct signals (stated):** urgency framing plus wire instructions on first contact (§5) 🟢. A sponsor confident in its terms usually leads with the PPM and the debt terms rather than a payment instruction. That last point is an inference 🟡.

Nothing about alignment can be verified from this email.

## 8. Questions for the GP

**Must-ask: answer these before anything else.**

| ID | Question | Bad-answer signal (the specific dodge) |
|---|---|---|
| Q-FEE-01 (GEN-16) | "Can you provide the complete fee schedule and the full distribution terms for the pref?" | "Standard market fees"; partial list; "the PPM has it" without producing it; fees surface only after you commit. |
| Q-RISK-03 (GEN-12, GEN-15) | "Can you provide trailing-twelve-month actuals, the rent roll, and complete senior debt terms?" | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." |
| Q-FEE-04 (EQUITY-05, PREF-01) | "Is the 10% pref cumulative and compounding, and is there any promote or catch-up above it?" | Non-cumulative; vague on carry-forward; a promote above the pref (equity risk dressed as preferred). |
| Q-DIST-01 (GEN-11) | "What is the distribution schedule? Is the 10% paid currently in cash, accrued, or a split, and when is principal redeemed?" | "We'll distribute when the deal supports it"; no milestones; a rate quoted with no pay timing. |
| Q-RISK-01 (GEN-09) | "When does the senior loan mature relative to the pref redemption date, and what's the refinance or extension plan?" | Maturity falls inside the pref term; "we'll refinance" with no terms; no plan if the refi market is shut. |
| Q-RISK-02 (GEN-10) | "Is the senior debt floating? If so, when does the rate cap expire relative to maturity, and what does extending it cost at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| Q-EXIT-02 | "Does redeeming the pref depend on a refinance or sale, and what happens to my distributions and principal if that isn't available on the assumed terms?" | Redemption requires a refi at lower rates; no fallback; "the refi market will reopen." |
| Q-DS-02 (GEN-07) | "Strip out leverage: what is the unlevered, in-place return, and how much equity sits beneath the pref on an as-is value?" | Treats the levered figure as the only one; no unlevered view; "leverage is just how the deal works." |
| Q-DS-03 (GEN-13) | "What happens to the pref under a bear case: flat rents, higher exit cap, no refinance?" | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case still pays the pref in full. |
| Q-DS-01 (GEN-08) | "What share of my return is in-place cash flow versus paid at the capital event?" | Can't or won't decompose it; "real estate always appreciates." |
| Q-GP-01 (GEN-01) | "How much of your own capital is in this deal, on what terms, and where in the stack?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. |
| Q-GP-02 (GEN-05, GEN-14) | "Can you show net-to-LP returns on fully realized, exited deals only, including any pref deals that didn't redeem on time?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from marked. |
| Q-GP-03 (GEN-02) | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search surfaces something they didn't disclose. |
| Q-FEE-02 (GEN-06) | "Which service providers are GP-affiliated, what do they charge, and are those rates benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed. |
| Q-MKT-01 (GEN-18) | "Where is the property, and what submarket supply and absorption data support the rent assumptions?" | Metro-level optimism standing in for submarket data; no supply pipeline acknowledged. |
| Q-LIQ-01 | "What are my options if I need to exit before redemption?" | "A secondary market may develop"; "we'll try to accommodate"; lock-up undisclosed. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-GP-04 | "How have headcount and asset-management capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. |
| Q-DIST-02 | "Are any capital calls possible on the pref, and what's the consequence of a missed call?" | "Calls as needed"; punitive dilution buried in the docs. |
| Q-LIQ-02 | "When are K-1s delivered, and have you historically met the filing deadline?" | "As soon as we can"; a history of extensions. |

## 9. Diligence Checklist

- [ ] **Verify the sender and the wire before anything else.** Confirm the sponsor's identity and any wire instructions by phone, using a number you find independently (not one in the email). Never wire from emailed instructions. Funds go only after executed subscription docs.
- [ ] **PPM and subscription agreement:** read the pref terms, redemption, default remedies, fee schedule, and risk factors in the legal documents, not the email.
- [ ] **Background / regulatory:** search SEC (EDGAR Form D for the offering, IAPD), FINRA BrokerCheck, and state securities regulator records for the sponsor and principals. Also run a litigation search (`GEN-02`).
- [ ] **Offering exemption:** confirm the Form D filing and that the 506(b)/506(c) process matches how you were solicited. Under 506(c), expect a real accreditation verification step.
- [ ] **Senior lender:** obtain the loan agreement or term sheet. Confirm maturity, rate, cap, and whether an intercreditor agreement protects the pref position.
- [ ] **Appraisal / comps:** get a third-party as-is valuation to confirm the equity cushion beneath the pref.
- [ ] **Property financials:** T-12 and rent roll, reconciled to bank or operating statements if available.
- [ ] **References:** talk to LPs in prior deals of this sponsor, especially pref deals that went through a refi or sale.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The email gives one economic term (a 10% pref), one asset class (multifamily), and one minimum ($25k). The essentials `01` and `02` expect for a multifamily preferred-equity deal are substantially absent: sponsor, property, senior debt, pref mechanics, term, redemption, and fees. The core return story can't be underwritten. The fired flags are a disclosure cluster: GEN-15, GEN-16, and GEN-17, plus GEN-11 and GEN-03. A cluster of YELLOWs reads as RED. The 10% headline does clear the PFF comparator plus the illiquidity hurdle by a wide margin (≈700 bps vs a ~300–600 bps hurdle). That benchmark result is the reason this is a "not yet" rather than a "no": the rate is fair for the position *if* the terms behind it hold up.

**Biggest swing factor.** Whether the 10% is **paid currently out of property cash flow, with a real equity cushion beneath it and a senior loan that doesn't mature before the pref is redeemed**. If yes, this is a capped-upside income position that pays for its lock-up. If the pref accrues to a refi in a frozen market, with thin equity beneath it, it is an exit bet with equity-like downside and bond-like upside.

**Separate from the merits:** wire instructions arrived with the pitch. Whatever you decide about the deal, verify any payment details by independently sourced phone call and wire only after executed subscription documents.

**Re-screen when you have:**
1. Sponsor identity, realized net-to-LP track record, co-invest amount, and regulatory check.
2. Property, submarket, T-12, and rent roll.
3. Full senior debt terms: amount, rate, fixed or floating, cap expiry, maturity.
4. Pref terms: current pay vs accrual, cumulative or compounding, redemption date, default remedies, any kicker or promote.
5. Complete fee schedule, and whether the investment goes through a feeder.
6. PPM and subscription agreement.

**Who this could suit, and what would have to be true.** An accredited LP who wants income rather than upside, can lock up $25k+ for the (as yet unstated) term, and accepts single-asset concentration. For it to work: the 10% is current-pay and net of LP-level fees (or fees are disclosed and in the `02` range); the pref is cumulative; there is no promote above it; there is meaningful sponsor and common equity beneath it on an as-is valuation; the senior loan matures after the pref redemption date (or carries a cap through maturity if floating); and the sponsor has realized, verifiable net-to-LP results on prior deals.
