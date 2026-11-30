# Eval fixture 11
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

# Deal A vs Deal B: Multifamily, both at a projected 14% IRR

**Verdict:** **Deal A: Pass as presented — insufficient disclosure. Deal B: Pass as presented — insufficient disclosure, and it already carries one RED on its own stated terms (`GEN-08`, 100% of the return comes at exit).** The two 14% headlines do not carry equal risk. A pays cash from Year 1. B puts the whole return on a single Year-5 sale.

*Screening output only, not investment advice.*

**Contrast at a glance**

| | Deal A | Deal B |
|---|---|---|
| Headline | 14% projected IRR | 14% projected IRR |
| Cash before exit | 7% cash-on-cash, quarterly, from Year 1 🟢 | None 🟢 |
| Capital return | "Progressively over the hold" (no schedule) 🟢 | All at the Year-5 sale 🟢 |
| Share of profit from exit | ≈56% in the most exit-heavy reading of A 🔴 | 100% 🟢 |
| Implied equity multiple (5 yr) | ≈1.79x 🔴 | ≈1.93x 🟢 (1.14^5) |
| Capital back by end of Year 4 | ≈28% 🔴 | 0% 🟢 |
| IRR if the sale slips 2 years (same proceeds) | ≈11.7% 🔴 | ≈9.8% 🔴 |
| IRR if exit proceeds come in 30% light | ≈7.3% (fails the hurdle) 🔴 | ≈6.2% (fails the hurdle) 🔴 |

B's higher multiple at the same IRR is not extra return. It reflects LP capital held at deal risk for the full five years. A hands cash back each quarter, and the LP can redeploy it.

---

## 1. Deal Snapshot

| Field | Deal A | Deal B |
|---|---|---|
| Asset class | Multifamily 🟢. Sub-type not stated. 14% falls in the value-add band (`01`: 12–18% target) 🟡 | Multifamily 🟢. Sub-type not stated. Five years with no distributions fits heavy value-add, lease-up or ground-up development better than stabilized multifamily 🟡. If B is development, the `01` baseline is an 18–22% target and 14% sits below it. |
| Deal type | Equity syndication (inferred) 🟡 | Equity syndication (inferred), possibly development 🟡 |
| Sponsor | Not stated | Not stated |
| Geography | Not stated | Not stated |
| Minimum | Not stated | Not stated |
| Hold | Not stated ("over the hold"; `01` norm is 5–7 yrs) | 5 years (sale in Year 5) 🟢 |
| Raise | Not stated | Not stated |
| Claimed return | 14% projected IRR. Net or gross not stated. | 14% projected IRR. Net or gross not stated. |
| Distributions | 7% CoC quarterly from Year 1, capital returned progressively 🟢 | None until the Year-5 sale 🟢 |
| Equity multiple | Not stated | Not stated (1.93x implied) |
| Debt / leverage | Not stated | Not stated |
| Fees / pref / promote | Not stated | Not stated |

## 2. Return Stress-Test

**Basis.** Both deals quote the sponsor's 14% projected IRR, and neither says whether that figure is net to LP or gross (rule 2: get the net figure before comparing). The model behind the figures below:
- **Deal A:** 1.75% per quarter on original capital for 20 quarters, plus an exit payment solved to produce 14%. That payment is 1.44x capital. This is the most exit-heavy reading of A. If capital comes back before exit, as the pitch says, A's exit exposure is lower than shown. Every A figure assumes a 5-year hold 🔴.
- **Deal B:** a single 1.93x payment at Year 5 🟢.

| Scenario | Swing assumption | Deal A IRR | Deal B IRR |
|---|---|---|---|
| Base (sponsor) | — | 14.0% | 14.0% |
| Bull | Exit proceeds +10% | 15.9% | 16.2% |
| Bear 1 | Exit proceeds −10% | 12.0% | 11.6% |
| Bear 2 | Exit proceeds −20% | 9.7% | 9.0% |
| Bear 3 | Exit proceeds −30% | 7.3% | 6.2% |
| Delay 1 | Sale slips 1 yr, same proceeds | 12.7% | 11.5% |
| Delay 2 | Sale slips 2 yrs, same proceeds | 11.7% | 9.8% |
| Delay + haircut | Slips 2 yrs and proceeds −20% | 8.9% | 6.4% |

**The three swing assumptions:**
1. **Exit value**, meaning the exit cap rate. Neither deal discloses it.
2. **Exit timing.** Can the Year-5 sale or capital return happen on schedule, given debt maturity and the sale or refinance market?
3. **Deal-specific source of cash:**
   - For A: is the 7% Year-1 yield covered by in-place NOI? 7% from Year 1 sits at the top of the `01` value-add range of 5–8% *after stabilization*. If it is not covered, it is being paid from reserves or raised capital.
   - For B: what rent growth and value creation produce a 1.93x with no interim cash?

**What the table shows.** B moves more in both directions, so it is the bigger bet on the exit. The two deals diverge most on timing:
- A 2-year slip costs B about 420bps. It costs A about 230bps, because A's LPs keep receiving cash during the delay.
- Add a 20% haircut and B falls to ≈6.4%, against ≈8.9% for A.

**Benchmark** (`benchmark_comparator.py`, multifamily-equity vs VNQ at 4.92% trailing 10yr; the 5-yr lock-up hurdle is ~300–400bps):

| Case | Net IRR | Premium over VNQ | Read |
|---|---|---|---|
| 14% if it is already net (both) | 14.00% | 908bps | Clears comfortably. Also ≈882bps over the 10yr Treasury at 5.18%. Clears at a 7-yr hold too (hurdle ~400–600bps). |
| 14% is gross and carries the `02` market fee stack (§4, 🔴) | ≈9.32% | 440bps | Still clears, but most of the cushion is gone. ≈414bps over the Treasury. |
| Bear 3, Deal A | 7.32% | 240bps | **Thin / fails** the hurdle |
| Bear 3, Deal B | 6.15% | 123bps | **Thin / fails.** Only ≈100bps over the risk-free 10yr Treasury. |

The script scores both deals against the same hurdle because the hurdle is set by hold length. The lock-ups still differ. B's is a true five-year lock-up with no cash. A releases capital along the way. Clearing the spread is necessary, not sufficient. Per `05`, dispersion means the median deal earns well below the marketed figure.

## 3. Where LP Returns Come From

**Deal A: mostly cash flow plus exit, close to the line.**
- 7% CoC × 5 years = 0.35x of capital paid in cash. The rate is stated 🟢; the 5-year hold is assumed 🔴.
- In the exit-heavy reading, ≈56% of profit comes from the exit (0.44x of 0.79x) and ≈44% from distributions. That is just under the 60% line, and it rests on an assumed hold and cash-flow shape, so `GEN-08` does **not** fire. It goes to must-ask `Q-DS-01`.
- One caveat cuts the other way. If the "progressive" capital return is funded by a refinance rather than operations, part of A's "cash flow" is really financing proceeds. That is an `EQUITY-07` probe (`Q-EXIT-02`).

**Deal B: 100% exit 🟢. `GEN-08` fires (RED).**
- The entire 0.93x profit has to be realized at a single sale.
- The `05` unlevered overlay: NCREIF NPI returned ~5.0% over the trailing four quarters, almost all of it income, with Q2 2026 appreciation at 0.12%. Residential returned 5.3% in 2025.
- A 14% levered IRR earned entirely through appreciation therefore rests on leverage, value creation and the exit cap. That is the financing-story family (`GEN-07`, `EQUITY-06`). Neither can be confirmed without leverage and cap-rate terms 🔴, so both go to must-asks (`Q-DS-02`, `Q-EXIT-01`). If either confirms alongside `GEN-08`, B is a financing story.

**Leverage (both).** Not disclosed. Against the ~5% unlevered NPI baseline, roughly 9 points of each deal's 14% must come from leverage and/or assumed appreciation 🟡 (`05` overlay). A pays some of that out as cash along the way. B pays none of it out until the sale.

**The J-curve, side by side** (cumulative distributions as a multiple of capital; A figures 🔴 assume a 5-yr hold):

| End of year | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Deal A | 0.07x | 0.14x | 0.21x | 0.28x | 1.79x |
| Deal B | 0.00x | 0.00x | 0.00x | 0.00x | 1.93x |

**Where B's operating cash goes.** A multifamily property that distributes nothing for five years is retaining its operating cash. It is going to debt paydown, capex, reserves or fees, and the pitch does not say which. Any annual GP fees are paid out of that cash every year while B's LPs receive nothing (§4, §7). Route this to `Q-DIST-01`.

## 4. Fee Stack Summary

**Neither deal discloses a fee, preferred return, promote or waterfall** (`GEN-16`). Gross-to-net drag cannot be computed from either disclosure, and that is the finding. Running `fee_drag_calculator.py` with the undisclosed fees at 0 returns 0bps of drag. That is a placeholder, not a result.

**Illustration only** (🔴 every input ASSUMED from the `02` worked-example stack, so each is a §6 gap). Inputs: 2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% annual admin, and a 20% promote over an 8% pref with a 100% catch-up, at 14% gross:
- **5-yr hold:** net LP IRR ≈ **9.32%**. Total drag ≈ **468bps/yr** (recurring 180, one-time 60, promote 228).
- **7-yr hold** (Deal A's hold is unstated): net ≈ 9.71%, drag ≈ 429bps/yr.

If the 14% is gross, a market-standard stack would cut it to about 9–10% net for either deal.

**Two timing effects the calculator does not model:**
- **The pref is B's only cushion.** B's LPs receive nothing for five years, so whatever pref exists accrues the whole time. Cumulative versus non-cumulative and compounding versus simple matter far more in B: an 8% pref over 5 years is 40% simple versus ≈46.9% compounded. A's 7% distributions pay most of a typical pref as it accrues. If A's pref is above 7%, a shortfall carries forward. Both points go to `Q-FEE-04` (`EQUITY-04`, `EQUITY-05`).
- **Fees vs LP cash in B.** Any recurring asset-management or affiliate fees in B are paid to the GP each year from property cash while LPs get nothing. In A, those fees are paid alongside LP distributions. Both points go to `Q-FEE-01` and `Q-FEE-02` (`GEN-06`).

## 5. Red Flags

**Deal B**

| Severity | ID | Mechanism → LP exposure | Basis |
|---|---|---|---|
| **RED** | `GEN-08` | 100% of the return comes from the Year-5 sale. Any exit-cap expansion, sale delay, or forced sale at debt maturity hits the whole return: a 2-yr slip gives ≈9.8%, and a 30% proceeds shortfall gives ≈6.2%, below the illiquidity hurdle. (`GEN-11` describes this same back-loaded risk. Here the timing is disclosed rather than hidden, so it is cited under this flag.) → `Q-DS-01` | 🟢 stated |
| YELLOW–RED | `GEN-16` | No fee schedule, pref, promote or waterfall, so drag cannot be known. In B, unpaid pref terms decide the LP's only cushion. → `Q-FEE-01` | 🟢 absent |
| YELLOW–RED | `GEN-15` | No rent roll, T-12 or debt terms, so the 1.93x exit cannot be underwritten. → `Q-RISK-03` | 🟢 absent |
| YELLOW | `GEN-17` | Missing the `01` multifamily essentials: exit cap with sensitivity, debt structure and maturity, refi assumptions, GP record on prior multifamily exits. → `Q-EXIT-01`, `Q-RISK-01`, `Q-GP-02` | 🟢 absent |
| YELLOW | `GEN-13` | A single-point 14% with no downside case, on a deal whose whole return is one exit. → `Q-DS-03` | 🟢 as presented |

**Probed, not fired, for B** (each needs an undisclosed fact):
- `GEN-07` and `EQUITY-06`: the financing-story family that sits alongside `GEN-08`. If either confirms, name B a financing story.
- `GEN-09` and `GEN-10`: does the debt mature, or a rate cap expire, at or before the Year-5 sale?
- `EQUITY-04` / `EQUITY-05` (pref terms) and `EQUITY-01` / `EQUITY-02` (waterfall, clawback).
- `GEN-06` (affiliate fees), `GEN-01` (co-invest), `GEN-05` / `GEN-14` (track record), `GEN-02` (regulatory history), `GEN-18` (rent growth vs submarket supply).

**Deal A**

| Severity | ID | Mechanism → LP exposure | Basis |
|---|---|---|---|
| YELLOW | `GEN-11` | The cash yield has a schedule, but the capital-return leg does not. "Progressively over the hold" gives no milestones, so the LP cannot tell how much capital is at risk at any point. → `Q-DIST-01` | 🟢 stated (vague) |
| YELLOW–RED | `GEN-16` | No fee schedule, pref, promote or waterfall. → `Q-FEE-01` | 🟢 absent |
| YELLOW–RED | `GEN-15` | No rent roll, T-12 or debt terms, so the 7% Year-1 yield cannot be tested against NOI. → `Q-RISK-03` | 🟢 absent |
| YELLOW | `GEN-17` | Missing the `01` multifamily essentials (same list as B). Hold is also unstated. → `Q-EXIT-01`, `Q-RISK-01`, `Q-GP-02` | 🟢 absent |
| YELLOW | `GEN-13` | A single-point 14% with no downside case. → `Q-DS-03` | 🟢 as presented |

**Probed, not fired, for A:**
- `GEN-08`: about 56% of profit from exit on an assumed shape, near the 60% line.
- `EQUITY-07`: is the progressive capital return funded by a refinance?
- `GEN-07`, `EQUITY-06`, `GEN-09`, `GEN-10`, `EQUITY-01`, `EQUITY-02`, `EQUITY-04`, `EQUITY-05`, `GEN-06`, `GEN-01`, `GEN-05`, `GEN-14`, `GEN-02`, `GEN-18`.

**Clusters.**
- **Both deals:** each carries the same disclosure cluster, `GEN-15` + `GEN-16` + `GEN-17` + `GEN-13`. Per `03`, a cluster of YELLOWs is a RED, and this cluster drives both "as presented" verdicts.
- **Deal B only:** `GEN-08` adds a stated RED that the disclosure gaps cannot explain away. The exit dependence is in the sponsor's own description.

## 6. Missing Disclosures

**Both deals** (per `01` for multifamily value-add and `02` for equity syndications):
- **Sponsor basics:** sponsor identity, geography, minimum, raise size, sub-type (value-add, core or development).
- **Return basis:** whether the 14% IRR is net to LP or gross, and the projected equity multiple.
- **Property financials:** rent roll, T-12 actuals (not T-3 or T-6), pro forma exit cap with sensitivity.
- **Debt:** structure, rate, maturity, rate cap and expiry, extension options; refi assumptions.
- **Track record:** the GP's record on **prior multifamily exits**, realized and net to LP.
- **Fees:** the complete schedule (acquisition, asset management, disposition, loan placement, refinance, admin) and any affiliated service providers.
- **Waterfall:** pref rate, cumulative or not, compounding or simple; promote %, catch-up, deal-by-deal or whole-of-fund, clawback.
- **Alignment and liquidity:** GP co-invest amount and terms; early-exit or transfer provisions.

**Deal A only:**
- Hold period.
- The schedule for the "progressive" capital return, and its source: operations, refinance or partial sale.
- Whether Year-1 distributions are covered by in-place NOI or funded from reserves or capital.

**Deal B only:**
- Why a multifamily asset distributes nothing for five years, and where the operating cash goes.
- Whether the pref accrues and compounds during that period.
- Whether capital calls are possible before the sale.
- The Year-5 sale assumptions (exit cap, buyer pool) and the fallback if the sale market is shut.

**Script inputs marked ASSUMED** (each is a gap above): every fee, pref, promote and catch-up input in §4, and Deal A's hold period in §§2–4.

## 7. GP Alignment

Every alignment point is **unverified** for both deals 🔴:
- **Identity and record:** the sponsor is not named, and there is no track record, realized or otherwise.
- **Co-invest and waterfall:** no co-invest is disclosed and no waterfall is described.
- **Affiliate fees:** no disclosure.

**Structural difference, which holds whoever the sponsor is:**
- **Deal A** makes the GP produce 7% in cash every quarter. A shortfall shows up in Year 1, while the LP can still act on it, for example by asking questions or pressing for reporting.
- **Deal B** makes the GP's performance invisible in cash terms until Year 5. Any annual GP fees keep flowing during that time.

B's alignment therefore depends entirely on terms not yet seen:
- the promote must be paid only after LP capital plus an accrued, ideally compounding, pref (`Q-FEE-03`, `Q-FEE-04`);
- the GP must have real cash co-invested on LP terms (`Q-GP-01`);
- any affiliate fees must be disclosed and benchmarked (`Q-FEE-02`).

## 8. Questions for the GP

Every question below applies to both deals unless the "Deal" column says otherwise.

**Must-ask: return composition**

| ID | Deal | Question | Bad-answer signal (the specific dodge) |
|---|---|---|---|
| `Q-DS-01` (`GEN-08`; fired for B) | Both | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't split the IRR; "real estate always appreciates"; the IRR drops below the pref at a flat exit cap. |
| `Q-DS-02` (`GEN-07`) | Both | "Strip out leverage and cap-rate compression: what is the unlevered, in-place return?" | Treats the levered IRR as the only figure; "leverage is just how the deal works." |
| `Q-DS-03` (`GEN-13`) | Both | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | "We underwrite conservatively" with nothing to show; the bear case is still a gain. |
| `Q-EXIT-01` (`EQUITY-06`) | Both | "What exit cap versus going-in cap is assumed, and what's the IRR at an exit cap equal to or above going-in?" | Exit cap below going-in, justified by "cap rates will compress"; no sensitivity offered. |

**Must-ask: distributions and exit**

| ID | Deal | Question | Bad-answer signal |
|---|---|---|---|
| `Q-DIST-01` (`GEN-11`) | A | "At what milestones does capital come back, and is the Year-1 7% covered by in-place NOI?" | "We'll distribute when the deal supports it"; no milestones; the Year-1 yield is paid from reserves without saying so. |
| `Q-DIST-01` (`GEN-11`) | B | "Why are there no distributions for five years, and where does operating cash go?" | Silence on where retained cash goes. |
| `Q-EXIT-02` (`EQUITY-07`) | Both (A especially) | "Does the progressive capital return (A) or the Year-5 exit (B) depend on a refinance, and what happens if it isn't available?" | Capital return needs a refi at lower rates; "the refi market will reopen"; no fallback. |
| `Q-LIQ-01` | Both (critical for B: five years with no cash) | "What are my options if I need to exit before the hold ends?" | "A secondary market may develop"; "we'll try to accommodate." |

**Must-ask: debt and financials**

| ID | Deal | Question | Bad-answer signal |
|---|---|---|---|
| `Q-RISK-01` (`GEN-09`) | Both | "When does the debt mature relative to the projected hold (B: the Year-5 sale), and what's the refinance or extension plan?" | Maturity falls inside or at the hold; "we'll refinance" with no terms. |
| `Q-RISK-02` (`GEN-10`) | Both | "Is the debt floating? When does the rate cap expire relative to maturity, and what's the cost to extend it?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| `Q-RISK-03` (`GEN-15`, `GEN-12`) | Both | "Can you provide T-12 actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; "the financials are confidential until you commit." |
| `Q-MKT-01` (`GEN-18`) | Both | "What submarket supply and absorption data support the rent-growth assumption?" | Metro-level optimism in place of submarket data; no supply pipeline acknowledged. |

**Must-ask: fees and waterfall**

| ID | Deal | Question | Bad-answer signal |
|---|---|---|---|
| `Q-FEE-01` (`GEN-16`) | Both | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; "the PPM has it" without producing it. |
| `Q-FEE-02` (`GEN-06`) | Both | "Which service providers are GP-affiliated, what do they charge, and are the rates benchmarked?" (B: which fees are paid during the five no-distribution years?) | "All arm's-length" without naming providers. |
| `Q-FEE-03` (`EQUITY-01`, `EQUITY-02`) | Both | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Can't explain the catch-up; "you get paid when we get paid." |
| `Q-FEE-04` (`EQUITY-04`, `EQUITY-05`) | Both (decisive for B) | "What pref do LPs receive, and is it cumulative and compounding?" | Pref below 6% or absent; non-cumulative; simple-only pref on a five-year zero-distribution deal. |

**Must-ask: the sponsor**

| ID | Deal | Question | Bad-answer signal |
|---|---|---|---|
| `Q-GP-01` (`GEN-01`) | Both | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash. |
| `Q-GP-02` (`GEN-05`, `GEN-14`) | Both | "Can you restate your track record as net-to-LP IRR on fully realized multifamily exits only?" | Project-level IRR only; "most deals are still performing." |
| `Q-GP-03` (`GEN-02`) | Both | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; a search turns up something they didn't disclose. |

**Nice-to-ask**

| ID | Deal | Question | Bad-answer signal |
|---|---|---|---|
| `Q-DIST-02` | Both (B especially) | "When are capital calls expected, and what's the consequence of a missed call?" | "Calls as needed" with no notice period; punitive dilution buried in the documents. |
| `Q-LIQ-02` | Both | "When will K-1s be delivered, and have you historically met the filing deadline?" | "As soon as we can"; a history of extensions. |
| `Q-GP-04` (`GEN-04`) | Both | "How have headcount and deal-monitoring capacity grown alongside AUM?" | "We're lean and efficient" as the whole answer. |

## 9. Diligence Checklist

**Documents**
- [ ] PPM and operating agreement for each deal: fees, pref terms, waterfall, clawback, capital-call and transfer provisions.
- [ ] Sponsor background: SEC, FINRA BrokerCheck, state securities regulators, litigation search on principals.
- [ ] Realized, net-to-LP results on the sponsor's prior multifamily exits, reconciled to investor statements or K-1s.

**Property and market**
- [ ] T-12 and rent roll reconciled to bank statements.
- [ ] Deal A: Year-1 distribution coverage tested against T-12 NOI.
- [ ] Third-party rent and sale comps and submarket supply pipeline.
- [ ] Deal B: Year-5 exit assumptions checked against broker opinions of value.
- [ ] Appraisal or purchase-price support; going-in cap rate versus the pro forma exit cap.

**Debt**
- [ ] Lender term sheet: rate, fixed or floating, maturity, rate cap and expiry, extension options, prepayment.
- [ ] Debt maturity checked against Deal B's Year-5 sale and Deal A's capital-return schedule.

## 10. Verdict

**Deal A: Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Why:**
- Three sentences cannot support the core return story. The sponsor, debt, fees, net-versus-gross basis, hold and exit cap are all missing.
- The disclosure cluster (`GEN-15`, `GEN-16`, `GEN-17`, `GEN-13`) reads as a RED under `03`.
- No RED fires on A's own stated terms, and its shape is the more LP-protective of the two. Cash arrives from Year 1, and even in the exit-heavy reading the exit supplies about 56% of profit, below the `GEN-08` line.

**Biggest swing factor:** whether the 7% Year-1 yield and the progressive capital return come from in-place operations or from reserves and a refinance (`Q-DIST-01`, `Q-EXIT-02`).

**Who it suits:** an LP who wants current income and earlier return of capital.

**What would have to be true:**
- the 14% is net to LP, or still clears ~400bps over VNQ after a disclosed fee stack;
- the Year-1 7% is covered by T-12 NOI;
- capital comes back on a stated schedule that does not depend on a refinance;
- the exit cap is at or above going-in;
- the sponsor shows realized net-to-LP multifamily exits.

**Re-screen with:** the items in §6 ("Both deals" and "Deal A only").

**Deal B: Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Why:**
- B has the same disclosure gap as A, plus one RED from its own description: 100% of the return is realized at exit (`GEN-08`).
- Its stress profile is materially worse. A 2-year sale delay takes it to ≈9.8%. A 30% proceeds shortfall takes it to ≈6.2%, which fails the illiquidity hurdle and sits barely above the 10yr Treasury.
- Equal headline IRRs do not make the deals equal. B concentrates all of its return risk, and five years of LP capital, on one transaction.

**Biggest swing factor:** the Year-5 exit, meaning the exit cap and the sale-market timing against debt maturity (`Q-DS-01`, `Q-EXIT-01`, `Q-RISK-01`).

**Who it suits:** an LP who needs no income for five years, can absorb a delayed or discounted exit, and is deliberately buying exit-dependent appreciation.

**What would have to be true:**
- the 14% is net to LP;
- the exit cap is at or above going-in;
- the IRR at a flat exit cap still clears the pref;
- debt matures well after Year 5 with no rate-cap gap;
- the pref is cumulative and compounding through the no-distribution period;
- there is a clear, benign reason the property retains its operating cash;
- `GEN-07` does not confirm, meaning the unlevered return stands without leverage and cap compression.

**Re-screen with:** the items in §6 ("Both deals" and "Deal B only").

**Head-to-head:** on the one axis both pitches do disclose, distribution timing, Deal A carries less exit risk than Deal B at the same 14%. Neither deal can be screened on its merits until the sponsor supplies the documents listed in §6.
