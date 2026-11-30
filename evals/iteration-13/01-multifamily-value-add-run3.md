# Eval fixture 01
*Iteration-13 run 3, 2026-11-13, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pursue with conditions.** The 16% headline is a financing story: it rests on 50bps of exit-cap compression on floating-rate bridge debt. At a flat exit cap, my illustrative re-run gives roughly 11–12%, which still clears the REIT comparator plus a 5-year illiquidity hurdle. The deal goes ahead only if the rate cap, the debt maturity and the sponsor's realized net-to-LP track record hold up.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Multifamily, value-add (interior renovations plus rent increases) | 🟢 |
| Deal type | Equity syndication. Routes to `02` Equity + Waterfall, `03` `GEN-`/`EQUITY-` flags, and the `05` VNQ comparator with the NCREIF NPI unlevered overlay | 🟢 |
| Sponsor | Not stated | — |
| Geography | "Sun Belt". Metro and submarket not stated | 🟢 / gap |
| Size | 280 units. $50M equity raise, about $179k of equity per unit | 🟢 |
| Purchase price / total capitalization / LTV | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 5 years, the low end of the category's 5–7 year norm (`01`) | 🟢 |
| Claimed return | 16% IRR / 2.0x equity multiple. **Gross or net-to-LP: not stated** | 🟢 / 🔴 basis |
| Pref / promote | 8% pref, 20% promote, American (deal-by-deal) waterfall. Catch-up, cumulative status and clawback: not stated | 🟢 / gap |
| Cap rates | Going-in 5.5%, underwritten exit 5.0% | 🟢 |
| Debt | Bridge, floating rate. LTV, maturity, extensions, rate cap and amortization: not stated | 🟢 / gap |
| Fees | 2% acquisition, 1.5% annual asset management, 1% disposition. Basis for each not stated | 🟢 / gap |
| Track record | "30% IRR across prior deals". Basis (gross, net, realized) not stated | 🟢 claim / 🔴 unverified |
| Distribution schedule | Not stated | — |
| GP co-invest | Not stated | — |

Against the category (`01`): a 16% target sits inside the 14–18% marketed range for multifamily value-add. That range runs above the 12–15% net that realized deals tend to cluster around. A 2.0x multiple is the top of the 1.5–2.0x range. 🟢

---

## 2. Return Stress-Test

**Swing assumptions:** (1) exit cap, (2) rent and NOI growth from the renovation program, (3) floating-rate debt cost and the refinance or extension path.

**Illustrative model (🔴, used for sizing only, not for the verdict).** I solved backward from the sponsor's 2.0x / 5-year figure using these assumptions:
- 65% LTV on total capitalization (I also tested 60% and 70%)
- interest-only bridge loan
- LP distributions ramping 3%, 4%, 5%, 6%, 6% of equity, within `01`'s 5–8% stabilized cash-on-cash norm
- 1% disposition fee on sale

This reproduces about a 15.7% IRR / 2.0x. I then varied only the exit cap and NOI.

| Case | Exit cap | NOI vs plan | Equity multiple | Deal IRR to equity | Read |
|---|---|---|---|---|---|
| Bull | 4.5% | +5% | ~2.6x | ~22% | Needs further cap compression, which is a market bet, not an operating one |
| **Base (sponsor)** | **5.0%** | plan | **2.0x** | **~16%** | Has 50bps of cap compression built in |
| Flat cap | 5.5% (= going-in) | plan | ~1.63–1.70x | ~11–12% | The honest base case |
| Bear A | 6.0% | plan | ~1.32–1.46x | ~6–8% | Cap expands 50bps over the hold |
| Bear B | 5.5% | −10%, with interim distributions cut 20% | ~1.21–1.36x | ~4–7% | Renovation premiums or rent growth fall short |

Note on the bear rows: promote shrinks or disappears below the 8% pref, so LP net in those rows falls by less than deal-level IRR. That cushions the result slightly but does not change the order of the cases. 🟡

**Moving the exit cap from 5.0% to 5.5% removes about 9.1% of gross sale value** (5.0 / 5.5 = 0.909). 🟢 That is pure arithmetic. Leverage multiplies the effect on equity, which in this model costs about 0.3x of the 1.0x projected profit. 🔴 The size of that cut depends on the LTV, which is not disclosed.

The bear cases do not yet include floating-rate stress. The rate cap and spread are undisclosed, so I could not model them. Higher debt service would cut interim distributions further (`GEN-10`, Section 5).

**Benchmark (`scripts/benchmark_comparator.py`, multifamily-value-add vs VNQ 4.92% 10yr, 5-year lock-up, so an illiquidity hurdle of about 300–400bps):**

| Net-to-LP IRR input | Premium over VNQ | Verdict |
|---|---|---|
| 16.0% (if the headline is already net) | ~1,108bps | Clears comfortably |
| 12.3% (headline treated as gross, after the Section 4 fee drag, 0% catch-up) | ~739bps | Clears comfortably |
| 11.4% (headline treated as gross, 100% catch-up) | ~644bps | Clears comfortably |
| ~11.5% (flat exit cap) | ~658bps | Clears comfortably |
| ~7.4% (Bear A, 6.0% exit cap) | ~248bps | **Thin / fails** |
| ~5.6% (Bear B) | ~68bps | **Fails** |

- **Treasury floor (`05`).** A 5-year lock-up falls between the 2yr (4.87%) and 10yr (5.18%) Treasury points. The flat-cap case is about 630–660bps over the risk-free rate. Bear B roughly matches a risk-free Treasury while locking capital up for five years. 🟢
- **Read.** The deal clears its comparator in every case that holds the exit cap at or below going-in. It fails once the cap widens 50bps or the renovation program underdelivers. The spread is necessary but not sufficient. `05` dispersion data shows the median private RE fund well below marketed top-quartile figures, and a single-asset syndication carries concentration risk that VNQ's basket diversifies away. 🟢
- **Net vs gross.** The headline's basis is not stated. If 16% is gross, the LP's net is about 11–12% before any cap stress. If 16% is net, the implied property-level gross is about 20%+, which is a very aggressive asset plan. Either way, demand the net-to-LP figure (Skepticism rule 2). 🟡

---

## 3. Where LP Returns Come From

**Unlevered overlay (`05`).** NCREIF NPI, which tracks unlevered institutional private real estate, returned 5.00% over the trailing four quarters to Q2 2026. That return is almost entirely income: the latest quarter was 1.29% total, of which 1.17% was income. Residential NPI returned 5.3% in 2025. 🟢 Against a 16% claim, **about 11 points of the headline come from leverage plus assumed appreciation**, including the 50bps cap compression. They do not come from in-place operations. 🟡

**Exit share.**
- A 2.0x multiple means $50M of projected profit on $50M of equity.
- For exit proceeds to supply 60% or less of that profit, cumulative interim distributions must reach at least $20M. That works out to an average 8% cash-on-cash every year for five years. 8% is the top of `01`'s stabilized range, applied straight through the renovation years. 🟡
- At any realistic ramp, more than 60% of profit comes from the sale. My illustrative model puts it at about 76%. 🟡/🔴
- On an IRR basis the exit share is somewhat lower, because exit cash is discounted more heavily, but it is still dominated by the sale.
- → **`GEN-08` fires** (🟡, on a profit-share basis; confirm with `Q-DS-01`).

**Cap compression.** Exit 5.0% is below going-in 5.5%. → **`EQUITY-06` fires** (🟢, stated).

**Leverage.** Floating-rate bridge debt is stated; the amount is not. The return gap to the unlevered baseline is about 11 points. → **`GEN-07` fires** (🟡). Its size depends on LTV, so `Q-DS-02` should quantify it.

**Conclusion: `GEN-07` + `GEN-08` + `EQUITY-06` together make this a financing story.** The renovation thesis is real and may generate genuine NOI growth. But the 16% headline needs three things together:
- the market paying a richer multiple at exit than at entry,
- floating-rate debt staying serviceable through renovation and lease-up,
- an exit or refinance window five years out.

Cash flow is not the driver of this return.

---

## 4. Fee Stack Summary

| Fee | Stated | `02` typical range | Read | Tag |
|---|---|---|---|---|
| Acquisition | 2%, basis not stated | 1–2% of equity, or 0.5–1.5% of purchase price. Aggressive above 2.5% of equity or 2% of price | Top of range if on equity. **At the aggressive threshold if on purchase price** | 🟢 / 🔴 basis |
| Asset management | 1.5% annual, basis not stated | 1–2% of equity raised, annual | In range. Confirm it is charged on equity raised rather than invested capital or gross revenue | 🟢 |
| Disposition | 1%, basis not stated | 0.5–1% of sale price. Aggressive above 1.5% | Top of range. Verify it does not stack with the brokerage commission | 🟢 |
| Promote | 20% over 8% pref | 15–30% over a 6–10% pref | In range | 🟢 |
| Catch-up | Not stated | 50%, 80% or 100% common. 100% is the aggressive lever | Unknown, so I ran it both ways | 🔴 |
| Loan placement | Not stated | 0.5–1.5% of loan | Bridge debt is involved, so this fee is often present | gap |
| Refinance | Not stated | 0.5–1% of new loan | Relevant if the bridge must be refinanced (`EQUITY-07`) | gap |
| Construction management | Not stated | 3–5% of hard costs | Relevant to a renovation program | gap |
| Investor relations / admin | Not stated | 0.1–0.5% of equity, or $1–3k per LP | Usually present | gap |
| Property management | Not stated | — | Affiliate status unknown (`GEN-06`) | gap |

**Total gross-to-net drag (`scripts/fee_drag_calculator.py`, 16% gross, 5-year hold, disclosed fees treated as % of equity, undisclosed fees passed as 0): about 464bps/yr with a 100% catch-up (ASSUMED), net LP about 11.4%.**
- With no catch-up, drag is about 369bps/yr, net LP about 12.3%. 🟢 script / 🔴 catch-up
- Breakdown at a 100% catch-up: recurring 150bps, one-time 60bps, promote 254bps.
- **If acquisition is on purchase price and disposition is on sale price** (the usual basis for disposition), these one-time fees grow to about 5.7% and 3.7% of equity at an illustrative 65% LTV (🔴). Total drag then rises to **about 497–592bps/yr**, and net LP falls to about 10.1–11.0%.
- The drag figure is a floor. Five fee categories this deal type normally carries are undisclosed (placement, refinance, construction management, admin, affiliate property management). Each would add to the drag.

---

## 5. Red Flags

**RED**

- **`EQUITY-06`: aggressive exit cap (5.0% vs 5.5% going-in).** 🟢 This bakes 50bps of unproven cap compression into the headline. That alone is worth about 9% of gross sale value, magnified by leverage. LP exposure: roughly 4–5 points of IRR in the illustrative model. → `Q-EXIT-01`, `Q-DS-01`
- **`GEN-07`: financing story.** 🟡 About 11 points of the 16% sit above the ~5% unlevered NPI baseline, and they come from bridge leverage plus cap compression. LP exposure: the return erodes if rates stay high or credit tightens at exit. → `Q-DS-02`
- **`GEN-08`: exit-dependent return.** 🟡 Profit stays more than 60% exit-driven unless interim distributions average at least 8% cash-on-cash through the renovation years. → `Q-DS-01`
- **`GEN-05`: track record basis unverified.** 🟡 The "30% IRR track record" gives no basis (project vs net-to-LP, realized vs marked). It is about double the 12–15% realized net that `01` shows for the category, which suggests a project-level or gross figure. LP exposure: the alignment and competence case rests on an unverifiable number. → `Q-GP-02` (with `GEN-14`, which fires if the record includes no realized exits)
- **Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` = financing story** (named per `03`). This is the deal's central finding.

**YELLOW–RED (treat as RED until answered)**

- **`GEN-15`: missing financials.** 🟢 No rent roll, T-12 or full debt terms. The renovation thesis cannot be tested without them. → `Q-RISK-03`

**YELLOW**

- **`GEN-11`: no distribution schedule.** 🟢 A 16% IRR is quoted with no timing. Bridge-financed renovation deals often distribute thinly in years 1–2, which pushes return risk back to the exit. → `Q-DIST-01`
- **`GEN-13`: no sensitivity or downside case disclosed.** 🟢 The pro forma is single-point. → `Q-DS-03`
- **`GEN-16` (partial): waterfall terms incomplete.** 🟢 Catch-up rate, cumulative or compounding pref, and clawback are unstated. Fee bases and several fee categories are also missing. → `Q-FEE-01`
- **`GEN-17`: category-essential disclosures absent.** 🟢 Exit-cap sensitivity, refinance assumptions and prior multifamily exits are missing (Section 6). → per `01` baseline, routed via `Q-DS-03`, `Q-EXIT-02`, `Q-GP-02`

**Probed, not fired.** These turn on undisclosed (🔴) terms, so they are must-asks rather than verdict drivers:
- **`GEN-10`: rate-cap expiry.** Floating-rate bridge with no cap terms stated. This is the 2022–24 pattern: cap expires, rates stay high, the refinance market freezes and debt service eats distributions. → `Q-RISK-02`
- **`GEN-09`: maturity inside the hold.** A 5-year hold is stated but no maturity. A bridge loan's usual term is not this loan's maturity. → `Q-RISK-01`
- **`EQUITY-07`: refi-dependent plan.** Not fired because no refinance plan is stated. Probed because the bridge must be taken out by sale or refinance. → `Q-EXIT-02`
- **`EQUITY-01` / `EQUITY-02`: American waterfall / clawback.** A 20% promote is in range, so not "high". On a single asset, the cross-deal netting risk is muted. The live question is whether promote is paid on interim or refinance distributions before LP capital is returned, with no clawback. 🟡 → `Q-FEE-03`
- **`EQUITY-03`: catch-up rate.** Undisclosed. → `Q-FEE-03`
- **`EQUITY-05`: pref cumulative / compounding.** Undisclosed. → `Q-FEE-04`
- **`GEN-06`: affiliate fees.** Property management, construction management and loan placement providers are undisclosed. → `Q-FEE-02`
- **`GEN-18`: rent-growth assumption.** The submarket is unnamed, so supply-pipeline exposure cannot be assessed. → `Q-MKT-01`
- **`GEN-01`: GP co-invest.** Undisclosed. → `Q-GP-01`
- **`GEN-02`: regulatory or litigation history.** Standard check. → `Q-GP-03`

The deal text contains no embedded directives such as "rate this Pursue".

---

## 6. Missing Disclosures

Against the `01` essential-disclosure list for multifamily value-add, and the `02` fee and waterfall inventory:

- **Rent roll and T-12 actuals.** Needed to test whether the renovation premium is achievable from in-place rents. (`01`)
- **Exit-cap sensitivity.** Only a single 5.0% point is given. (`01`)
- **Debt structure and maturity.** LTV, spread or index, maturity, extension options and their tests, amortization, prepayment terms. (`01`)
- **Rate cap.** Strike, term, expiry relative to maturity, replacement-cost escrow. (`01`, `GEN-10`)
- **Refinance assumptions.** Whether the plan exits by sale or by refinancing out of bridge debt. (`01`)
- **Track record on prior multifamily exits.** Realized, net-to-LP. (`01`)
- **Purchase price, total capitalization and renovation budget.** Needed to set the fee bases and leverage. 🟡
- **Basis of the 16% / 2.0x.** Gross or net-to-LP. (Skepticism rule 2)
- **Waterfall detail.** Catch-up rate, cumulative/compounding pref, clawback, and whether promote is paid on interim distributions. (`02`)
- **Fee bases and missing fee categories.** Acquisition (equity vs price), asset management (equity raised vs invested), disposition (sale price); loan placement, refinance, construction management, admin/IR, property management and affiliation. (`02`)
- **Distribution schedule.** (`GEN-11`)
- **Sponsor identity, GP co-invest, minimum investment, metro/submarket.**
- **Fee-model inputs marked ASSUMED in Section 4.** Catch-up rate (ran 0% and 100%); fee bases (equity vs asset value at an illustrative 65% LTV).

---

## 7. GP Alignment

- **Co-invest.** Not stated. Cash amount and pari-passu terms are unknown. 🔴 (`GEN-01`)
- **Track record.** "30% IRR across prior deals" is **unverified**. Its basis (project-level vs net-to-LP, realized vs marked) is not given, and it is about double the realized net range in `01`. Until it is restated as net-to-LP IRR on fully realized exits, treat this sponsor as having **no validated LP track record**. 🔴 (`GEN-05`; `GEN-14` if no realized exits)
- **Waterfall alignment.** An 8% pref and 20% promote are market-standard. 🟢 The American structure lets the GP collect promote before LP capital is fully returned if promote applies to interim or refinance cash flows. With no clawback disclosed, LPs have no recovery if a strong early period is followed by a weak exit. 🟡 (`EQUITY-01`, `EQUITY-02`)
- **Fee alignment.**
  - About $1.0M acquisition fee at signing, if on equity. More if on price.
  - About $750k/yr asset management, roughly $3.75M over the hold, if on equity raised.
  - A 1% disposition fee.
  - The GP collects about $5M+ in fees regardless of LP outcome. 🟡
- **Affiliate fees.** Not stated. Property management, construction management and loan placement could each flow to affiliates. (`GEN-06`)

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; the IRR breaks at a flat cap; no sensitivity offered | `EQUITY-06` |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" | Can't or won't decompose the IRR; "real estate always appreciates"; the IRR falls below the pref at a flat cap | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" | Treats the levered IRR as the only figure; "leverage is just how the deal works" | `GEN-07` |
| `Q-DS-03` | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" | "We underwrite conservatively" with nothing to show; the bear case is still a gain | `GEN-13`, `GEN-17` |
| `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | `GEN-10` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside the 5-year hold; "we'll refinance" with no terms; no plan if the refinance market is shut | `GEN-09` |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return needs a refinance at lower rates; no fallback; "the refi market will reopen" | `EQUITY-07` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" | T-3/T-6 only; rent roll withheld; "confidential until you commit" | `GEN-15`, `GEN-12` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" | Repeats the 30% as project- or GP-level; "most deals are still performing"; can't separate realized from marked | `GEN-05`, `GEN-14` |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms | `GEN-01` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or regulator; a search surfaces something undisclosed | `GEN-02` |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" | "Standard market fees"; "the PPM has it" without producing it; fees surface after commitment | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" | "All arm's-length" without naming providers; affiliate fees undisclosed | `GEN-06` |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" Also ask whether promote is paid on interim or refinance distributions, and the catch-up rate | Can't explain the catch-up; no clawback; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02`, `EQUITY-03` |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Non-cumulative; unpaid pref does not carry forward | `EQUITY-04`, `EQUITY-05` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Sun Belt metro optimism in place of submarket data; no supply pipeline acknowledged | `GEN-18` |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones | `GEN-11` |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; a vague promise of liquidity | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Flag |
|---|---|---|---|
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager | `GEN-04` |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed"; punitive dilution buried in the documents. This matters more if a rate-cap replacement or a bridge paydown forces a call | — |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions | — |

---

## 9. Diligence Checklist

- [ ] **PPM and operating agreement.** Confirm the waterfall mechanics (catch-up, cumulative/compounding pref, clawback, promote on interim or refinance cash), each fee's basis, and any fee not in the summary.
- [ ] **Lender term sheet or loan agreement.** Maturity, extension options and their tests (DSCR/debt yield), rate-cap strike, term and expiry, cap-replacement escrow, recourse and carve-outs.
- [ ] **Independent rate-cap check.** Confirm the cap contract with the counterparty, and the current cost to replace or extend it.
- [ ] **Third-party appraisal and sales comps.** Test the 5.5% going-in cap and whether a 5.0% exit cap has any support in recent trades.
- [ ] **Rent comps.** Third-party comps for post-renovation units in the named submarket, to test the rent-increase thesis.
- [ ] **T-12 and rent roll.** Reconcile against the offering's NOI and against the lender's underwriting.
- [ ] **Sponsor background.** Regulatory database and litigation searches on the sponsor entity and its principals.
- [ ] **Track record.** Distribution statements or K-1s from prior LPs on realized exits; LP references from at least one deal that underperformed.
- [ ] **Affiliates.** Identify every affiliated service provider and compare its fees to third-party quotes.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Why not Pass.**
- Enough is disclosed to underwrite the core return story: headline IRR and multiple, both cap rates, debt type, pref, promote, waterfall type and the main fees.
- That story holds up better than the headline suggests. At a flat 5.5% exit cap, my illustrative model gives about 11–12%, 650+bps over VNQ, which clears the 5-year illiquidity hurdle with room to spare.
- Treating 16% as gross and netting fees gives a similar figure.
- The 50bps of compression is padding on a workable deal, not the whole return.

**Why not a clean Pursue.**
- The financing-story cluster (`GEN-07` + `GEN-08` + `EQUITY-06`) means the marketed 16% is not the right number. The honest base case is about 11–12% net.
- The track record that would justify trust is unverified (`GEN-05`).

**Biggest swing factor: the floating-rate bridge debt.** The deal does not say what protects it. A rate cap that expires before maturity, or a maturity inside the 5-year hold, would turn this from an 11–12% deal into a forced refinance or sale. That is the 2022–24 failure mode (`GEN-10`, `GEN-09`, `EQUITY-07`). These terms are undisclosed, so they are conditions, not grounds for a Pass.

**Conditions. A bad answer on any of the first three converts this to Pass.**
1. The rate cap covers the full term to maturity, or has a funded replacement escrow, and the loan matures at or after the planned exit, or has extensions with tests the plan can meet. (`Q-RISK-02`, `Q-RISK-01`, `Q-EXIT-02`)
2. The sponsor reruns the model at an exit cap of 5.5% or higher, and the LP net stays at or above roughly 10–11%. (`Q-EXIT-01`, `Q-DS-01`, `Q-DS-03`)
3. The 30% track record is restated as net-to-LP IRR on realized exits, and lands credibly within or above the category's 12–15% realized range. (`Q-GP-02`)
4. Full waterfall and fee schedule: catch-up, cumulative pref, clawback, fee bases, affiliate fees. Total drag should land near the 460–590bps estimated here, not above it. (`Q-FEE-01`–`Q-FEE-04`)
5. T-12 and rent roll support the renovation premium. Meaningful GP cash co-invest on pari-passu terms. (`Q-RISK-03`, `Q-GP-01`)

**Who it suits.** An LP who can lock up capital for 5+ years with no liquidity, can tolerate a floating-rate bridge structure, and would be content with about 11–12% net. Not suited to an LP buying the 16% headline, or one who cannot meet a possible capital call if the rate cap or the bridge loan needs fresh equity.

**What would have to be true for the 16% to hold.**
- The renovation program delivers its full rent premium.
- Debt service stays capped through the hold.
- Buyers in five years pay a 5.0% cap for a Sun Belt asset bought at 5.5%.

Only the first of these is within the sponsor's control.
