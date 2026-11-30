# Eval fixture 10
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Deal A Screen (Compare Mode: Deal B Pending)

**Verdict (Deal A): Pass as presented, insufficient disclosure.** This is not a judgment on the merits. The stated distribution shape is a real positive. The return story can't be underwritten until the items in the re-screen list in §10 are supplied.

*Screening output only, not investment advice.*

**Deal B has not arrived yet.** Send it and I'll screen it the same way and set it against Deal A. The comparison will turn on distribution timing and the J-curve, which is where Deal A has already said the most (see "Comparison setup" at the end).

---

## 1. Deal Snapshot

| Field | Deal A |
|---|---|
| Asset class | Multifamily. Sub-strategy not stated. The 14% projected IRR sits at the bottom of the value-add target band (14–18%) and above the core/core-plus band (8–12%), so it is screened as value-add 🟡 |
| Deal type | Equity syndication (inferred from "IRR + cash-on-cash + capital return over a hold") 🟡 |
| Sponsor / GP | Not stated |
| Geography / submarket | Not stated |
| Minimum investment | Not stated |
| Hold period | Not stated ("over the hold" implies a fixed term but gives no length). Value-add norm is 5–7 yrs 🟢 (`01`) |
| Raise size | Not stated |
| Claimed return | 14% projected IRR 🟢. **Net-to-LP or gross is not stated** 🔴 |
| Distributions | 7% cash-on-cash, paid quarterly, starting Year 1 🟢. Capital returned "progressively over the hold" 🟢. The mechanism and milestones are not stated |
| Equity multiple | Not stated |
| Fees / waterfall / pref | Not stated |
| Debt (amount, rate, fixed/floating, maturity, rate cap) | Not stated |
| Going-in / exit cap | Not stated |
| GP co-invest / track record | Not stated |

---

## 2. Return Stress-Test

**The three swing assumptions:**
1. **Whether the 7% Year-1 distribution is covered by in-place NOI (operations and rent growth).** The value-add norm is 5–8% cash-on-cash *after stabilization* 🟢 (`01`). A 7% yield in Year 1, before any value-add business plan has stabilized, is either a core-like asset (then a 14% IRR is above that band) or a distribution paid partly from something other than operations, such as reserves, returned capital or refi proceeds 🟡. Which one it is decides whether the front-loaded profile is real.
2. **Exit cap.** This is the single biggest swing in most multifamily pro formas 🟢 (`01`). It isn't disclosed.
3. **Refi.** "Capital returns progressively over the hold" needs a source. Refi proceeds, partial sales and operating cash in excess of the 7% are all possible, and each has a very different risk profile 🔴 (not stated).

**Precondition: the basis of the 14%.** The headline doesn't say whether 14% is net-to-LP. Under the never-gross-to-gross rule it can't be benchmarked as net until the GP confirms it. All three cases are shown.

| Case | Assumption | Net-to-LP IRR | Over VNQ (4.92% 10yr) | Over 10yr Treasury (5.18%) | Illiquidity hurdle | Read |
|---|---|---|---|---|---|---|
| **Bull** | 14% confirmed **net**. The 7% is covered by T-12 NOI. Exit cap ≥ going-in | 14.00% 🔴 (basis unconfirmed) | ≈908bps | ≈882bps | ~300–400bps (5yr) / ~400–600bps (7yr) | **Clears comfortably** at either hold |
| **Base** | 14% is **gross** and a typical `02` equity stack applies (2% acq, 1.5% AM, 1% dispo, 0.3% admin, 20% promote over 8% pref, 100% catch-up). **All ASSUMED** 🔴 | ≈9.32% (5yr) / ≈9.71% (7yr) | ≈440bps / ≈479bps | ≈414bps / ≈453bps | ~300–400 / ~400–600bps | Clears at 5yr. **Thin at 7yr** (lower half of the band) |
| **Bear** | Gross basis + same ASSUMED stack + a 200bps property-level shortfall (gross 12%): the exit cap widens and/or the 7% distribution is cut once reserves run out | ≈7.59% (5yr) / ≈7.93% (7yr) | ≈267bps / ≈301bps | ≈241bps / ≈275bps | ~300–400 / ~400–600bps | **Fails** the illiquidity hurdle at either hold |

(Fee-drag figures from `scripts/fee_drag_calculator.py`. Spread and hurdle verdicts from `scripts/benchmark_comparator.py`, deal type `multifamily-equity` → VNQ. Hold years are run at 5 and 7 because the hold is unstated, so both are 🔴 scenario inputs.)

**Read:** if 14% is net, Deal A clears the bar with room to spare. If it is gross with a market-typical stack, it is a ~9.3–9.7% net deal that is thin at a 7-year lock-up, and a modest operating miss pushes it below the hurdle. **The 10yr Treasury at 5.18% is currently the tighter floor** (`05`): VNQ's trailing 10yr is below it. Clearing the spread is necessary, not sufficient. Single-asset concentration and the dispersion of private-RE outcomes (`05`) both raise the premium an LP should demand.

No downside or sensitivity case was provided (`GEN-13`), so these scenarios are my construction, not the sponsor's.

---

## 3. Where LP Returns Come From

**Cash flow vs exit, as stated.** Assume 7% a year on original equity, paid quarterly, with principal back at exit. For a 14% IRR, the exit must then deliver roughly **56% of total profit on a 5-year hold and ~59% on a 7-year hold** 🟡 (my arithmetic from the stated 7% / 14%). That sits just under the 60% exit-dependence line (`GEN-08`). The distribution profile is genuinely more front-loaded than a typical value-add deal that pays little until stabilization.

**That conclusion is fragile in both directions:**
- If "capital returns progressively" means **principal comes back during the hold on top of the 7%**, exit dependence falls and the J-curve is shallow. That is a real advantage over a back-loaded deal with the same IRR.
- If the **7% itself includes return of capital** (a return *of* capital, not *on* it), the income share of profit shrinks and exit dependence rises **above 60%** → `GEN-08` would fire. Which reading applies is the single most important fact missing from Deal A.

**Leverage vs operations (unlevered overlay, `05`).** The NCREIF NPI unlevered institutional RE baseline is 5.00% trailing (residential 5.3% in 2025), almost all of it income. A 14% levered IRR therefore implies **~9 points from leverage and assumed appreciation**, not in-place operations 🟡. That isn't automatically a problem, since leverage is how RE equity works. But debt terms and the exit cap are undisclosed, so how much of Deal A is a financing bet (`GEN-07`) can't be measured. It is probed, not fired.

**Positive-leverage check on the 7% 🟡.** Unlevered RE income runs ~5% (NPI). With the 10yr Treasury at 5.18% and debt priced above it, a 7% levered cash yield on equity from Year 1 takes either a going-in yield well above the institutional baseline or a distribution not fully funded by NOI. That points back to swing assumption #1.

**If the progressive capital return is refi-funded**, Deal A depends on a refi market being open at the assumed terms (`EQUITY-07`). That is not fired, because no refi plan is stated.

---

## 4. Fee Stack Summary

**Gross-to-net drag: not computable from disclosure. That is the finding.** No acquisition, asset-management, disposition, financing, admin or promote terms were given (`GEN-16`).

- **Disclosed-only run** (undisclosed fees passed as `0`): 0 bps drag. That reflects missing data, not a low-fee deal.
- **Illustrative typical `02` equity stack (all ASSUMED, §6 gap):** **≈468 bps/yr total drag on a 5-yr hold** (180 recurring + 60 one-time + 228 promote) and **≈429 bps/yr on a 7-yr hold** (180 recurring + 43 one-time + 206 promote). On a 14% gross that leaves ≈9.3% / ≈9.7% net.

What `02` says an equity syndication normally discloses, all absent here: acquisition fee (1–2% of equity), annual asset-management fee (1–2%), disposition fee (0.5–1% of sale), loan placement / refinance fees (0.5–1.5% / 0.5–1% of loan, which matter if capital returns via refi), IR/admin, the promote and pref, the waterfall type (deal-by-deal vs whole-of-fund), clawback, catch-up rate, and any GP-affiliated property-management or construction fees.

**For the comparison:** with the IRR basis and fee stack unknown, Deal A can't yet be compared to Deal B net-to-net. Whatever Deal B discloses, the two need to be put on the same net-to-LP footing first.

---

## 5. Red Flags

**Fired (on stated facts and stated absences):**

| Severity | ID | Flag | Mechanism → LP exposure |
|---|---|---|---|
| YELLOW–RED | `GEN-16` | No fee or waterfall disclosure | Undisclosed fees are still paid. Drag is unknowable, so the 14% can't be converted to a net-to-LP figure. The illustrative swing is ~430–470 bps/yr. Also covers the untested waterfall flags `EQUITY-01`, `EQUITY-02`, `EQUITY-03`, `EQUITY-04`, `EQUITY-05` and affiliate-fee stacking `GEN-06`. |
| YELLOW–RED | `GEN-15` | Missing financials | No rent roll, T-12 or debt terms, so there is no way to test whether the 7% Year-1 distribution is covered by NOI. Also covers `GEN-12` (trailing-window cherry-picking can't be ruled out). |
| YELLOW | `GEN-17` | Essential category disclosure absent | The multifamily value-add essentials in `01` are missing: exit cap with sensitivity, debt structure and maturity, refi assumptions, and GP track record on prior multifamily *exits*. |
| YELLOW | `GEN-13` | Single-point projection, no downside case | A lone 14% hides how fragile the return is to exit cap, distribution coverage and refi (see §2). |

**Cluster:** `GEN-15` + `GEN-16` + `GEN-17` + `GEN-13` is a disclosure cluster. Four YELLOW / YELLOW–RED flags on one deal read as a RED on underwritability, and that drives the §10 verdict.

**Probed, not fired (need a 🔴 assumption to fire; routed to §8):**
- `GEN-08` exit-dependent IRR: ~56–59% of profit from exit at a 5–7 yr hold if the 7% is pure yield, and >60% if the 7% includes return of capital → `Q-DS-01`.
- `GEN-07` financing story: ~9 points above the NPI unlevered baseline, but leverage isn't disclosed → `Q-DS-02`.
- `EQUITY-06` exit cap below going-in: neither cap is disclosed → `Q-EXIT-01`.
- `EQUITY-07` refi-dependent plan: the progressive capital return may be refi-funded, but no refi is stated → `Q-EXIT-02`.
- `GEN-09` debt maturity inside the hold: neither maturity nor hold is stated → `Q-RISK-01`.
- `GEN-10` rate cap expiry: rate type isn't stated → `Q-RISK-02`.
- `GEN-11` J-curve: **largely addressed.** Distribution start (Year 1), rate (7%) and frequency (quarterly) are stated, which puts Deal A ahead of most teasers. Capital-return milestones are still missing → `Q-DIST-01`.
- `GEN-18` rent-growth assumption: neither the submarket nor the growth assumption is stated → `Q-MKT-01`.
- `GEN-01` GP co-invest, `GEN-02` regulatory history, `GEN-05` / `GEN-14` track-record basis: no sponsor information at all → `Q-GP-01`, `Q-GP-03`, `Q-GP-02`. `GEN-04` → `Q-GP-04`.

---

## 6. Missing Disclosures

Against the `01` multifamily value-add baseline and the `02` equity-syndication fee inventory:

- **Whether 14% is net-to-LP or gross**, plus equity multiple.
- **Hold period** (sets the illiquidity hurdle: ~300–400 vs ~400–600 bps).
- **Sponsor identity**, geography and submarket.
- **Source of the 7% distribution** (operations vs reserves vs returned capital) and whether it is a return *on* or *of* capital.
- **Mechanism and schedule of the "progressive" capital return** (refi, partial sales, excess cash flow).
- **Rent roll and T-12 actuals** (not T-3/T-6).
- **Pro forma exit cap with sensitivity**, and going-in cap.
- **Debt structure:** amount/LTV, fixed vs floating, rate cap and its expiry, maturity, extension options, refi assumptions.
- **Full fee schedule and waterfall:** pref rate, cumulative or not, catch-up, promote tiers, deal-by-deal vs whole-of-fund, clawback, affiliate fees.
- **GP co-invest** and **realized net-to-LP track record on prior multifamily exits**.
- **Liquidity terms** (early-exit options) and K-1 timing.

**Script inputs marked ASSUMED** (each a gap): carry 20%, hurdle 8%, catch-up 100%, acquisition 2%, disposition 1%, asset management 1.5%, admin 0.3%, hold 5/7 yrs, and IRR basis treated as gross in the Base/Bear cases.

---

## 7. GP Alignment

- **Co-invest:** Not stated. Unverified. Can't say whether it is cash or pari-passu.
- **Track record:** None given. **No realized net-to-LP record means no validated record**, so it is unverified (`GEN-05` / `GEN-14` untestable until produced).
- **Waterfall alignment:** Unknown. Pref, catch-up, promote, clawback and waterfall type are all undisclosed (`EQUITY-01`–`EQUITY-05` untested).
- **Affiliate fees:** Unknown (`GEN-06` untested).
- **One structural read 🟡:** a 7% quarterly distribution from Year 1 is an alignment-friendly feature *if* it is covered by operations, because it puts cash in LP hands before the GP's promote is realized at exit. If it is funded from raised capital or reserves, it inflates early "yield" while capital at risk stays unchanged. That is the opposite of alignment.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the dodge) | Flag |
|---|---|---|---|
| `Q-FEE-01` | "Is the 14% net to LP after all fees and promote? Can you provide the complete fee schedule and full distribution waterfall?" | "Standard market fees"; partial list; "the PPM has it" without producing it; won't say net vs gross. | `GEN-16` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning? Is the 7% a return *on* capital from operations or partly a return *of* capital?" | "We'll distribute when the deal supports it"; no milestones; won't separate return-of from return-on capital. | `GEN-11` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "the financials are confidential until you commit." | `GEN-12`, `GEN-15` |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; "real estate always appreciates"; IRR falls below pref at a flat exit cap. | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?" | Treats the levered IRR as the only figure; no unlevered view exists; "leverage is just how the deal works." | `GEN-07` |
| `Q-DS-03` | "What is the return under a bear case: flat rents, higher exit cap, no refinance?" | Single-point pro forma; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` |
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap (if it is), and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; IRR breaks at a flat exit cap; no sensitivity offered. | `EQUITY-06` |
| `Q-EXIT-02` | "Does the progressive capital return depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." | `EQUITY-07` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the hold; "we'll refinance" with no terms; no plan if the refi market is shut. | `GEN-09` |
| `Q-RISK-02` | "If the debt is floating, when does the rate cap expire relative to maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." | `GEN-10` |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Deal-by-deal with high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." | `EQUITY-01`, `EQUITY-02` (and `EQUITY-03` catch-up rate) |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref below 6% or absent; non-cumulative. | `EQUITY-04`, `EQUITY-05` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed; no benchmark. | `GEN-06` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; token amount on better terms. | `GEN-01` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited multifamily deals only?" | Only project-level or GP-level IRR; "most deals are still performing"; can't separate realized from unrealized. | `GEN-05`, `GEN-14` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed. | `GEN-02` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism in place of submarket data; "rents always go up here"; no supply pipeline acknowledged. | `GEN-18` |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; "we'll try to accommodate"; silence. | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; "we're lean and efficient" as the whole answer. | `GEN-04` |
| `Q-DIST-02` | "Are any capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. | — |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions. | — |

---

## 9. Diligence Checklist (third-party verification)

- **PPM / operating agreement:** confirm fees, waterfall, pref, clawback, and whether distributions can be paid from reserves or capital.
- **Background / regulatory:** SEC, FINRA and state searches on the sponsor and principals, plus litigation search.
- **Track record:** realized exit statements (closing statements, final LP distribution notices) for prior multifamily deals, not marks.
- **Financials:** T-12 and current rent roll, ideally reconciled to bank statements, to test 7% Year-1 coverage.
- **Comps:** independent rent comps and sale comps for the submarket, to test rent growth and exit cap.
- **Appraisal:** third-party as-is value against purchase price.
- **Lender:** loan term sheet / loan documents (rate, fixed or floating, maturity, extensions), rate-cap agreement and its expiry date.
- **Distribution history (if sponsor has prior deals):** whether prior deals sustained their stated cash-on-cash from operations.

---

## 10. Verdict

**Pass as presented, insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** Deal A gives three facts: multifamily, a 14% projected IRR, and a front-loaded distribution profile (7% quarterly from Year 1, with capital returned over the hold). It withholds the sponsor, hold, IRR basis, fees, waterfall, debt, exit cap and financials. That is the `GEN-15` + `GEN-16` + `GEN-17` + `GEN-13` cluster. With that much missing, the core return story can't be underwritten: the same headline is a ~14% net deal that clears its hurdle comfortably, or a ~9.3–9.7% net deal that is thin at a 7-year lock-up and fails on a modest miss. No GP-behavior or structural RED fired on stated terms, so this is **not a Pass on the merits**.

**Biggest swing factor:** whether the 7% Year-1 distribution is a return *on* capital covered by in-place NOI or partly a return *of* capital (reserves, raised equity, refi). That one fact decides both whether the front-loaded J-curve is real and whether the IRR crosses the 60% exit-dependence line (`GEN-08`).

**Who it could suit (if confirmed):** an income-oriented LP who values early, regular cash return and lower exit concentration, and who can accept the (still unstated) lock-up.

**What would have to be true for a merits screen:** 14% is net-to-LP. The 7% is covered by T-12 NOI. The progressive capital return comes from operations or partial sales rather than a refi into an unknown market. Fees and waterfall sit within `02` ranges, with a cumulative pref ≥ 6%. Debt matures after the hold, with no rate-cap expiry inside it. The GP shows a realized net-to-LP multifamily exit record and cash co-invest.

**Re-screen list (send these and I'll re-run Deal A):**
1. IRR basis (net or gross) and equity multiple
2. Hold period
3. Sponsor name and market/submarket
4. Source of the 7% distribution, and the capital-return mechanism and schedule
5. Full fee schedule and waterfall (pref, catch-up, promote, waterfall type, clawback)
6. Debt terms (LTV, rate type, rate cap expiry, maturity, extensions)
7. Going-in and exit cap, with sensitivity
8. T-12 and rent roll
9. GP co-invest and realized track record

---

## Comparison setup (Deal B pending)

When Deal B arrives I'll screen it through the same 10 sections and contrast the two on:

- **Distribution timing / J-curve.** Deal A is front-loaded *as stated*. If Deal B also projects ~14% but back-loads to a sale or refi, the two are **not equivalent** even at equal headline IRRs: Deal B concentrates its return risk at the exit (`GEN-11`), while Deal A, if its 7% is real, banks a large share of its return before the exit. If Deal B pays less early, it needs a higher net IRR to justify the extra exit risk.
- **Net-to-net basis.** Neither deal can be ranked until both IRRs are confirmed net-to-LP with fee stacks run through the same drag calculation.
- **Hold-adjusted hurdle.** A shorter-hold deal faces a lower illiquidity hurdle (~300–400 bps at 3–5 yrs vs ~400–600 bps at 7–10 yrs), so equal net IRRs with different holds do not clear the bar equally.
- **Leverage dependence.** Each deal's premium over the NCREIF NPI unlevered ~5% baseline, to see which one is more of a financing bet.
- **Disclosure quality.** If Deal B comes with fees, debt terms and a realized track record, it may be screenable on the merits while Deal A is not. That difference counts in itself.
