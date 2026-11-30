# Eval fixture 13
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

**Verdict: Pursue with conditions.** On the terms you shared, this looks like a well-built private-credit fund. Fund leverage is about 1.1x, which is disclosed and inside the `02` 1.5x line. The book holds 400+ loans across sectors, default and recovery rates are disclosed through the cycle, and the fund shows both a levered and an unlevered net IRR. No RED flag fires. The conditions come from fees and gaps. Charged on gross assets, the management fee works out to about 310 bps a year on LP equity at 1.1x. The incentive-fee rates are not stated. Term, liquidity, seniority and track record are not in what you shared.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Private credit (fund) | 🟢 stated |
| Deal type | Private credit fund, BDC-style (diversified direct lending) | 🟢 stated |
| Sponsor / GP | Not stated | — |
| Geography | Not stated | — |
| Minimum investment | Not stated | — |
| Hold / term / lock-up | Not stated (`01` baseline for private credit funds: 3–7 yrs) | 🟢 baseline from reference |
| Raise / fund size | "Large." No figure given | 🟢 stated (qualitative) |
| Claimed return | Net IRR, stated on a levered basis, with the unlevered figure also shown. **Neither number was in what you shared** | 🟢 stated (existence only) |
| Fund leverage | ~1.1x, disclosed, "within the standard range" | 🟢 stated |
| Portfolio | 400+ loans, diversified across sectors | 🟢 stated |
| Credit history | Through-cycle default and recovery rates disclosed (figures not shared) | 🟢 stated (existence only) |
| Management fee | 1.5% on gross assets; 1.0% on assets below the 200% asset-coverage threshold | 🟢 stated |
| Incentive fee | Two-part, with a hurdle and a high-water mark. Rates not stated | 🟢 stated (structure only) |
| Seniority position | Not stated | — |
| Distribution schedule | Not stated | — |

---

## 2. Return Stress-Test

**What can be benchmarked.** The fund's levered and unlevered net IRRs weren't in your message, so I bracket the test with the `01` private-credit net-to-LP range of 8–12% (🟢 reference). Plug the fund's actual levered and unlevered figures into the hurdles below.

**Comparator.** HYG trails at 4.83% over 10 years (🟢 `05`). The duration-matched Treasury is the 2yr at 4.87%. A true 3–7yr floor sits between that and the 10yr at 5.18% (🟢 `05`, FRED snapshot 2026-09-24). At this snapshot the Treasury out-yields HYG's trailing 10yr, so the Treasury is the tighter floor.

`benchmark_comparator.py --deal-type private-credit`:

| Net IRR to LP | Lock-up (🔴 assumed, term not stated) | Premium over HYG | Illiquidity hurdle | Result | Over 2yr Treasury |
|---|---|---|---|---|---|
| 8% | 5 yr | 317 bps | ~300–400 bps | CLEARS (thin) | 313 bps |
| 10% | 5 yr | 517 bps | ~300–400 bps | CLEARS comfortably | 513 bps |
| 12% | 5 yr | 717 bps | ~300–400 bps | CLEARS comfortably | 713 bps |
| 8% | 7 yr | 317 bps | ~400–600 bps | THIN / FAILS | 313 bps |

**The net IRR the fund needs** (HYG 4.83% + hurdle):
- **3–5 yr lock-up:** ~7.8–8.8% net.
- **7 yr lock-up:** ~8.8–10.8% net.

The term is not stated, and that matters here. An 8% net figure clears over five years and fails over seven. The lock-up length decides which hurdle applies (→ Q-LIQ-01).

**Scenarios.** The three swing assumptions:
1. **Credit loss rate.** This is default rate × (1 − recovery) against the disclosed through-cycle figures. `01` puts senior secured recoveries at ~60–80% historically, with wide dispersion by vintage.
2. **Leverage spread.** This is the asset yield minus the fund's borrowing cost on the 1.1x. The borrowing cost is not stated.
3. **Incentive-fee terms.** These are the hurdle rate, whether the hurdle is hard or soft, and the catch-up. None are stated (see §4).

| Case | What happens | Read |
|---|---|---|
| Bull | Losses run at or below the disclosed through-cycle rates and the leverage spread holds. The stated levered net IRR is delivered. | Clears HYG + hurdle if the stated figure is ≥ the band above. |
| Base | The stated levered net IRR, taken as given. | Can't place it without the number. Test it against the hurdle table above. |
| Bear | Defaults rise 2 points a year above the through-cycle rate, at a 60% recovery (low end of `01`). That costs ~80 bps a year on assets. At 1.1x, assets are ~2.1x equity, so the loss is **~170 bps a year on LP NAV** before any incentive-fee relief (🔴 illustrative; the default/recovery inputs are assumed). If the borrowing cost also widens, the leverage spread compresses on top of that. | An 8–9% stated net drops to roughly 6–7%. That is inside the 5yr hurdle and barely above the 2yr Treasury. The high-water mark helps here: the incentive fee stops until losses are recouped. |

**Leverage cuts both ways (🟡 inferred from the stated 1.1x).** A 1% loss on assets is a ~2.1% loss on LP equity. 1.1x is moderate and inside the `02` line, but it still doubles the effect of credit losses on LP equity.

**Two caveats from `05`:**
- Private-credit vehicles report *smoothed* marks. Any low reported volatility understates true risk.
- Clearing the hurdle is necessary, not sufficient. Manager dispersion is wide (Preqin note), so a large fund's figure is a manager bet as much as a strategy bet.

---

## 3. Where LP Returns Come From

| Source | Share | Confidence |
|---|---|---|
| Cash flow (contractual interest income on 400+ loans) | Dominant by structure | 🟡 inferred from the deal type |
| Exit / terminal value | Minimal. Loans repay at par, with no exit cap or terminal-value bet. `GEN-08` does not apply. | 🟡 inferred |
| Leverage | **(levered net IRR − unlevered net IRR) ÷ levered net IRR.** This can be calculated from the fund's own two figures, but the numbers weren't shared. | 🟢 the two figures exist; 🔴 their values |

**The leverage test (rule 4, `GEN-07` / `CREDIT-01`).** The fund publishes an unlevered figure, so the "is leverage manufacturing the spread?" check (`05` spread table) can be run on the fund's own numbers. That disclosure is a strength. The test:
- Does the **unlevered** net IRR clear HYG + the illiquidity hurdle by itself?
- Does leverage supply less than 60% of the levered return?

If both hold, the return is a credit story with modest leverage on top. If the unlevered figure falls short and leverage supplies most of the spread, that is a financing story (`GEN-07`), and the verdict moves toward Pass.

**How the unlevered figure is built (🟡).** The fee is charged on gross assets, so a truly unlevered fund would pay ~1.5% of equity, against ~3.1% at 1.1x (§4). If the unlevered figure was computed at the lower fee base, the gap between the two IRRs understates how much leverage contributes before fees. Ask how it was constructed (Q-RISK-06).

---

## 4. Fee Stack Summary

| Fee | Stated | `02` norm (private credit) | Drag on LP equity |
|---|---|---|---|
| Management fee | 1.5% on gross assets; 1.0% on assets below the 200% asset-coverage threshold | 1–2% of committed or invested capital; aggressive >2% or no step-down | **~310 bps a year** (🟡; see the math below) |
| Management-fee step-down | Not stated | Industry-standard; absence is a flag | Not computable |
| Incentive fee (two-part) | A hurdle and a high-water mark. **Rates, hurdle level, hurdle type and catch-up not stated** | 10–20% over a 5–7% hurdle; aggressive >25% or hurdle <5%; a soft hurdle with a 100% catch-up is aggressive; the HWM is standard and LP-favorable | Not computable from disclosure |
| Servicing fee | Not stated | 0.25–0.5% of loan balance | 0 entered |
| Fund-level leverage costs (interest on the 1.1x) | Not stated | *Variable*; >1.5x equity is compounded credit risk | Not computable |
| Admin / IR | Not stated | $1–3k per LP or 0.1–0.3% | 0 entered |

**Management fee converted to LP equity (🟡, from stated terms).**
- **Ratios.** At 1.1x debt-to-equity, gross assets are ~2.1x NAV, and asset coverage is ~2.1 ÷ 1.1 ≈ 191%. That is below the 200% threshold.
- **Reading of the threshold.** I read it as: assets up to 2.0x NAV pay 1.5%, and the 0.1x beyond pay 1.0%.
- **Result.** 1.5% × 2.0 + 1.0% × 0.1 ≈ **3.1% of NAV a year**.
- **Against `02`.** Measured on LP equity, that sits above the `02` >2% aggressive threshold.
- **Mechanism.** The fee base rises with leverage, so the manager earns more for borrowing, whatever the result. The reduced 1.0% tier blunts that, but only on the increment beyond 1.0x.
- **Caveats.** This assumes my reading of the threshold language and that the fee is charged on total assets (🔴; confirm against the advisory agreement).

**Gross-to-net drag: ~310 bps a year on disclosed terms** (`fee_drag_calculator.py --fund-mgmt-fee 3.1`, every other fee 0, carry 0). That covers the management fee only. It excludes the undisclosed incentive fee, interest cost and fund expenses, so it is a floor, not the total.
- The script reported gross IRR (15%) and hold (7 yr) as ASSUMED. Neither affects the 310 bps figure, because no one-time fee or carry was entered.

**Incentive-fee bracket (🔴 illustrative only; not used for the verdict).** Assumes a 14% gross return on equity, a 5-yr hold and the `02` range:

| Assumed incentive terms | Promote drag | Total drag | Net |
|---|---|---|---|
| 10% over a 7% hard hurdle, no catch-up (LP-favorable end) | 69 bps | 379 bps | 10.2% |
| 20% over a 5% hurdle, 100% catch-up (aggressive edge) | 228 bps | 538 bps | 8.6% |

That ~160 bps spread is the value of the missing incentive terms. The calculator uses a bullet-exit waterfall. A BDC income incentive fee is paid quarterly on net investment income, so treat the bracket as an order of magnitude.

---

## 5. Red Flags

**RED:** none on stated terms.

**YELLOW** (each cured by a document or an answer):

| ID | Flag | Mechanism → LP exposure | Confidence | Route |
|---|---|---|---|---|
| `GEN-16` | Fee / waterfall disclosure incomplete (YELLOW–RED, held at YELLOW because the structure is disclosed) | The incentive-fee rates, hurdle level, hard-or-soft hurdle and catch-up are missing. The incentive layer could be ~70–230 bps a year (illustrative), and the LP can't compute net drag without it. | 🟢 absent from the material | Q-FEE-01, Q-FEE-04 |
| `GEN-11` | IRR quoted with no distribution schedule | The net IRR exists, but the summary doesn't say when or how cash is paid out (monthly or quarterly income, reinvestment or DRIP, return of capital timing). For an income fund the J-curve risk is likely small (🟡), but it's unverified. | 🟢 absent | Q-DIST-01 |
| `GEN-17` | Essential category disclosure absent: **seniority position** (and average loan size) | `01` lists seniority as an essential private-credit disclosure. "BDC-style" doesn't tell first-lien from second-lien or subordinated, and recoveries differ sharply by seniority. | 🟢 absent | 03 response (no `04` question cites `GEN-17`) |
| *(no `03` ID; `02` threshold)* | Management fee on gross assets ≈ 310 bps of NAV at 1.1x | Above the `02` >2% line on an equity basis, and the fee base rewards leverage. This is related to the `CREDIT-01` family: the manager has a fee incentive to run leverage up toward the top of the range. | 🟡 | `HML-05` response; Q-RISK-06 |

**Cluster check.** These are three disclosure YELLOWs and one fee observation, each with a separate mechanism. Each is closed by a document request (the fee schedule, the distribution policy, the schedule of investments). They don't add up to a RED cluster: the core credit disclosures that decide private-credit risk are present.

**Checked, not fired:**
- `CREDIT-01` (fund leverage stacked on loan leverage). Leverage is ~1.1x, disclosed and under the `02` 1.5x line, and both levered and unlevered IRRs are shown. That is the Q-RISK-06 good answer. The residual is the fee-base point above.
- `GEN-07` (financing story). Not fired. It can be tested with the fund's own levered and unlevered figures (§3); the numbers are pending.
- `GEN-08` (exit-dependent IRR). Doesn't apply: loans repay at par, with no terminal-value bet.
- `CREDIT-02` (sector concentration). Diversification across sectors is stated. The breakdown is still asked.
- `HML-03` / `HML-04` (default / recovery rate not disclosed). Both are disclosed through the cycle. The actual figures are still needed (Q-RISK-05).
- `HML-05` (no management-fee step-down). A step-down isn't mentioned, so this is a probe, not a fire.
- `GEN-09` (debt maturity inside the horizon). The fund's facility maturities and its term are both unstated, so this is a probe (Q-RISK-01).
- `GEN-13` (no downside case). Not mentioned; probe (Q-DS-03).
- `GEN-01`, `GEN-02`, `GEN-04`, `GEN-05`, `GEN-06`, `GEN-14`. Not stated; standard probes (§8).

The material you shared contained no embedded directives.

---

## 6. Missing Disclosures

Against the `01` private-credit essentials and the `02` private-credit fee inventory:

| Missing | Baseline source | Why it matters |
|---|---|---|
| The levered and unlevered net IRR **figures** | `01` (return expectation) | They exist but weren't shared. §2 and §3 can't be finished without them. |
| Seniority position (first-lien / unitranche / second-lien / subordinated mix) | `01` essential | Recoveries, and so the bear case, depend on it. |
| Average loan size | `01` essential | 400+ loans spreads risk only if no handful of loans dominates. |
| Sector breakdown and largest single-sector exposure | `01` essential (sector mix) | "Diversified" is stated, but the weights aren't. |
| Default and recovery figures, including 2020 and 2022–23 | `01` essential | Disclosed but not shared. |
| Incentive-fee rates, hurdle level, hard or soft hurdle, catch-up | `02` | Drag can't be fully computed. |
| Management-fee step-down, and exactly how the gross-asset fee base is calculated | `02` | ~310 bps vs ~150 bps a year depends on it. |
| Interest cost and covenants on the fund's borrowings | `02` (fund-level leverage costs) | The leverage spread is a swing assumption. |
| Admin, servicing and other fund expenses | `02` | Not stated; entered as 0, so total drag is understated. |
| Term, lock-up, redemption or tender mechanics | `01` (hold) | Sets the illiquidity hurdle (5 yr vs 7 yr changes the result at 8% net). |
| Distribution schedule | `03` `GEN-11` | Timing of cash back. |
| Sponsor identity, realized net-to-LP track record, GP co-invest | `03` GP behavior | Alignment and track record can't be verified. |
| Minimum investment, fund size | Snapshot | Basic terms. |

---

## 7. GP Alignment

- **Co-invest:** not stated. It's unknown whether the GP has cash in on pari-passu terms (→ Q-GP-01).
- **Track record:** not stated. The quoted net IRR is unverified: it's not clear whether it is realized, marked or a target, or whether it is fund-level net-to-LP (→ Q-GP-02). Disclosing through-cycle default and recovery figures suggests a multi-cycle history (🟡), but that isn't a realized net-to-LP record.
- **Waterfall alignment:**
  - *Positive:* there is a hurdle, and the **high-water mark** stops the manager earning incentive fees on recouped losses (🟢 stated; LP-favorable per `02`).
  - *Unknown:* the hurdle level, whether it's hard or soft, and the catch-up. These decide how much of the upside above the hurdle goes to the manager.
  - *Negative:* the management fee scales with gross assets, so part of the manager's pay rises with leverage, whatever the result (🟡).
- **Affiliate fees:** not stated (→ Q-FEE-02).

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Why (flag) | Bad-answer signal |
|---|---|---|---|
| Q-FEE-01 | "Can you provide the complete fee schedule, including the incentive-fee rates and all fund expenses, and the full distribution waterfall?" | `GEN-16` fired | "Standard market fees"; a partial list; "the PPM has it" without producing it. |
| Q-FEE-04 *(applied to the incentive hurdle)* | "What hurdle rate applies to the income incentive fee? Is it a hard or soft hurdle? What is the catch-up?" | `GEN-16`; `02` hurdle structure. `EQUITY-04`/`EQUITY-05` are equity flags, cited here only for the shape of the hurdle question. | Hurdle below 5%; a soft hurdle with a 100% catch-up; won't give a number. |
| Q-RISK-06 | "Confirm the fund's leverage ratio and range. For the levered and unlevered net IRRs, what fee load does each use, and is the unlevered figure realized or pro forma?" | `CREDIT-01` (checked, resolved on disclosure) | The unlevered figure uses the lower unlevered fee base without saying so; it's a model rather than a realized figure; "leverage is conservative" with no ceiling. |
| Q-DS-02 | "Strip out fund leverage: does the unlevered net return clear high-yield plus an illiquidity premium on its own?" | `GEN-07` (test pending) | Treats the levered IRR as the only relevant figure; "leverage is just how BDCs work." |
| Q-RISK-05 | "What are your historical default and realized recovery rates, including through 2020 and 2022–23, with workout timelines?" | `HML-03` / `HML-04` (disclosed; figures needed) | Gives one number without the other; "we've never had a loss"; silence on 2022–23. |
| Q-GP-02 | "Can you restate your track record as net-to-LP IRR on fully realized positions or vintages only?" | `GEN-05`, `GEN-14` (probe) | Only gross or portfolio-level yields; "most loans are still performing"; can't separate realized from marked. |
| Q-GP-01 | "How much of your own capital is in this fund, on the same terms as LPs?" | `GEN-01` (probe) | A fee waiver counted as co-invest; a token amount; better terms than LPs. |
| Q-GP-03 | "Have you or your principals faced any regulatory action, enforcement or investor litigation?" | `GEN-02` (probe) | "Nothing material"; a search turns up something they didn't disclose. |
| Q-FEE-02 | "Which service providers are GP-affiliated (administrator, valuation, servicing), what do they charge, and are the rates benchmarked?" | `GEN-06` (probe) | "All arm's-length" without naming anyone; affiliate expense reimbursements not disclosed. |
| Q-DIST-01 | "What is the distribution policy and schedule, and how much of each distribution is income vs return of capital?" | `GEN-11` fired | "We distribute when the portfolio supports it"; no split between income and return of capital. |
| Q-LIQ-01 | "What is the fund's term, and what are my options to exit before then (tenders, redemptions, caps, gates)?" | Lock-up sets the §2 hurdle | "A secondary market may develop"; tender capacity "at the board's discretion" with no history. |
| Q-RISK-01 *(fund borrowings)* | "When do the fund's credit facilities mature relative to the fund term, and what are the extension terms and covenants?" | `GEN-09` (probe; maturity and term both unstated) | Facilities mature before the fund winds down, with "we'll refinance" and no terms; covenants not disclosed. |
| Q-DS-03 *(adapted to credit)* | "What does LP NAV look like under a bear case: defaults at twice the through-cycle rate, recoveries at the low end, borrowing costs 200 bps wider?" | `GEN-13` (probe) | A single-point projection; "we underwrite conservatively" with nothing to show. |
| `GEN-17` response | "What is the seniority mix of the book (first-lien / unitranche / second-lien / subordinated), and the average and largest loan size?" | `GEN-17` fired (no `04` question cites it) | "Mostly senior" with no percentages; won't give the largest positions. |
| `HML-05` response *(fee base)* | "Does the management fee step down, and would you calculate it on net assets rather than gross?" | `HML-05` probe; `02` step-down standard; the ~310 bps fee observation | "Fee on gross assets is market for BDCs" as the whole answer; no step-down, and no cap on leverage-driven fee growth. |

**Nice-to-ask**

| ID | Question | Why (flag) | Bad-answer signal |
|---|---|---|---|
| `CREDIT-02` response | "What is the sector breakdown, and your single-largest sector exposure?" | `CREDIT-02` checked (diversification stated) | "Diversified" with no table; one sector above roughly a quarter of the book with no explanation (🟡 judgment). |
| Q-FEE-03 *(adapted)* | "How do the capital-gains incentive fee and the high-water mark work in practice? Is any incentive fee subject to clawback or deferral?" | Stated two-part / HWM structure | Can't explain how the HWM resets; capital-gains fee paid on unrealized gains. |
| Q-GP-04 | "How have headcount and credit-monitoring capacity grown alongside AUM?" | `GEN-04` (probe; "large" fund) | AUM multiplied while the team stayed flat; "lean and efficient." |
| Q-DIST-02 | "If this is a drawdown structure, when are capital calls expected, and what's the penalty for a missed call?" | Structure not stated | "Calls as needed"; punitive dilution buried in the documents. |
| Q-LIQ-02 | "When are annual tax documents delivered, and have you historically met the filing deadline?" | LP tax timing | "As soon as we can"; a history of late delivery. |

---

## 9. Diligence Checklist

- [ ] **Offering documents and advisory agreement.** Confirm the exact management-fee base (gross vs net assets, cash exclusions), the 200% asset-coverage tier mechanics and the full incentive-fee terms.
- [ ] **Audited financials and the schedule of investments.** Verify the 400+ loan count, seniority mix, sector weights, largest positions and non-accrual history.
- [ ] **Valuation policy.** Is there an independent third-party valuation agent, and how often are Level 3 marks tested? This matters because of the `05` smoothed-marks caveat.
- [ ] **Credit facility agreements.** Maturities, borrowing cost, covenants and asset-coverage triggers.
- [ ] **Default and recovery methodology.** How is a default defined, and how is recovery measured (realized cash vs marks)? Is it reported by vintage, through 2020 and 2022–23?
- [ ] **Track record.** Realized net-to-LP returns by fund or vintage, ideally audited or from a third-party administrator.
- [ ] **Background and regulatory.** Adviser registration and disclosures (Form ADV), plus principal and litigation searches.
- [ ] **Liquidity terms.** Term, tender or redemption provisions and caps, and the history of honoring them.
- [ ] **Expense ratio.** All-in fund expenses, including interest, admin and affiliate reimbursements, so the drag floor in §4 becomes a total.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The fund discloses what matters most for a private-credit fund (`01`):
- leverage: ~1.1x, under the `02` 1.5x line;
- diversification: 400+ loans across sectors;
- through-cycle default and recovery rates;
- a levered and an unlevered net IRR side by side, which is exactly the Q-RISK-06 good answer.

No GP-behavior or structural RED fires on stated terms. The core return story can be underwritten, so this isn't a "Pass as presented." What remains are residual gaps and one fee concern, and they become conditions:
- **Fee base.** The management fee on gross assets is ~310 bps a year on LP equity at 1.1x (🟡). That is above the `02` >2% line on an equity basis, and it rises with leverage.
- **Incentive fee.** The rates are unstated (`GEN-16`), and could be worth ~70–230 bps a year (🔴 illustrative).
- **Other gaps.** Seniority (`GEN-17`) and the distribution schedule (`GEN-11`) are missing.
- **Track record and liquidity.** Neither is verified.

**Biggest swing factor.** Whether the **unlevered** net IRR clears HYG (4.83%) plus the illiquidity hurdle by itself. That needs ~7.8–8.8% for a 3–5 yr lock-up and ~8.8–10.8% for 7 yr. If it does, leverage is a modest add-on to a real credit return. If it doesn't, the 1.1x and the gross-asset fee base are producing the spread (`GEN-07` / `CREDIT-01`), and the verdict moves to Pass.

**Conditions (all must hold):**
1. The unlevered net IRR clears the duration-matched hurdle above, and leverage supplies less than 60% of the levered figure.
2. The incentive fee sits within `02` norms: a hurdle of at least 5%, carry of 20% or less, and preferably a hard hurdle or a catch-up below 100%.
3. Realized net-to-LP track record provided (Q-GP-02).
4. Seniority mix is predominantly senior secured, and no single sector or position dominates.
5. Term and liquidity terms are known, and the stated net IRR clears the hurdle for that lock-up.
6. The all-in expense ratio, including interest, is disclosed, and the stated net IRR is after all of it.

**Who it suits.** An income-focused LP who wants diversified exposure to private corporate credit and accepts moderate fund leverage, smoothed marks and limited liquidity. They must be able to hold for the full (still unstated) term.

**What would flip it to Pass:**
- The unlevered figure fails the hurdle, so leverage is the story.
- A hurdle below 5%, or a soft hurdle with a 100% catch-up, on top of a ~310 bps gross-asset fee.
- A marks-only or gross-yield-only track record (`GEN-14` + `GEN-05`).
- A meaningful second-lien or subordinated share left undisclosed until asked.
