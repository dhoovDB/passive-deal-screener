# Eval fixture 08
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

**Verdict: Pass.** The sponsor has no capital in the deal, a principal was named in a prior SEC action, and the waterfall pays a 50% promote early with no clawback. These are stated terms, and no answer from the GP fixes them. The rate cap that runs out a year before the loan matures is a separate way for the deal to fail.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Multifamily. Probably value-add: floating-rate debt with a short maturity is the usual bridge-financed value-add setup. | 🟢 multifamily / 🟡 value-add |
| Deal type | Equity syndication, single asset | 🟢 |
| Sponsor | Not stated. Sponsor puts in no capital ("our expertise is our investment"), and one principal was named in a prior SEC action. | 🟢 |
| Geography / submarket | Not stated | — |
| Minimum investment | Not stated | — |
| Hold period | Not stated (the value-add norm in `01` is 5–7 yrs) | — |
| Raise / equity size | Not stated | — |
| Claimed return | Not stated. Projections exist but show only an upside case. | 🟢 |
| Waterfall | American (deal-by-deal), 50% promote, no clawback. Pref rate, pref type and catch-up not stated. | 🟢 |
| Debt | Floating rate. Rate cap expires in 12 months (about Nov 2027), and the loan matures in 2028. Rate, spread, LTV, cap strike and extension options not stated. | 🟢 |
| Track record | All current deals, unrealized marks only | 🟢 |
| Fees (other than promote) | Not stated | — |

## 2. Return Stress-Test

No return figure is disclosed, so nothing below is a stress test of the deal's own numbers. It shows how the stated structure behaves under assumed inputs. Every number is 🔴 assumed unless marked otherwise.

**The three assumptions that move the return most:**
1. **Rate path after the cap expires (about Nov 2027).** From that date until the 2028 maturity the loan floats with no hedge. That could be roughly 1 to 13 months depending on the maturity month, which is not stated (🟡).
2. **Whether a refinance or sale is possible in 2028.** The maturity forces one or the other into whatever market exists then, whatever the business plan says.
3. **Exit cap.** Not disclosed. In `01` this is the single biggest swing assumption in a multifamily pro forma.

| Case | What has to happen | LP outcome (qualitative) |
|---|---|---|
| Bull (the sponsor's only case) | Rates fall or the cap is extended cheaply, rents grow on plan, and the 2028 refi or sale clears at a good exit cap. | Positive. The GP takes 50% of profit above the pref. |
| Base | Rates stay roughly where they are. The cap has to be repurchased at current pricing or the loan floats unhedged. The 2028 maturity is met with a refi on tighter terms or an earlier sale. | Distributions are cut while debt service rises. The return depends on the 2028 exit price. |
| Bear | The cap expires into high rates, debt service takes up the cash flow, and the 2028 maturity arrives in a frozen refi market (the 2022–24 pattern, `GEN-10`). | Distributions stop, a capital call or rescue capital dilutes LPs, and LP principal is at risk. A single asset gives no other deals to offset the loss. |

**Fee-adjusted return vs the public comparator** (`scripts/benchmark_comparator.py`, multifamily-equity → VNQ 4.92% 10yr). The calculator assumed a 15% gross IRR, 7-yr hold, 8% pref and 100% catch-up (🔴):
- Only the disclosed 50% promote, with other fees entered as 0: **estimated LP net ≈ 9.02%**, ≈410 bps over VNQ, against a 7-yr illiquidity hurdle of about 400–600 bps. The script's verdict: **CLEARS (thin)**, at the bottom of the band.
- Adding a typical `02` fee stack (2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% admin, all 🔴 assumed): **estimated LP net ≈ 6.79%**, ≈187 bps over VNQ. The script's verdict: **THIN / FAILS** the illiquidity hurdle.
- Against the 10yr Treasury (5.18%, `05`), these come to about 384 bps and about 161 bps. A risk-free bond is currently the tighter floor.
- Two factors in `05` raise the premium an LP should demand: a **single-asset deal** carries concentration risk that VNQ's basket does not, and **dispersion** means the median outcome lands below the marketed one.

What this shows: with a 50% promote, even a 15% gross deal leaves the LP at the thin edge of what a 7-yr lock-up should pay, before any other fee is counted. This deal's projections have no downside case at all.

## 3. Where LP Returns Come From

**It cannot be decomposed from what was disclosed.** There is no IRR, no split between cash flow and exit, and no exit cap. That gap is the finding.

- 🟡 **Inferred tilt toward exit and leverage.** Floating-rate debt with a short maturity and a cap that expires early implies a plan that must refinance or sell by 2028. A projection that shows only an upside case implies the headline depends on a good outcome at that event. This points toward the financing-story family (`GEN-07`, `GEN-08`, `EQUITY-06`), but none can fire without a stated IRR split or exit cap. They are probed in §8 (`Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`).
- **Unlevered reference (`05` overlay):** NCREIF NPI trailing four quarters returned 5.00%, almost entirely income. Residential returned 5.3% in 2025. If the sponsor's upside case shows a mid-teens levered return, about 10 points of it would come from leverage and assumed appreciation rather than in-place operations. That share is exactly what expires with the rate cap.
- Whether more than 60% of the return comes from the exit or from leverage (rules 3–4): **can't tell from this.** It is a must-ask, not a fired flag.

## 4. Fee Stack Summary

| Fee | Disclosed | `02` norm | Read |
|---|---|---|---|
| Promote | **50%** 🟢 | 15–30% above a 6–10% pref; aggressive if over 30% | **Far above the aggressive threshold.** |
| Preferred return | Not stated | 6–10%, cumulative | Unknown. Under 6% or absent would be a flag (`EQUITY-04`). |
| Catch-up | Not stated | 50/80/100% | Unknown |
| Clawback | **None** 🟢 | A major flag when absent in a deal-by-deal waterfall | Fired (`EQUITY-02`) |
| Acquisition fee | Not stated | 1–2% of equity | Unknown |
| Asset management fee | Not stated | 1–2% of equity, annual | Unknown |
| Disposition fee | Not stated | 0.5–1% of sale price | Unknown |
| Loan placement / refinance fee | Not stated | 0.5–1.5% / 0.5–1% of loan | Matters here: a 2028 refi is likely. |
| Admin / IR | Not stated | 0.1–0.5% of equity, or $1–3k per LP | Unknown |
| Affiliate fees (property management, construction management) | Not stated | Must be disclosed and benchmarked | Unknown (`GEN-06` probe) |

**Gross-to-net drag (`scripts/fee_drag_calculator.py`):**
- **Promote alone: ≈598 bps/yr.** Inputs: carry 50% (🟢), other fees 0 because they are undisclosed, and assumed 15% gross / 7-yr / 8% pref / 100% catch-up (🔴). With a full catch-up, the GP ends up with **50% of total profit**.
- **Illustrative full stack: ≈821 bps/yr** (180 bps recurring, 43 bps one-time, 598 bps promote), using the `02` typical fees as 🔴 assumptions.
- **The true total cannot be computed from what was disclosed.** That is the finding. Every input except the 50% carry is an assumption and belongs in §6.

## 5. Red Flags

**RED**
- **`GEN-01` Zero GP co-investment (GP behavior)** 🟢. "Our expertise is our investment" means the GP earns its fees and a 50% promote whatever happens to LP capital. Alignment is asserted, not built into the structure. The sponsor's own wording matches the `Q-GP-01` bad-answer signal almost word for word.
- **`GEN-02` Prior regulatory action (GP behavior)** 🟢 fact / 🔴 nature. A principal was named in a prior SEC action. The nature, outcome and date are not given. Per `03`, the history itself signals a pattern of investor harm or compliance failure, and the LP is trusting this person with an unhedged floating-rate loan and an undisclosed fee stack.
- **`EQUITY-01` Deal-by-deal (American) waterfall with high promote (Structural)** 🟢 terms / 🟡 mechanism. The promote is 50%, far above the >30% aggressive threshold in `02`. In a single-asset deal the cross-deal risk becomes a timing risk: the GP can take promote on interim cash flow or refinance proceeds before LP capital is fully returned.
- **`EQUITY-02` No clawback in a deal-by-deal waterfall (Structural)** 🟢. If the 2028 refi or exit goes badly, promote already paid on earlier distributions stays with the GP. Paired with `EQUITY-01`, this is the combination `03` rates RED.
- **`GEN-10` Rate cap expiry risk (Financial)** 🟢. The cap expires about Nov 2027 and the loan matures in 2028, leaving the loan floating with no hedge until the maturity forces a refinance or sale. This is the specific 2022–24 sequence: cap expires, rates stay high, the refi market freezes, debt service spikes and distributions disappear, sometimes followed by a capital call.
- **`GEN-14` Unrealized-only track record (Disclosure)** 🟢. All current deals, marks only. The GP has not shown it can exit and return capital. Under rule 5, an unrealized track record counts as no track record. Whether the marks are project-level or net-to-LP is unknown (`GEN-05` probe).

**YELLOW–RED** (treated as RED until answered)
- **`GEN-16` No fee or waterfall disclosure** 🟢 absent. Only the promote and clawback status are given. Pref, catch-up and every fee line are missing, so gross-to-net drag cannot be known.
- **`GEN-15` Missing financials** 🟢 absent. No rent roll, no T-12, and no complete debt terms (rate, spread, LTV, cap strike, extension options). Also cited: `GEN-17`, because the multifamily essentials in `01` (exit cap with sensitivity, refi assumptions, record of prior exits) are absent.

**YELLOW**
- **`GEN-13` Projections with no sensitivity or downside case** 🟢. An upside-only pro forma on floating-rate debt with a short maturity hides how fragile the return is to rates and to the 2028 refi.

**Clusters**
- **GP alignment cluster, RED:** `GEN-01` + `GEN-02` + `EQUITY-01` + `EQUITY-02`. The GP has no capital at risk, has a regulatory history, and takes half the upside early with nothing to give back.
- **Track-record cluster:** `GEN-14`, with `GEN-05` unresolved. If the marks also turn out to be project-level IRR, `03` treats the pair as a RED cluster with no validated data on LP outcomes.
- **Refinance-risk cluster:** `GEN-10` fired, with `GEN-09` and `EQUITY-07` probed. A stated maturity plus an unstated hold triggers a `GEN-09` probe via `Q-RISK-01`. `EQUITY-07` is not fired because no refi plan is stated.

**Probed, not fired** (not enough stated facts): `GEN-05`, `GEN-06`, `GEN-07`, `GEN-08`, `EQUITY-06`, `GEN-09`, `EQUITY-07`, `EQUITY-04`, `EQUITY-05`, `GEN-11`, `GEN-18`.

No directives were found in the deal material.

## 6. Missing Disclosures

Against what `01` and `02` say a multifamily equity syndication normally discloses:
- **Return expectation:** target IRR, equity multiple, cash-on-cash, and whether they are gross or net to LP.
- **Hold period** and how it relates to the 2028 maturity.
- **Distribution schedule:** when LP capital starts coming back (relevant to `GEN-11`).
- **Downside / sensitivity cases:** bear case and flat-exit-cap case.
- **Exit cap and going-in cap.**
- **Rent roll and T-12 actuals.**
- **Full debt terms:** lender, index and spread, LTV, cap strike and cost, extension options and their conditions, and whether the sponsor has budgeted to replace the cap.
- **Refi assumptions:** the rate, proceeds and DSCR assumed at the 2028 maturity.
- **Waterfall detail:** pref rate, cumulative or not, compounding or simple, catch-up rate, and whether promote is paid on interim distributions and refi proceeds.
- **Complete fee schedule:** acquisition, asset management, disposition, loan placement and refinance, admin, and any affiliate fees.
- **GP track record on prior multifamily exits:** realized, net to LP.
- **The SEC matter:** which principal, the nature of the action, the outcome, the date, and any sanctions or undertakings.
- **Raise size, minimum investment, geography and submarket.**
- **Fee assumptions used in §4:** gross IRR 15%, hold 7 yrs, pref 8%, catch-up 100%, and the illustrative fee stack. All are ASSUMED inputs, not disclosed terms.

## 7. GP Alignment

- **Co-invest:** **None** 🟢. Nothing is invested in cash, pari passu or otherwise. "Expertise" is not capital at risk.
- **Track record:** **Unverified** 🔴. All current deals at unrealized marks, with no realized exit and no net-to-LP figure. Under rule 5, there is no track record.
- **Waterfall alignment:** **Poor** 🟢. A 50% promote, American timing and no clawback mean the GP's upside is large and arrives early, and nothing can be recovered if the exit fails. With zero co-invest, the GP has upside without downside.
- **Regulatory history:** A principal was named in a prior SEC action 🟢. The details are unknown 🔴.
- **Affiliate fees:** **Unknown** 🔴. Not disclosed.
- **Net read:** Every alignment lever this skill checks is either against the LP or missing.

## 8. Questions for the GP

On the stated terms, the verdict is Pass. These questions matter only if the sponsor materially changes the terms and the deal is re-screened.

**Must-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment." **Already given**: "our expertise is our investment." | `GEN-01` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material", blames the regulator, or a search turns up something they didn't disclose. | `GEN-02` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | "Most deals are still performing"; offers only project-level or GP-level IRR; can't separate realized from unrealized. | `GEN-14`, `GEN-05` |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Deal-by-deal with a high promote and no clawback. **Already given.** Also: "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref under 6% or absent; non-cumulative. | `EQUITY-04`, `EQUITY-05` |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; "the PPM has it" without producing it. | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; no benchmark. | `GEN-06` |
| `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Extension cost not modeled; "rates should be lower by then." | `GEN-10` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market shuts. | `GEN-09` |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | The return of capital requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` |
| `Q-DS-03` | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | "We underwrite conservatively" with nothing to show; even the bear case shows a gain. | `GEN-13` |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't break down the IRR; "real estate always appreciates"; the IRR falls below the pref at a flat exit cap. | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | No unlevered view exists; "leverage is just how the deal works." | `GEN-07` |
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" Ask first what both caps are. | "Cap rates will compress"; no sensitivity offered. | `EQUITY-06` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; "the financials are confidential until you commit." | `GEN-15`, `GEN-12` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones. | `GEN-11` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism instead of submarket data; no supply pipeline acknowledged. | `GEN-18` |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate." | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" Consider escalating: a capital call is the usual result of `GEN-10`. | "Calls as needed" with no notice period; punitive dilution buried in the documents. | — |
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. | `GEN-04` |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. | — |

## 9. Diligence Checklist

Independent verification, still needed only if the deal is re-screened on changed terms:
- **Regulatory and background:** Pull the SEC enforcement record (litigation releases and administrative proceedings) for the named principal. Also check FINRA BrokerCheck, state securities regulators, and court dockets for investor litigation. Run a background check on every principal and key person.
- **PPM and operating agreement:** Read the actual waterfall language: pref, catch-up, when promote is paid on interim and refi distributions, the clawback (none stated), and GP removal and key-person provisions. Read every fee clause, including affiliate fees.
- **Loan documents and lender:** Confirm the index and spread, the cap strike, cap expiry and notional, the 2028 maturity, extension options and their conditions (including any requirement to buy a new cap or meet DSCR or debt-yield tests), and recourse and guarantor terms. Get an independent quote for extending or replacing the cap.
- **Property:** Get the rent roll and T-12 checked against bank statements, an independent appraisal, and rent and sale comps for the submarket. Check the submarket supply pipeline.
- **Track record:** For each current deal, ask LPs in those deals for distribution statements and K-1s, and compare actual distributions with what was projected. Confirm whether any current deal has suspended distributions, made a capital call, or faces its own cap expiry.

## 10. Verdict

**Pass.**

*Screening output only, not investment advice.*

**Reasoning.** The skill's rule: a RED in `03`'s GP-behavior or Structural section, on stated terms no GP answer could cure, is a Pass on the merits. This deal has four:
- `GEN-01`: the sponsor states it is putting in no capital.
- `GEN-02`: a principal was named in a prior SEC action.
- `EQUITY-01` and `EQUITY-02`: an American waterfall with a 50% promote, well above the >30% aggressive threshold in `02`, and no clawback.

These are not disclosure gaps that a document request could fill. They are the deal's terms. On top of them sit `GEN-14` (no realized track record) and `GEN-10` (the rate cap expires about a year before the loan matures), each RED on its own. This is a merits Pass, not "insufficient disclosure."

**Biggest swing factor.** The rate cap expires about Nov 2027, while the loan runs to 2028. That is how this deal could fail: debt service rises once the hedge is gone, distributions stop, and a refinance or sale is forced in 2028 with an upside-only pro forma and no downside plan. The verdict does not depend on that risk. The alignment terms decide it on their own.

**Who it suits.** No passive LP on these terms. Even an investor with a high risk tolerance gets half the profit above the pref going to a GP with no capital at risk, no realized exits, and a regulatory history.

**What would have to be true to re-screen** (all of these, not any one):
- The GP puts in a meaningful cash co-investment on pari-passu terms.
- The SEC matter is fully disclosed and checked independently, and it does not involve investor harm or fraud.
- The promote is cut to 30% or less, above a cumulative pref of at least 6%, with a secured clawback or a structure that pays promote only after LP capital is returned.
- The rate cap is extended or replaced through maturity and paid for, with the cost shown in the projections.
- A real bear case and a flat-exit-cap case show LP capital surviving.
- The track record is restated as realized, net-to-LP results.
