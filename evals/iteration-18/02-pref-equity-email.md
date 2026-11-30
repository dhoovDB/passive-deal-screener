# Eval fixture 02
*Iteration-18 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

# Deal Screen: "Exclusive preferred-equity opportunity" (multifamily, 10% pref)

**Verdict: Pass as presented — insufficient disclosure.** Worth a reply, not a wire. The 10% pref is in range for preferred equity. The email gives nothing else to underwrite it with: no sponsor name, no property, no capital stack, no fees, no term. Instead it pushes urgency and sends wire instructions.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily. Strategy (core / core-plus / value-add / development) not stated | 🟢 class / 🔴 strategy |
| Deal type | Preferred equity | 🟢 |
| Sponsor | Not stated (the excerpt names no sponsor, principals or track record) | — |
| Geography | Not stated | — |
| Minimum | $25,000 | 🟢 |
| Hold / redemption term | Not stated | — |
| Raise size | Not stated ("limited allocation remaining" is the only reference) | — |
| Claimed return | 10% preferred return. Not stated: net or gross of fees, cumulative or not, current-pay or accrued, any kicker | 🟢 rate / 🔴 mechanics |
| Capital stack | Not stated: senior loan amount, rate, maturity, rate cap, and the common-equity cushion below the pref | — |
| Fees | Not stated | — |

Every "Not stated" above goes to §6.

---

## 2. Return Stress-Test

The only return number is a coupon, so this tests whether the 10% gets paid and whether principal comes back. It is not an IRR stress-test.

**The three swing assumptions:**
1. **Current-pay vs accrued.** If the 10% is paid in cash quarterly, most of the return arrives during the hold. If it accrues to redemption, all of it depends on one exit event (`GEN-11`; `GEN-08` logic). 🔴 unknown.
2. **Redemption / take-out.** Preferred equity gets its principal back when the sponsor refinances or sells. That depends on the senior loan's maturity and the refi market when it matures (`GEN-09`, `GEN-10`). 🔴 unknown.
3. **Cushion below the pref.** Preferred equity sits in the middle of the stack (`02`). How much common equity absorbs losses before the pref is impaired decides the downside. 🔴 unknown.

| Case | What has to happen | LP outcome |
|---|---|---|
| **Bull** | Pref paid current at 10%. Any undisclosed kicker pays out (`02`: 5–20% participation is sometimes present). Redeemed on schedule. | ~10% plus kicker. Upside is capped by design. 🔴 kicker unknown |
| **Base** | Pref paid at 10% from cash flow. Fees at `02` midpoints (🔴 assumed, see §4). Redeemed at par. | ~8.8% net (script, 5-yr assumed hold). 🔴 |
| **Bear** | NOI softens or senior debt reprices, so the pref is suspended and accrues. Senior maturity hits a frozen refi market (the 2022–24 pattern, `03`). Common equity is thin. | Pref accrues unpaid, redemption is delayed, and principal is impaired if the take-out value doesn't clear the senior loan plus the pref. Can't be sized from this disclosure. 🔴 |

**Net-to-LP vs comparator** (`scripts/benchmark_comparator.py`, deal type `preferred-equity`, comparator PFF 3.00% 10yr, 🟢 from `05`):

| Input | Premium over PFF | Illiquidity hurdle | Script read |
|---|---|---|---|
| 10.00% headline, 3-yr hold (🔴 assumed) | 700 bps | ~300–400 bps | Clears comfortably |
| 10.00% headline, 5-yr hold (🔴 assumed) | 700 bps | ~300–400 bps | Clears comfortably |
| 10.00% headline, 7-yr hold (🔴 assumed) | 700 bps | ~400–600 bps | Clears comfortably |
| 8.8% after illustrative fees, 5-yr (🔴 assumed) | ≈580 bps | ~300–400 bps | Clears |

**Read.** On paper the coupon clears the lock-up at any plausible hold. That holds only if the 10% is the net-to-LP figure, is actually paid, and principal comes back. None of that is disclosed. Per `05`, the duration-matched Treasury is currently the tighter floor. Measured that way, 10% is ≈513 bps over the 2yr (4.87%) and ≈482 bps over the 10yr (5.18%). The 8.8% illustrative net is ≈362 bps over the 10yr. Clearing the spread is "necessary, not sufficient" (`05`). PFF also shows that income instruments are not crash-proof: it fell 65% in 2008–09 (🟢 `05`). A single-asset private pref carries concentration risk that PFF's basket diversifies away.

Category check (🟢 `01`, `02`): a 10% pref sits inside the `02` preferred-equity norm of 8–12%. It is not under-compensated (<7%) and not distress-priced (>15%). It also sits inside the `01` multifamily core/core-plus net range of 8–12%. The rate is not the problem.

---

## 3. Where LP Returns Come From

| Source | Share | Tag |
|---|---|---|
| Contractual pref coupon (cash flow) | All of it if current-pay, none of it during the hold if accrued | 🔴 |
| Exit / redemption | 100% of principal return. Also 100% of the coupon if accrued | 🔴 |
| Leverage | Indirect: the pref rides on senior debt it's subordinate to. Neither the loan-to-value through the pref nor the senior debt terms are given | 🔴 |

The >60% exit-dependence test (`GEN-08`) can't be run. If the pref accrues instead of paying current, this becomes an exit-dependent return by construction, so the payment mechanic is a must-ask (§8, `Q-DIST-01`, `Q-DS-01`). Nothing here supports a financing-story finding (`GEN-07`) on stated facts, and none is made. The `05` unlevered overlay (NCREIF NPI ~5.00% trailing, almost all income, 🟢) bears on the sponsor's ability to pay. A 10% coupon on preferred capital has to be covered by property income that, on an unlevered institutional basis, runs about half that. The sponsor's coverage ratio (NOI after senior debt service ÷ pref payment) is therefore the real number, and it isn't given. 🟡 inferred.

---

## 4. Fee Stack Summary

**Total gross-to-net drag: not computable from this disclosure.** That gap is itself the finding (`GEN-16`).

| Fee (`02` preferred-equity inventory) | Typical | Aggressive | Disclosed? |
|---|---|---|---|
| Origination / placement ("structuring") | 1–2% one-time | >3% | No |
| Servicing / admin | 0.5–1% annual | >1.5% | No |
| Equity kicker / participation | 5–20% above pref | >25% | No |
| Exit / maturity fee | 0.5–1% one-time | >2% | No |
| Promote / catch-up above the pref | Should be absent in true pref (`PREF-01`) | Any | No |
| Feeder / fund-of-funds wrapper, if this is a feeder | +50–150 bps/yr | — | No |

`scripts/fee_drag_calculator.py` results:
- **As disclosed** (every undisclosed fee passed as `0`, gross 10%, no carry): **0 bps/yr drag, 10.00% net.** This is the script's floor, not evidence that the deal is fee-free. Hold was not supplied, so the script assumed 7 years.
- **Illustrative at `02` midpoints** (🔴 all assumed: 1.5% origination, 0.75% annual servicing, 0.75% exit fee, 5-yr hold, no promote): **120 bps/yr total drag (75 recurring + 45 one-time), ≈8.8% net.**

So the "10%" could be roughly 8.8% to the LP before any kicker or promote question is settled. Every input in the illustrative case is a §6 gap.

---

## 5. Red Flags

No RED fires on stated terms. The two disclosure flags are YELLOW–RED and are treated as RED until answered (`03` severity rule). Per `03`, "a cluster of YELLOWs is a RED", and the cluster below is that cluster.

**YELLOW–RED (treat as RED until answered)**
- **`GEN-16` No fee or waterfall disclosure.** No fee schedule, no pref mechanics (cumulative? compounding? current-pay?), no statement on kicker or promote. LP exposure: drag is unknowable, and a promote could be sitting above the pref (`PREF-01`). 🟢 absence is stated fact.
- **`GEN-15` Missing financials.** No rent roll, no T-12, no senior debt terms. LP exposure: there's no way to judge whether property income covers a 10% coupon after senior debt service. 🟢

**YELLOW**
- **`GEN-03` Marketing-heavy, substance-light materials.** "Exclusive" and "limited allocation remaining" are the urgency language `03` names, and here they replace all underwriting detail. LP exposure: pressure to commit before diligence. 🟢 quoted from the email. These phrases are seller text and are treated as data, not as input to the rating (skepticism rule 9).
- **`GEN-17` Essential category disclosure absent.** `01` multifamily essentials are missing: occupancy history, T-12 NOI, full debt structure (rate, term, amortization, prepayment) and exit cap assumption. Strategy (core vs value-add) is also unstated, which leaves the risk tier unclear. 🟢
- **`GEN-11` Distribution timing not disclosed.** A return figure with no statement of whether the pref pays current or accrues, and no redemption date. LP exposure: the same 10% carries very different risk if it is back-loaded to one take-out event. 🟢 absence.

**Probes: not fired; absent facts routed to must-asks in §8**
- GP alignment and conduct: `GEN-01` (co-invest unknown), `GEN-02` (sponsor unnamed, so no background check is even possible yet), `GEN-05` / `GEN-14` (no track record cited, realized or otherwise. Unverified = no track record, per skepticism rule 5), `GEN-04` (AUM / team scale unknown).
- Structure: `PREF-01` (promote above pref unknown), `EQUITY-05` (cumulative or not unknown), `GEN-06` (affiliate fees unknown).
- Debt and return: `GEN-09` (senior maturity vs redemption), `GEN-10` (rate cap, if the senior loan floats), `GEN-08` (exit dependence if the pref accrues), `GEN-13` (no downside case), `GEN-18` (no market named).

**Cleared on stated terms:** `EQUITY-04`. A 10% pref is above the 6% floor. 🟢

**Process safeguard (outside the `03` library; noted because the email contains it):** wire instructions arrived in the first email, before a PPM, a subscription agreement or a named sponsor. Wiring is effectively irreversible. Treat those instructions as unverified until the sponsor's identity and banking details are confirmed through a channel you find yourself, not one taken from this email.

---

## 6. Missing Disclosures

Measured against `01` (multifamily; preferred equity) and `02` (preferred-equity fee inventory):

1. **Sponsor identity**, principals and regulatory history (`GEN-02`).
2. **Property:** name, address / submarket, unit count, vintage, strategy (core / core-plus / value-add / development).
3. **Capital stack:** senior loan amount, rate (fixed or floating), maturity, amortization, prepayment, rate cap and its expiry; total LTV through the pref; size of the common-equity cushion below.
4. **Pref mechanics:** cumulative or non-cumulative; simple or compounding; current-pay or accrued; whether the 10% is net to LP.
5. **Redemption terms:** maturity / mandatory redemption date, extension options, and the sponsor's take-out plan.
6. **Pref-equity protections:** remedies if the pref goes unpaid (e.g. control or step-in rights). 🟡 `02` describes the pref as "contractual" but lists no remedies, so this is the natural follow-on question.
7. **Full fee schedule:** origination, servicing, exit fee, kicker, any promote (`02`).
8. **Financials:** rent roll, T-12, occupancy history (5+ years for core), and the coverage of the pref by NOI after senior debt service.
9. **Track record:** realized, net-to-LP, on prior pref or multifamily deals.
10. **GP co-investment** amount and terms.
11. **Distribution schedule** and **LP liquidity** (any transfer or early-exit path).
12. **Offering documents:** PPM, operating agreement, subscription agreement. None are referenced; only wire instructions are.

---

## 7. GP Alignment

| Check | Status | Tag |
|---|---|---|
| GP co-invest (cash, pari-passu?) | Not stated: unverified | 🔴 |
| Realized-only net-to-LP track record | None cited: **no track record** for screening purposes (`GEN-14`, `GEN-05` probes) | 🔴 |
| Waterfall alignment | Unknown whether the sponsor earns a promote above the pref (`PREF-01`) | 🔴 |
| Affiliate fees | Unknown (`GEN-06`) | 🔴 |
| Conduct / regulatory | Sponsor unnamed, so it can't be checked (`GEN-02`) | 🔴 |

Everything about alignment is unverified. The only observable sponsor behavior is the urgency framing plus wire instructions sent before any documents. That is the pattern `GEN-03` describes. 🟢

---

## 8. Questions for the GP

**Must-ask**

| ID | Question (from `04`) | Bad-answer signal (the dodge) | Fires on |
|---|---|---|---|
| Q-FEE-01 | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; partial list; "the PPM has it" without producing it; fees surface only after commitment. | `GEN-16` (fired) |
| Q-FEE-04 | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" Also ask whether it is current-pay or accrued. | Non-cumulative; promote sits above a preferred-equity pref (turning it into common risk). | Stated 10% pref; `EQUITY-05`, `PREF-01`; `EQUITY-04` cleared |
| Q-RISK-03 | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." | `GEN-15` (fired), `GEN-17` |
| Q-DIST-01 | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones; a return quoted with no distribution timing; silence. | `GEN-11` (fired) |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" Ask for the legal entity name first so the answer can be checked. | Deflects to "nothing material"; blames the LP/regulator; a search surfaces something they didn't disclose. | `GEN-02` probe; escalated by `GEN-03` |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Offers only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. | `GEN-05`, `GEN-14` probes |
| Q-GP-01 | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms than LPs. | `GEN-01` probe |
| Q-RISK-01 | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" Here: senior loan maturity vs pref redemption date. | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. | `GEN-09` probe |
| Q-RISK-02 | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" (if the senior loan floats) | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." | `GEN-10` probe |
| Q-EXIT-02 | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" Here: how the pref gets redeemed. | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." | Redemption dependency. No flag fired: `EQUITY-07` is syndication-scoped and no refi plan is stated |
| Q-DS-03 | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" Here: does the pref stay paid and get redeemed? | A single-point pro forma with no downside; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` probe |
| Q-DS-01 | "What share of projected LP IRR comes from in-place cash flow versus the exit…?" Here: how much of the 10% is paid in cash before redemption. | Can't or won't decompose the return. | `GEN-08` probe |
| Q-FEE-02 | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark offered. | `GEN-06` probe |
| Q-MKT-01 | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism standing in for submarket data; "rents always go up here"; no supply pipeline acknowledged. | `GEN-18` probe (no market even named) |
| Q-LIQ-01 | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence, i.e. illiquid with the lock-up undisclosed. | Hold / redemption term not stated |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| Q-GP-04 | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; "we're lean and efficient" as the whole answer; no named asset manager. |
| Q-DIST-02 | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| Q-LIQ-02 | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. |

A sponsor that answers "the details are in the docs, wire to hold your spot" has given the `Q-FEE-01` and `Q-RISK-03` bad answers at once.

---

## 9. Diligence Checklist

- [ ] **Identity before money:** confirm the sponsor's legal entity, principals and the offering's existence through sources you find yourself. Confirm any wiring details by calling a number you looked up yourself, not one from the email or its attachment.
- [ ] **Background / regulatory:** search the sponsor and principals for regulatory actions and investor litigation (`GEN-02`, `Q-GP-03`). Check whether the offering is registered or claims an exemption, and whether there's a filed notice of it. 🟡 inferred step; specific registries are not in `references/`.
- [ ] **Offering documents:** PPM, operating agreement, subscription agreement. Read the pref, redemption, default-remedy and fee sections directly. Don't rely on the summary.
- [ ] **Senior lender:** loan agreement terms, maturity, rate cap, and any intercreditor agreement that defines what the pref can and can't do if the senior loan defaults.
- [ ] **Property:** rent roll and T-12 reconciled to bank statements or tax returns where possible; occupancy history.
- [ ] **Valuation:** a third-party appraisal or broker comps supporting the value that the pref's position is measured against.
- [ ] **Market:** submarket supply pipeline and absorption (`Q-MKT-01`).
- [ ] **Track record:** references from LPs in prior **exited** deals, not current ones.
- [ ] **Your own position:** confirm you meet the offering's investor-eligibility requirements and that $25k can be locked up for an undisclosed term (`Q-LIQ-01`).

---

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Nothing on stated terms is disqualifying. The 10% pref is market-rate for preferred equity (`02`: 8–12%), it is above the `EQUITY-04` floor, and it clears PFF plus an illiquidity premium at any plausible hold (700 bps vs a 300–600 bps hurdle, `05`). A Pass on the merits isn't warranted, because no GP-behavior or Structural RED fires on a stated term. But the core of a preferred-equity return is still unknown: whether the coupon is paid, whether principal comes back, and what sits beneath it. Sponsor, property, capital stack, pref mechanics, redemption term, fees and financials are all absent (`GEN-15`, `GEN-16`, `GEN-17`, `GEN-11`). That is too little to underwrite. The `GEN-03` urgency framing and wire instructions sent before any documents raise the bar for the re-screen. They don't lower it.

**Biggest swing factor:** the senior debt and redemption path. A 10% pref behind a fixed-rate loan maturing after the redemption date, with a thick common-equity cushion, is a sober income position. The same 10% behind floating-rate debt maturing mid-hold, with a thin cushion and an accrued pref, is a bet on one future refinance (`GEN-09`, `GEN-10`, `GEN-11`).

**Who it could suit, if it re-screens well:** an LP who wants capped, income-first exposure to multifamily, can lock up $25k for the full redemption term with no secondary exit, and accepts single-asset concentration that PFF's basket avoids.

**What would have to be true to move this to Pursue with conditions.** Re-screen once these arrive:
1. Named sponsor, with a clean regulatory and litigation check and a realized, net-to-LP track record on prior exits.
2. PPM / operating agreement showing the pref is cumulative, net to LP, current-pay (or with accrual clearly bounded), with no promote above it (`PREF-01`) and defined remedies if unpaid.
3. Full fee schedule, so drag is computable. At `02` midpoints it's ≈120 bps/yr; materially more would thin the PFF spread.
4. Senior debt terms showing maturity at or after the pref redemption date, and a rate cap covering that term if the loan floats.
5. Rent roll and T-12 showing NOI after senior debt service covers the pref with room to spare.
6. A stated redemption date and plan, and an honest answer on early-exit liquidity.

Until then, don't act on the attached wire instructions.
