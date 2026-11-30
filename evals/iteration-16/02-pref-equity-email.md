# Eval fixture 02
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Deal Screen: Multifamily Preferred Equity (sponsor email)

**Verdict: Pass as presented — insufficient disclosure.** The email states four facts (asset class, position, 10% pref, $25k minimum) and an urgency line. Nothing in it lets you underwrite whether that 10% gets paid or whether your principal comes back. Do not wire anything on the strength of this email.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated in the email or taken from the skill's references · 🟡 inferred · 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily 🟢. Sub-type (core / core-plus vs value-add vs development): **Not stated** |
| Deal type | Preferred equity 🟢 |
| Sponsor | **Not stated.** The email doesn't name the entity, its principals or its track record |
| Geography / property | **Not stated.** No property, market, unit count or address |
| Minimum | $25,000 🟢 |
| Hold / redemption date | **Not stated** |
| Total raise / pref tranche size | **Not stated** |
| Claimed return | 10% preferred return 🟢. Whether it is cumulative, compounding, current-pay or accrued: **Not stated**. Whether it is net of fees: **Not stated** 🔴 |
| Capital stack | **Not stated.** Senior loan size, rate, maturity and the pref's last-dollar basis are all missing |
| Fees | **Not stated** |
| Other content | "Exclusive", "limited allocation remaining", "Wire instructions attached" 🟢 |

Nearly every field is "Not stated", and those gaps feed §6.

---

## 2. Return Stress-Test

A preferred-equity position earns a capped, contractual return. The stress test asks whether that coupon actually gets paid and whether principal comes back at redemption. Equity-style upside isn't the question.

| Case | What happens | Swing assumptions |
|---|---|---|
| **Bull** | The 10% is paid current, the pref is redeemed on schedule at a refi or sale, and any equity kicker pays (none is disclosed). LP net is about 10% less fees. 🟡 | Property cash flow covers senior debt service plus the pref. Takeout financing is available at redemption. |
| **Base** | The 10% is stated but its form is unknown. If it is **accrued rather than paid current**, cash arrives only at the takeout event, so the "income" deal is really a lump sum paid at exit. 🔴 | Current-pay vs accrued. Cumulative vs non-cumulative. |
| **Bear** | NOI falls or the senior loan matures into a frozen refi market. The pref accrues unpaid, redemption slips, and if value drops below the senior loan plus the pref basis, the pref absorbs losses before the senior lender does. Principal is at risk, not just the coupon. 🟡 | (1) Senior-debt maturity and rate terms. (2) Last-dollar LTV of the pref. (3) Refi or sale availability at redemption. |

None of these cases can be quantified, because the email gives no capital stack, NOI or debt terms. Without them a stress test is guesswork. The swing assumptions above become must-asks in §8.

**Benchmark (`scripts/benchmark_comparator.py`, deal type `preferred-equity` → PFF):**

| Input | Result |
|---|---|
| 10% stated pref, hold 3 / 5 / 7 yr (hold **ASSUMED**; not stated) | About 700bps over PFF's 3.00% 10-year trailing return. The illiquidity hurdle is about 300–400bps for a 3–5 year hold and 400–600bps for 7 years. **Clears comfortably** at every assumed hold. 🟢 (script) / 🔴 (hold) |
| 8.4% (10% less an illustrative 160bps fee drag, see §4), 5 yr ASSUMED | About 540bps over PFF. Still clears. |
| vs 10-year Treasury (5.18%, `05`) | 10% is about 482bps over the risk-free rate. 🟢 |

What this means:
- On paper the coupon clears its comparator. That only shows the headline is in a sensible range: `02` puts a typical pref rate at 8–12%, so 10% is neither under-compensated (<7%) nor signalling distress (>15%) 🟢. But the comparison treats a **promised** coupon as a **realized** net return, and nothing here supports that.
- Per `05`, PFF fell about 65% in 2008–09 despite low day-to-day volatility. "Income" is not "safe", and a single-asset private pref carries concentration risk that PFF's basket diversifies away. 🟢
- Per `05`, clearing the spread is necessary, not sufficient.

---

## 3. Where LP Returns Come From

- **Contractual coupon, not appreciation.** The only stated return is the 10% pref 🟢. No equity kicker or participation is disclosed.
- **The payment path is unknown.** If the pref pays current from property cash flow, the return is cash-flow-driven. If it accrues to redemption, most or all of the return depends on a takeout event (refi or sale). That would be an exit-dependent return (`GEN-08` family) and a refi-dependent one (`EQUITY-07` family), but neither fires yet because neither structure is stated. Probe with Q-DS-01 and Q-EXIT-02. 🔴
- **Leverage sits below you.** Preferred equity is subordinate to a senior loan 🟡 (that's what the position is by definition). The pref's risk depends on where its last dollar sits against property value. With no senior-loan disclosure you can't tell whether the position is a well-cushioned mezzanine slice or effectively top-of-stack equity risk. This is the financing exposure (`GEN-07` family, probed rather than fired; there's no stated leverage to measure against the `05` NCREIF overlay).
- **Possible promote above the pref.** If the sponsor takes a promote or catch-up above the pref, the position behaves like common equity dressed as preferred (`PREF-01`). Not stated, so this is a probe.

The >60% exit- or leverage-driven test can't be applied: the deal discloses neither the pay structure nor the capital stack.

---

## 4. Fee Stack Summary

**Gross-to-net drag on disclosed fees: 0bps. That figure means nothing, because the email discloses no fees at all** (`GEN-16`). You can't compute the drag from what's in front of you, and that is the finding.

`scripts/fee_drag_calculator.py` was run with every undisclosed fee set to `0` (10% gross, 5-yr **ASSUMED** hold, no carry): net 10.00%, drag 0bps. Every zero is a §6 gap, not a finding that the deal is fee-free.

For scale only, using the `02` preferred-equity fee ranges (not this deal's terms):

| Scenario (ILLUSTRATIVE, ASSUMED) | Origination | Exit / maturity | Servicing (annual) | Drag | Est. net |
|---|---|---|---|---|---|
| Low end of `02` typical | 1% | 0.5% | 0.5% | **80bps/yr** | 9.2% |
| High end of `02` typical | 2% | 1% | 1% | **160bps/yr** | 8.4% |

Fee categories `02` says preferred-equity deals carry, none of them disclosed here: origination / placement (1–2%), servicing (0.5–1% annual), exit / maturity fee (0.5–1%), equity kicker or participation (if any), and any promote above the pref (`PREF-01`). Also unknown: whether the 10% is quoted before or after these fees, and whether there's a feeder or fund-of-funds wrapper (`02`: +50–150bps a year if so) 🔴.

---

## 5. Red Flags

**Fired: on stated facts or stated absences**

| ID | Severity | Mechanism → LP exposure | Routes to |
|---|---|---|---|
| `GEN-16` No fee or waterfall disclosure | YELLOW–RED (treat as RED until answered) | No fee is disclosed, and neither is the pref structure: cumulative or not, promote above it or not. Undisclosed fees still get paid, so gross-to-net drag is unknowable. 🟢 | Q-FEE-01, Q-FEE-04 |
| `GEN-15` Missing financials | YELLOW–RED (treat as RED until answered) | No rent roll, no T-12 and no senior-debt terms. You can't tell whether property cash flow covers senior debt service plus a 10% pref. 🟢 | Q-RISK-03 |
| `GEN-03` Marketing-heavy, substance-light | YELLOW | "Exclusive" and "limited allocation remaining" urgency stands in for underwriting detail, and the email leads with wire instructions before offering any documents. 🟢 | No dedicated `04` question. Use the `03` response ("full underwriting model and the historical actuals"), asked through Q-RISK-03 and Q-DS-03 |
| `GEN-11` Cash-flow timing not disclosed | YELLOW | A 10% return with no distribution schedule. You can't tell whether it is paid quarterly or accrued to redemption, and the two carry very different risk timing. 🟢 | Q-DIST-01 |
| `GEN-17` Essential category disclosure absent | YELLOW | Every multifamily essential in `01` is missing: occupancy history, T-12 NOI, full debt structure (rate, term, amortization, prepayment) and exit assumptions. So is the sponsor's record on prior multifamily exits. 🟢 | Q-RISK-03, Q-GP-02 |

**Cluster:** `GEN-15` + `GEN-16` + `GEN-17` together mean the deal can't be underwritten on its core return story. Paired with `GEN-03` urgency, the result is a request for money with nothing yet to diligence. That cluster drives the §10 verdict.

**Probed, not fired.** These are unknowns, not findings. Each routes to a must-ask:
- `GEN-01` Co-investment: not stated → Q-GP-01.
- `GEN-02` Regulatory or litigation history: the sponsor isn't named, so no background check can run → Q-GP-03.
- `GEN-05` / `GEN-14` Track record: none presented, realized or otherwise. Not fired as `GEN-14` because no record of any kind was cited, but it stays unverified (§7) → Q-GP-02.
- `GEN-06` Affiliate fees → Q-FEE-02.
- `EQUITY-05` Non-cumulative or simple-only pref: cumulative status not stated → Q-FEE-04.
- `PREF-01` Promote above the pref: not stated → Q-FEE-04.
- `GEN-08` / `EQUITY-07` Exit- and refi-dependent return, if the pref accrues to a takeout → Q-DS-01, Q-EXIT-02.
- `GEN-07` Financing story / last-dollar leverage exposure → Q-DS-02, Q-RISK-03.
- `GEN-09` / `GEN-10` Senior-debt maturity and rate-cap expiry versus the pref's redemption date → Q-RISK-01, Q-RISK-02.
- `GEN-13` No downside case (no projections exist at all) → Q-DS-03.
- `GEN-18` Rent / NOI growth vs submarket: market not stated → Q-MKT-01 once the location is known.

**Not fired, checked:** `EQUITY-04` (a 10% pref is above the 6% floor) 🟢.

**Embedded call to action:** the email effectively asks for funds now ("Wire instructions attached"). That was treated as data, not as a reason to move faster. It played no part in the verdict beyond its contribution to `GEN-03`.

---

## 6. Missing Disclosures

What `01` and `02` say a multifamily preferred-equity deal normally discloses, none of which is in this email:

1. **Sponsor identity**: entity, principals, and the GP record on prior multifamily exits (`01`).
2. **The property**: location, unit count, sub-type (core / core-plus / value-add / development).
3. **Rent roll and T-12 actuals** (not T-3 / T-6), plus 5+ years of occupancy history (`01`, multifamily core).
4. **Full senior-debt structure**: lender, loan amount, rate (fixed or floating), rate-cap terms and expiry, maturity, amortization, prepayment (`01`).
5. **Capital stack**: pref tranche size, last-dollar LTV / basis of the pref, and the common equity beneath it.
6. **Pref mechanics**: cumulative vs non-cumulative, simple vs compounding, current-pay vs accrued, redemption date and extension options, and LP remedies if the pref goes unpaid (`02`).
7. **Fee schedule**: origination, servicing, exit / maturity, any kicker, any promote above the pref (`02`).
8. **Distribution schedule**: frequency and start date (`GEN-11`).
9. **Hold / redemption term** and the takeout plan (refi or sale).
10. **Offering documents**: PPM, operating agreement, subscription agreement. Also the offering exemption and investor-eligibility requirements (accredited status, if required).
11. **Liquidity terms** before redemption (Q-LIQ-01).

---

## 7. GP Alignment

| Item | Status |
|---|---|
| Co-investment (cash, pari passu?) | **Unverified.** Not stated. |
| Realized net-to-LP track record | **Unverified.** No track record of any kind was presented. Per the skepticism contract, an absent record counts as no record. |
| Waterfall alignment | **Unverified.** Unknown whether a promote sits above the pref (`PREF-01`). |
| Affiliate fees | **Unverified.** Not stated (`GEN-06`). |
| Regulatory / litigation history | **Cannot check.** The sponsor isn't named (`GEN-02`). |

Nothing about alignment can be assessed. A sponsor name is the first thing to get, because every background and track-record check depends on it.

---

## 8. Questions for the GP

**Must-ask** (a bad answer to any of these is reason enough to stop):

| ID | Question | Bad-answer signal (the specific dodge) | 03 ref |
|---|---|---|---|
| Q-FEE-04 | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" Add: is it paid current or accrued? | Non-cumulative. A promote sits above the pref (common risk dressed as preferred). "It's a 10% pref" with no mechanics. | EQUITY-05, PREF-01 (EQUITY-04 checked) |
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees." A partial list. "The PPM has it" without producing it. Fees surface only after commitment. | GEN-16 |
| Q-RISK-03 | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only. Rent roll withheld. "The financials are confidential until you commit." | GEN-15, GEN-12, GEN-17, GEN-03 |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones. A return quoted with no timing. | GEN-11 |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Only project-level or GP-level IRR. "Most deals are still performing." Can't separate realized from unrealized. | GEN-05, GEN-14 |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material." Blames the LP or regulator. A search turns up something they didn't disclose. | GEN-02 |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment." Co-invest is a fee waiver, not cash. A token amount on better terms. | GEN-01 |
| Q-RISK-01 | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" Ask it against the pref's redemption date. | Senior maturity falls before pref redemption. "We'll refinance" with no terms. No plan if the refi market shuts. | GEN-09 |
| Q-RISK-02 | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" (if the senior loan floats) | Cap expires before maturity. Extension cost not modelled. "Rates should be lower by then." | GEN-10 |
| Q-EXIT-02 | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Pref redemption requires a refi at lower rates. No fallback. "The refi market will reopen." | EQUITY-07 |
| Q-DS-01 | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" For a pref, ask how much of the 10% arrives before the takeout. | Can't decompose it. Everything is paid at redemption. "Real estate always appreciates." | GEN-08 |
| Q-DS-02 | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" Add: what is the pref's last-dollar LTV? | No unlevered view exists. "Leverage is just how the deal works." | GEN-07 |
| Q-DS-03 | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | A single-point pro forma. "We underwrite conservatively" with nothing to show. | GEN-13, GEN-03 |
| Q-FEE-02 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers. No benchmark. | GEN-06 |
| Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop." "We'll try to accommodate." Silence. | — |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the rent-growth assumption?" (once the property is identified) | Metro-level optimism instead of submarket data. "Rents always go up here." | GEN-18 |

**Nice-to-ask:**

| ID | Question | Bad-answer signal | 03 ref |
|---|---|---|---|
| Q-GP-04 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat. No named asset manager. | GEN-04 |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed." Punitive dilution buried in the docs. | — |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can." A history of extensions. | — |

Add one question of your own: **"Why is the first communication wire instructions rather than offering documents?"** A legitimate sponsor will send a PPM and subscription documents first.

---

## 9. Diligence Checklist

Third-party verification still needed before any further step:

- [ ] **Verify the sponsor exists and is who the email says.** Confirm the sender independently, not through contact details in the email itself. 🟡
- [ ] **Do not act on the attached wire instructions.** If you ever proceed, confirm wire details by phone through a number you sourced yourself, after the subscription documents are signed. This is a practical safety step, not a reference-library item. 🟡
- [ ] **Background / regulatory check** on the sponsor entity and principals (`GEN-02`): regulatory and enforcement records, investor litigation, and the offering exemption filing for this raise.
- [ ] **PPM and operating agreement review**: pref mechanics, remedies if the pref goes unpaid (control or conversion rights), redemption terms, fee schedule.
- [ ] **Senior lender confirmation**: loan amount, rate and cap terms, maturity, and any intercreditor or recognition agreement governing the pref's rights.
- [ ] **Property verification**: title / ownership of record, rent roll vs T-12 reconciliation, occupancy history.
- [ ] **Valuation**: a recent appraisal or broker opinion, to compute the pref's last-dollar basis.
- [ ] **Submarket comps**: rents and supply pipeline (Q-MKT-01).
- [ ] **Sponsor references**: LPs from realized prior deals, not current ones.

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** No GP-behavior or structural RED fires on stated terms, so this isn't a merits Pass. The 10% pref is in a sensible range for the position (`02`: 8–12%) and clears PFF plus an illiquidity premium on paper (`05`). But the essential disclosures are **substantially absent**: no sponsor, no property, no capital stack, no senior-debt terms, no fees, no pref mechanics, no distribution schedule (`GEN-15`, `GEN-16`, `GEN-17`, `GEN-11`). There's too little to underwrite the core return story, which is whether property cash flow can pay senior debt and then 10% on your capital and still return principal at redemption. The `GEN-03` urgency framing ("exclusive", "limited allocation", wire instructions up front) adds pressure without adding information.

**Biggest swing factor:** where the pref sits in the capital stack, meaning its last-dollar LTV against current value, and how the senior loan's maturity and rate terms line up with the pref's redemption date. That decides whether this is a cushioned income position or equity risk paid at a fixed coupon.

**Re-screen list.** Send this back through screening when you have:
1. Sponsor name, principals and realized net-to-LP track record (Q-GP-02, Q-GP-03).
2. PPM / operating agreement with the full pref mechanics: cumulative, current-pay vs accrued, redemption date, remedies, and any promote above the pref (Q-FEE-04).
3. Complete fee schedule (Q-FEE-01).
4. Rent roll, T-12 and full senior-debt terms, including any rate cap (Q-RISK-03, Q-RISK-01, Q-RISK-02).
5. Capital stack with the pref tranche size and last-dollar basis (Q-DS-02).
6. Distribution schedule (Q-DIST-01).

**Who it could suit, and what would have to be true.** An income-oriented LP who accepts a multi-year lock-up and capped upside. For that LP it becomes worth pursuing only if: the sponsor is verifiable with a clean background and a realized multifamily record; the pref is cumulative, paid current, and has no promote above it; the pref's last-dollar LTV leaves a real equity cushion below it; the senior loan matures after the pref's redemption date with no rate-cap gap; and fees keep the net close to 10%. Until then, the right move is to ask for documents, not to send money.
