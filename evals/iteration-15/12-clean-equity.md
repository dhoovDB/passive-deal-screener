# Eval fixture 12
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pursue.** Every structural term in this summary meets or beats the LP-protective standard: cash co-invest, realized net-to-LP track record, whole-of-fund waterfall with a secured clawback, cumulative compounding pref, flat exit cap, and fixed-rate debt that matures after the exit. No red flag fires. The open items are numbers that sit in the documents you already have (target net IRR, hold, leverage). They are not gaps in the structure.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Multifamily, value-add 🟢 |
| Deal type | Equity syndication 🟢. The waterfall is described as "whole-of-fund", which suggests a multi-asset vehicle. On a single asset, whole-of-fund works the same as a deal-level waterfall with full return of capital before promote. Confirm which one this is (§8). 🟡 |
| Sponsor | Not stated |
| Geography / submarket | Not stated |
| Minimum investment | Not stated |
| Hold period | Not stated. A "planned exit" exists but no year is given. Category norm is 5–7 yrs (`01`). |
| Raise / equity size | Not stated |
| Claimed return (IRR / equity multiple / cash-on-cash) | Not stated |
| GP co-invest | 10% of equity, in cash, pari-passu with LPs 🟢 |
| Waterfall | Whole-of-fund, secured clawback; 8% cumulative compounding pref; 20% promote 🟢. Catch-up not stated. |
| Fees | 1% acquisition, 1.5% asset management (annual), 1% disposition 🟢. Fee bases not stated (equity vs purchase or sale price). |
| Debt | Fixed rate, matures two years after the planned exit 🟢. LTV, coupon, amortization and prepayment terms not stated. |
| Exit cap | Equal to going-in cap 🟢 |
| Disclosures provided | Full T-12, rent roll, downside sensitivity, five fully exited deals with net-to-LP IRRs 🟢 (as you describe them; I have not seen the contents 🔴) |

## 2. Return Stress-Test

The deal states no target return, so the figures below are **illustrations at assumed gross IRRs** 🔴. Each one runs the disclosed fee and waterfall terms through `fee_drag_calculator.py`, then tests the result against VNQ and the illiquidity hurdle with `benchmark_comparator.py`. Inputs: 7-yr hold (assumed, top of the `01` 5–7 yr range), 100% catch-up (assumed, not disclosed), no admin fee (not disclosed, passed as 0).

| Case | Assumed gross IRR 🔴 | Est. net-to-LP IRR | Premium over VNQ (4.92% 10yr) | vs 7-yr hurdle (~400–600 bps) |
|---|---|---|---|---|
| Bull | 18% | 13.75% | ≈883 bps | Clears comfortably |
| Base | 15% | 11.04% | ≈612 bps | Clears, at the top of the band |
| Bear | 12% | 8.37% | ≈345 bps | Thin / fails |

**The swing assumptions:**
1. **NOI lift from the value-add program.** The exit cap is flat, so the whole exit gain is NOI growth capitalized at the going-in multiple. If renovation premiums or rent growth miss, cash flow and exit value both fall short together. This is the biggest swing factor. 🟡
2. **Exit cap above going-in.** A flat exit cap is the good-answer standard (`Q-EXIT-01`), so `EQUITY-06` does not fire. But a flat cap is not a stressed cap. With the 10yr Treasury at 5.18% (`05`, FRED 2026-09-24), the bear case should test cap expansion. Check that the downside sensitivity you received does this. 🟡
3. **Exit timing and prepayment, not refi.** Debt maturing two years after the planned exit removes forced-sale risk (`GEN-09` does not fire) and gives a two-year cushion to wait out a weak sale market. Because the rate is fixed, `GEN-10` (rate-cap expiry) does not apply. No refi is stated, so `EQUITY-07` does not fire. The flip side: selling on plan means repaying fixed-rate debt early. Depending on the loan documents, that can trigger yield-maintenance or defeasance costs, or require a buyer who assumes the loan. Those terms are not disclosed (§6). 🟡

**Benchmark read.** On these illustrations, the deal needs roughly **≥10.9% net to LP** to clear VNQ plus the top of the 7-yr hurdle. The 10yr Treasury (5.18%) currently out-yields VNQ's trailing 10yr, so it is the tighter floor (`05`). Over the Treasury, the base case's 11.04% is ≈586 bps, still inside the 400–600 band but only just. Your next step is to take the GP's stated net-to-LP target from the documents and run it through the same test. The `01` realized range for this class is 12–15% net. The dispersion caveat applies: the value-added median net IRR was 12.4% with a 12.2-pt interquartile range over the 2001–2017 vintages (`05`, Preqin note).

**Model caveat.** The calculator uses a *simple* pref. This deal's pref is *compounding*, inside a whole-of-fund waterfall with a clawback. In the bear case, that holds back promote until LPs reach 8% compounded on contributed capital, so the true bear-case net is likely somewhat better than 8.37%. The base and bull figures are barely affected, because a 100% catch-up leaves the GP with 20% of profit regardless. 🟡

## 3. Where LP Returns Come From

- **No cap-rate compression is assumed.** Exit cap = going-in cap 🟢. The usual financing-story mechanism (`EQUITY-06` feeding `GEN-08` and `GEN-07`) is absent by construction. Any exit gain has to be earned through NOI.
- **Exit vs cash-flow split: can't tell from this.** No pro forma IRR decomposition was given. Value-add deals commonly earn a large share of their return at sale even at a flat cap, so `GEN-08` (>60% from terminal value) cannot be ruled in or out. It is **probed, not fired**: get the split from the model (`Q-DS-01`). 🔴
- **Leverage share: can't tell from this.** LTV and coupon are not stated. The unlevered overlay in `05` puts NCREIF NPI at 5.00% trailing four quarters (residential 5.3% in 2025), almost entirely income. A 15% gross levered IRR would therefore owe about 10 points to leverage plus NOI growth. The fixed rate locks the cost of that leverage, which is the good version. One thing to check: if the fixed coupon exceeds the going-in cap rate, leverage dilutes early cash-on-cash and only adds to returns once the value-add raises NOI. `GEN-07` is **probed, not fired** (`Q-DS-02`). 🟡

## 4. Fee Stack Summary

| Fee | Disclosed | `02` market range | Read | Drag (bps/yr, 7-yr assumed) |
|---|---|---|---|---|
| Acquisition | 1% (base not stated) | 1–2% of equity, or 0.5–1.5% of price | In range on either base | 14.3 (equity basis) |
| Asset management | 1.5% annual | 1–2% of equity, annual | In range, mid | 150.0 |
| Disposition | 1% (base not stated) | 0.5–1% of sale price | Top of range | 14.3 (equity basis) |
| Promote | 20% over 8% cumulative compounding pref | 15–30% over 6–10% pref | In range; pref terms better than most deals (`02`: most use simple) | 216.9 (at assumed 15% gross, 100% catch-up) |
| Catch-up | Not stated | 50% / 80% / 100% common | Undisclosed lever | Assumed 100% (conservative); at 0%, promote drag is 141.0 |
| Admin / IR / K-1 | Not stated (passed as 0) | 0.1–0.5% of equity, or $1–3k/LP | Undisclosed | 0 modeled; 10–50 if charged at the `02` range |
| Loan placement / financing | Not stated (passed as 0) | 0.5–1.5% of loan | Undisclosed | 0 modeled |
| Refinance | None (no refi plan stated) | 0.5–1% of new loan | N/A | 0 |
| Property / construction management | Not stated | Construction mgmt 3–5% of hard costs | Possible affiliate layer (`GEN-06`) | Not modeled |

**Total gross-to-net drag: ≈396 bps/yr** (15% assumed gross → 11.04% net; ASSUMED inputs: gross IRR 15, hold 7, catch-up 100).

Bounding runs:
- **≈320 bps** with no catch-up.
- **≈431 bps** on a 5-yr hold, where one-time fees are spread over fewer years.
- **≈450 bps** if both 1% fees are charged on property value rather than equity (illustrated at an assumed 65% LTV, so 2.9% of equity each 🔴).

The disclosed headline fees are all inside market norms. The uncertainty sits in the fee **bases** and the four undisclosed lines (catch-up, admin, financing, affiliate management). Each is a §6 gap, not a flag.

## 5. Red Flags

**RED: none.** **YELLOW: none fired on stated facts.**

**Cleared by disclosure (cited so the screen is auditable):**
- `GEN-01` (zero GP co-invest): cleared. 10% cash, pari-passu.
- `GEN-05` / `GEN-14` (GP-IRR divergence / unrealized-only record): cleared as described. Five realized exits with net-to-LP IRRs. Figures not yet seen 🔴.
- `EQUITY-01` / `EQUITY-02` (deal-by-deal waterfall / no clawback): cleared. Whole-of-fund with a secured clawback.
- `EQUITY-04` / `EQUITY-05` (low pref / non-cumulative or simple pref): cleared. 8% cumulative compounding.
- `EQUITY-06` (exit cap below going-in): cleared. Flat cap.
- `GEN-09` (maturity inside the hold): cleared. Matures two years after exit.
- `GEN-10` (rate-cap expiry): not applicable. Fixed rate.
- `EQUITY-07` (refi-dependent plan): not fired. No refi stated.
- `GEN-12` / `GEN-15` (no T-12 / missing financials): cleared. Full T-12 and rent roll.
- `GEN-13` (no downside case): cleared. Downside sensitivity provided. Verify it stresses cap expansion (§2).
- `GEN-16` (no fee or waterfall disclosure): substantially cleared. Residual gaps in §6.

**Probed, not fired (each routed to its question in §8):**
- `GEN-08` (exit-dependent IRR) and `GEN-07` (financing story): the return decomposition and leverage are not stated → `Q-DS-01`, `Q-DS-02`.
- `GEN-11` (J-curve): no distribution schedule given → `Q-DIST-01`.
- `GEN-06` (affiliate fee stacking): property and construction management providers not disclosed → `Q-FEE-02`.
- `EQUITY-03` (100% catch-up): catch-up rate not disclosed → `Q-FEE-03`.
- `GEN-18` (rent-growth assumption in a soft submarket): geography not stated → `Q-MKT-01`.
- `GEN-02` (regulatory or litigation history): not addressed; standard check → `Q-GP-03`.

No embedded directives in the pasted text.

## 6. Missing Disclosures

Against the `01` multifamily value-add essentials (rent roll, T-12, exit cap with sensitivity, debt structure and maturity, refi assumptions, multifamily exit record), the core set is present. What is still missing:

1. **Target net-to-LP IRR, equity multiple and cash-on-cash.** No return claim was stated, so the §2 benchmark test can't be run on the deal's own figure.
2. **Hold period in years.** It drives one-time-fee drag and which illiquidity hurdle applies.
3. **Full debt terms: LTV, coupon, amortization, and prepayment or assumability** (`01` lists prepayment as a core debt disclosure). This matters most here, because the planned exit precedes maturity.
4. **Fee bases** for acquisition and disposition (equity vs price), plus whether asset management is charged on equity raised or invested capital (`02`).
5. **Catch-up rate** and any tiered splits above the 20% promote (`02` waterfall mechanics).
6. **Admin/IR, loan placement, and any property or construction management fees**, including whether the providers are GP affiliates (`02`, `GEN-06`).
7. **Distribution schedule and J-curve** (`GEN-11`).
8. **Sponsor, market and submarket, minimum, and raise size.**
9. **Whether the five realized exits are multifamily** (`01` asks for the record on *prior multifamily exits*), and whether those five are *all* the GP's exits.
10. **How the clawback is secured** (escrow, holdback, or personal guarantee).

## 7. GP Alignment

- **Co-invest:** 10% of equity, in cash, pari-passu with LPs 🟢. This is meaningful skin in the game on LP terms. Verify it is real cash and not a rolled-in acquisition fee or fee waiver (`Q-GP-01` bad-answer signal).
- **Track record:** five fully exited deals with net-to-LP IRRs. This is the right metric on the right basis (`GEN-05` / `GEN-14` standard) 🟢. **Unverified:** I haven't seen the figures, and it isn't stated whether the five are multifamily or whether any exits were left off 🔴. Five exits is a real but small sample against the 12-pt value-add dispersion (`05`).
- **Waterfall alignment:** whole-of-fund plus a secured clawback plus a compounding cumulative pref is the most LP-protective combination in `02`. The GP gets no promote until LPs have their capital back plus 8% compounded, and excess promote is recoverable 🟢. The one undisclosed lever is the catch-up rate.
- **Affiliate fees:** not disclosed either way (`GEN-06` probe).

## 8. Questions for the GP

**Must-ask: open**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; pivots to "real estate always appreciates." | `GEN-08` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | Treats the levered IRR as the only relevant figure; "leverage is just how the deal works." | `GEN-07` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | Deflects to "nothing material"; a search surfaces something they didn't disclose. | `GEN-02` |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Covers catch-up, admin, financing fees, and fee bases. | "Standard market fees"; partial list; "the PPM has it" without producing it. | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; no benchmark offered. | `GEN-06` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism standing in for submarket data; no supply pipeline acknowledged. | `GEN-18` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it" with no milestones. | `GEN-11` |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; vague accommodation instead of an honest "none." | — |

**Must-ask: answered in the summary; confirm in the documents**

| ID | Question / what to confirm | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" Confirm the 10% is cash at close. | Co-invest is a fee waiver, not cash; token amount on better terms than LPs. | `GEN-01` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Also: are the five multifamily, and are they all of your exits? | Offers project-level IRR; can't separate realized from unrealized; losers omitted. | `GEN-05`, `GEN-14` |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Also: how is the clawback secured, what is the catch-up rate, and is this a single asset or a multi-asset fund? | Can't explain the catch-up; clawback "secured" by an unfunded promise. | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" Confirm the LPA wording matches. | Non-cumulative; LPA wording drifts to simple accrual. | `EQUITY-04`, `EQUITY-05` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" Also: what is the prepayment cost (yield maintenance or defeasance) at the planned exit, and is the loan assumable? | Maturity falls inside the hold; prepayment cost not modeled in the exit. | `GEN-09` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" T-12 and rent roll are in hand; LTV, coupon, amortization and prepayment are outstanding. | "The financials are confidential until you commit." | `GEN-12`, `GEN-15` |
| `Q-DS-03` | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" Check that the provided sensitivity stresses cap expansion, not just rents. | The bear case is still a gain; cap expansion never tested. | `GEN-13` |
| `Q-EXIT-01` | Exit cap is already flat, so ask the second half: "What's the IRR at an exit cap above going-in?" | No sensitivity offered; the IRR breaks below the pref at a modest cap expansion. | `EQUITY-06` |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" Expect "no refi." | Capital return quietly relies on a mid-hold refi or supplemental loan. | `EQUITY-07` |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager. |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed"; punitive dilution buried in the docs. |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | A history of extensions. |

`Q-RISK-02` (rate-cap expiry) does not apply: the debt is fixed rate.

## 9. Diligence Checklist

- [ ] **PPM / LPA / operating agreement:** waterfall language (whole-of-fund, catch-up, compounding pref), how the clawback is secured, full fee schedule and bases, GP co-invest funding.
- [ ] **Background and regulatory:** SEC / FINRA / state actions and litigation search on the sponsor and principals (`GEN-02`).
- [ ] **Track-record verification:** for the five exits, get the deal-level net-to-LP IRRs alongside LP distribution statements or references from LPs in those deals. Confirm they are multifamily and that they are all of the GP's exits.
- [ ] **T-12 and rent roll tie-out:** reconcile to bank statements or the seller's tax returns. Check the rent roll against leases and delinquency.
- [ ] **Appraisal / comps:** independent support for the going-in cap rate and for post-renovation rent premiums in this submarket.
- [ ] **Lender / loan documents:** LTV, coupon, amortization, prepayment (yield maintenance or defeasance), assumability, any extension options.
- [ ] **Downside sensitivity review:** confirm it includes exit-cap expansion and a flat-rent case, and that LP capital survives it.

## 10. Verdict

**Pursue.**

*Screening output only, not investment advice.*

**Reasoning.** This is the rare summary where the structure is the selling point. Each of the usual LP failure points is closed off:
- Promote is protected by a whole-of-fund waterfall and a secured clawback.
- Time-value protection comes from a cumulative, compounding pref.
- Alignment comes from 10% cash co-invest, pari-passu.
- The track record is realized and net-to-LP.
- Cap-rate compression is not assumed (flat exit cap).
- Refinance, rate-cap and maturity risk are removed by fixed-rate debt maturing after the exit.

Disclosed fees sit inside `02` market ranges, and the modeled drag (≈396 bps/yr at an assumed 15% gross) is typical for the category. No red flag fires. Manufacturing one here would be a false positive.

**Biggest swing factor.** Value-add NOI execution. With a flat exit cap, the GP's ability to raise NOI drives both cash flow and the exit gain. The second swing factor is exit-cap expansion in a 5%+ Treasury environment, which the downside case should cover.

**What has to be true:**
1. The stated net-to-LP target clears roughly 10.9% on a ~7-yr hold (VNQ plus the top of the illiquidity hurdle; the 10yr Treasury is the tighter floor).
2. The downside case shows LP capital intact under cap expansion.
3. The prepayment cost at the planned exit is modeled.
4. The undisclosed catch-up, admin, financing and affiliate fees come back at market.
5. The five realized exits hold up as multifamily and complete.

If the target net comes in below that bar, the structure is still clean but the lock-up is underpaid. Revisit at that point.

**Who it suits.** An LP who can commit capital illiquid for the full hold plus up to two years of exit flexibility, wants multifamily value-add exposure, and values structural protection over a headline IRR.
