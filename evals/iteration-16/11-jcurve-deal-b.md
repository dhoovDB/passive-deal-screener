# Eval fixture 11
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

# Deal A vs Deal B: Multifamily, Both "14% IRR"

**Verdict:** Both deals: **Pass as presented, insufficient disclosure.** Neither one gives a sponsor, fees, debt, exit cap or financials. On what is stated, **Deal B is the weaker structure**. It has the same 14% headline, but 100% of its return depends on a single Year-5 sale (`GEN-08`, RED), so it should have to clear a higher bar when re-screened.

*Screening output only, not investment advice.*

**Short answer to your question:** the two 14%s are not the same investment. Deal A pays you as it goes: about 35% of your capital comes back as cash by Year 5. Deal B pays nothing until one sale event, so every risk in the deal (exit cap, exit timing, the debt market in Year 5, sponsor execution) lands on one date. To show the same IRR, B has to produce a higher multiple at exit (≈1.93x vs ≈1.79x for A over 5 years). If that exit is late or soft, B has no income stream to cushion it.

---

## 1. Deal Snapshot

| Field | Deal A | Deal B |
|---|---|---|
| Asset class | Multifamily; subtype not stated. A 14% target sits in the value-add range (`01`: 12–18% target) 🟡 | Multifamily; subtype not stated. Zero interim cash flow suggests heavy value-add, repositioning or lease-up 🟡 |
| Deal type | Equity syndication (inferred) 🟡 | Equity syndication (inferred) 🟡 |
| Sponsor | Not stated | Not stated |
| Geography | Not stated | Not stated |
| Minimum | Not stated | Not stated |
| Hold | **Not stated** | 5 years (sale in Year 5) 🟢 |
| Raise | Not stated | Not stated |
| Claimed return | 14% projected IRR; gross or net not stated 🟢 | 14% projected IRR; gross or net not stated 🟢 |
| Distributions | 7% cash-on-cash, quarterly from Year 1; capital returned progressively 🟢 | None until sale; whole return at exit 🟢 |
| Equity multiple | Not stated (≈1.79x implied over an *assumed* 5-yr hold) 🔴 | Not stated (≈1.93x implied by 14% over 5 yrs, single cash flow) 🟡 |

## 2. Return Stress-Test

**Swing assumptions** (none disclosed for either deal): (1) **exit value** (exit cap; `01` calls this the single biggest swing in most multifamily pro formas), (2) **exit timing / refi availability**, and (3) **gross-to-net fee drag**.

**Illustrative stress, same haircut applied to each deal's exit proceeds.** This is my model, not the sponsors'. Deal A is modeled as 1.75% quarterly on original equity for an *assumed* 5-year hold with the remainder at exit; Deal B as a single Year-5 payout. No leverage is modeled: a property-value miss hits levered equity harder than shown here. 🔴 assumed structure.

| Scenario | Deal A IRR | Deal B IRR |
|---|---|---|
| Bull: exit proceeds +10% | 15.90% | 16.19% |
| **Base, as pitched** | **14.0%** | **14.0%** |
| Exit proceeds −10% | 11.96% | 11.62% |
| Exit proceeds −20% | 9.74% | 9.02% |
| Bear: exit proceeds −30% | 7.32% | 6.15% |
| Exit slips 1 year, same proceeds | 12.65% | 11.54% |
| Exit slips 1 year **and** −10% | 11.01% | 9.60% |
| Exit proceeds needed just to return capital | ≈45% of plan | ≈52% of plan |
| Capital lost if the exit is worth zero | 65% | 100% |

How to read it: under a moderate haircut the IRR gap is modest, which is why the headline looks like a fair comparison. The gap widens in the cases that hurt LPs: a **delayed** exit, a **delayed and soft** exit, and a **severe** loss. In each of those, A has already banked distributions and B has nothing. 🟡

**Net-to-LP vs public comparator** (`scripts/benchmark_comparator.py`, multifamily-equity → VNQ 4.92% 10yr):

| Case | Net IRR used | Premium over VNQ | Lock-up hurdle | Script read |
|---|---|---|---|---|
| 14% is already net, 5-yr lock-up (B stated; A assumed) | 14.00% | 908 bps | ~300–400 bps | Clears comfortably |
| 14% is already net, 7-yr lock-up (A, if hold runs long) | 14.00% | 908 bps | ~400–600 bps | Clears comfortably |
| 14% is gross, illustrative `02` default fee stack, 5 yr 🔴 | 9.32% | 440 bps | ~300–400 bps | Clears |
| 14% is gross, illustrative `02` default fee stack, 7 yr 🔴 | 9.71% | 479 bps | ~400–600 bps | Clears (thin), lower half of band |

Also check the duration-matched Treasury (`05`, 10yr ≈ 5.18%). A 14% net is ≈880 bps over it; the illustrative ≈9.3% net is only ≈415 bps over it. **Whether these deals clear the lock-up depends entirely on whether 14% is net or gross, and neither deal says.** Rule: never compare gross to gross. Get the net-to-LP figure before using either row.

What the comparison cannot capture: VNQ pays a running dividend and can be sold any day. **Deal B gives up both for five years**, so for a single-asset deal with zero interim cash, the lock-up premium B owes you is at the top of its band, not the middle. Concentration and dispersion (`05`) widen that further. 🟡

## 3. Where LP Returns Come From

| | Deal A | Deal B |
|---|---|---|
| Cash flow vs exit | Mixed. In the 5-yr illustration ≈56% of profit comes from the exit and ≈44% from distributions (≈59% exit at a 7-yr hold). That is **below but close to** the 60% line, and it rests on an assumed hold, so `GEN-08` is **not fired**; probe with `Q-DS-01`. 🔴 | **100% exit.** Stated, not inferred. **`GEN-08` fires: RED.** 🟢 |
| Leverage | Not stated | Not stated |
| Unlevered overlay (`05`, NCREIF NPI) | Unlevered institutional RE ≈5.00% trailing, almost all income. A 7% current yield is plausible as income, *if* operations fund it. 🟡 | The same overlay shows appreciation running near zero (0.12% in the latest quarter; ≈0.2% for 2025). B gives up the income component and takes its *entire* 14% from appreciation plus leverage plus exit cap, which is the component institutional RE has recently delivered least of. ≈9+ points of either deal's 14% must come from leverage and value creation rather than in-place unlevered return. 🟡 |

**Deal A, specific failure mode.** A 7% cash-on-cash *from Year 1* is at the top of `01`'s 5–8% range, and `01` frames that range as *after stabilization*. If this is a value-add deal, Year-1 distributions at 7% may be funded from reserves or raised capital rather than NOI. "Capital returns progressively" then becomes your own money handed back and labeled yield. Verify coverage with T-12 actuals (`Q-RISK-03`, `Q-DIST-01`). 🟡

**Deal B, specific failure mode.** Everything converges on one date. If the Year-5 sale meets a wider exit cap than underwritten, or a frozen debt market for buyers (the 2022–24 pattern behind `GEN-09`/`GEN-10`/`EQUITY-07`), the sponsor's choices are to sell at the market's price or hold past Year 5, and either cuts the IRR (Section 2). You have no running distributions to signal trouble earlier. 🟡

**Financing-story check (`GEN-07` + `GEN-08` + `EQUITY-06`).** B already carries `GEN-08`. If `Q-EXIT-01` shows an exit cap below the going-in cap (`EQUITY-06`), or `Q-DS-02` shows the unlevered in-place return is thin (`GEN-07`), B is a **financing story** and should be named one. Neither can be fired today: leverage and cap rates are undisclosed. 🔴

## 4. Fee Stack Summary

**Disclosed fees, both deals: none.** No acquisition, asset-management, disposition, financing or admin fee, no promote, no pref, no waterfall.

- `scripts/fee_drag_calculator.py` with `0` for every undisclosed fee gives **0 bps drag (net = gross = 14%)**. That is not a result. It means **gross-to-net drag cannot be computed from the disclosure**, and that is the finding (`GEN-16`). 🟢
- **Illustrative only, every input ASSUMED** (`02` worked-example stack: 2% acquisition, 1.5% annual asset management, 1% disposition, 0.3% admin, 20% promote over an 8% pref with 100% catch-up): **≈468 bps/yr drag at a 5-yr hold (≈9.32% net)**; ≈429 bps/yr at 7 years (≈9.71% net). 🔴 Every one of those inputs is a §6 gap.

**How timing changes the same fee stack:**
- **Deal B:** with no operating cash going out, how is the annual asset-management fee paid? Accrued to exit, paid from reserves, or paid from capital? And does an unpaid pref **accrue and compound** for five years (`EQUITY-05` probe, `Q-FEE-04`)? A simple, non-compounding pref on a 5-year back-loaded deal gives up the time value the pref is supposed to protect.
- **Deal A:** if the pref is paid currently from the 7%, the promote likely sits almost entirely in the exit proceeds. Confirm the catch-up rate and tier boundaries (`EQUITY-03`, `Q-FEE-03`).

## 5. Red Flags

**RED**
- **`GEN-08`, exit-dependent IRR (Deal B).** 100% of projected LP return comes from the Year-5 sale; nothing is realized from cash flow. LP exposure: the whole 14% is a bet on the Year-5 exit value and timing. (Subsumes `GEN-11`: B's distribution timing *is* disclosed, so the non-disclosure flag doesn't fire. B shows the fully back-loaded J-curve whose risk `GEN-11` exists to expose.) 🟢 → `Q-DS-01`, `Q-DIST-01`

**YELLOW–RED**
- **`GEN-16`, no fee or waterfall disclosure (both).** Fees are paid whether disclosed or not; drag is unknowable and the net-vs-gross status of 14% is unknown. 🟢 → `Q-FEE-01`
- **`GEN-15`, missing financials (both).** No rent roll, T-12 or debt terms. For Deal A this is the only way to check that the Year-1 7% is covered by operations. (Subsumes `GEN-17`: every `01` multifamily essential disclosure is absent; see §6.) 🟢 → `Q-RISK-03`

**YELLOW**
- **`GEN-13`, single-point projection, no downside (both).** One number, no sensitivity. The Section 2 stress is mine, not the sponsor's. 🟢 → `Q-DS-03`

**Probed, not fired.** Each would need a 🔴 assumption (no leverage, cap rate, debt, sponsor or waterfall facts given):
- Financing-story family: `GEN-07`, `EQUITY-06` (most acute for B, which already carries `GEN-08`).
- Debt and refi: `GEN-09` and `GEN-10` (no debt disclosed). `EQUITY-07` is probed for **Deal A**, whose "progressive" capital return could be funded by a refinance; it fires only if the plan is a stated refi.
- Sponsor: `GEN-01`, `GEN-02`, `GEN-05`, `GEN-14`. No sponsor or track record cited. That is unverified, not clean.
- Structure: `GEN-06`, `EQUITY-01`, `EQUITY-02`, `EQUITY-03`, `EQUITY-04`, `EQUITY-05`.
- Market: `GEN-18` (no rent-growth assumption or submarket given).
- `GEN-11` does **not** fire for Deal A: its schedule is stated.

**Cluster watch (Deal B):** `GEN-08` is already RED. If `EQUITY-06` and/or `GEN-07` confirm, the `GEN-07` + `GEN-08` + `EQUITY-06` cluster makes B a financing story.

## 6. Missing Disclosures

Against `01` (multifamily essentials) and `02` (equity-syndication fee inventory), **both deals omit**:
- Rent roll and T-12 actuals (`GEN-15`)
- Pro forma exit cap, and the sensitivity around it (`GEN-13`)
- Debt structure: amount/LTV, fixed vs floating, rate cap, maturity (`GEN-09`, `GEN-10` probes)
- Refi assumptions (`EQUITY-07` probe)
- GP track record on **prior multifamily exits**, realized and net-to-LP (`GEN-05`, `GEN-14` probes)
- Full fee schedule: acquisition, asset management, disposition, financing, admin (`GEN-16`)
- Waterfall: pref rate, cumulative/compounding, catch-up, splits, deal-by-deal vs whole-of-fund, clawback (`GEN-16`)
- Whether 14% is **gross or net to LP**
- Equity multiple, sponsor identity, geography, minimum, raise, GP co-invest

**Deal A only:** the **hold period**, and the source of the "progressive" capital return (operations, refi, or partial sales).
**Deal B only:** *why* a multifamily asset distributes nothing for five years (heavy renovation, lease-up, cash swept to debt or reserves), and how fees and pref are handled while no cash goes out.

## 7. GP Alignment

| | Deal A | Deal B |
|---|---|---|
| Co-invest (cash, pari-passu?) | Not stated: unverified | Not stated: unverified |
| Realized net-to-LP track record | Not stated: **no track record** on this disclosure | Not stated: **no track record** on this disclosure |
| Waterfall alignment | Unknown | Unknown. A back-loaded deal puts the promote and the LP's capital return on the same single event, so the waterfall order at exit (capital back, then accrued pref, then catch-up) decides whether you're made whole before the GP is paid. |
| Affiliate fees | Not stated | Not stated |

Nothing here is a negative finding yet. It is an absence: alignment is **unverified** for both. 🔴

## 8. Questions for the GP

**Must-ask (both deals unless noted)**

| ID | Question | Why here | Bad-answer signal |
|---|---|---|---|
| `Q-DS-01` | What share of projected LP IRR comes from in-place cash flow vs the exit, and what's the IRR at a flat exit cap? | `GEN-08` fired (B); A sits near the 60% line | Can't or won't decompose the IRR; "real estate always appreciates"; IRR falls below the pref at a flat exit cap. |
| `Q-DS-02` | Strip out leverage and cap-rate compression: what is the unlevered, in-place return? | `GEN-07` probe | Treats the levered IRR as the only figure; no unlevered view; "leverage is just how the deal works." |
| `Q-DS-03` | What is the return under a bear case: flat rents, higher exit cap, no refinance? | `GEN-13` fired | Single-point pro forma; "we underwrite conservatively" with nothing to show; the "bear case" is still a gain. |
| `Q-EXIT-01` | What are the going-in and exit caps; if the exit cap is below going-in, why, and what's the IRR at an exit cap equal to or above going-in? | `EQUITY-06` probe; decisive for B | "Cap rates will compress"; IRR breaks at a flat exit cap; no sensitivity. |
| `Q-EXIT-02` | Does the plan depend on a refinance, and what happens to distributions if the refi isn't available? (A: is the "progressive" capital return refi-funded?) | `EQUITY-07` probe | Capital return requires a refi at lower rates; no fallback; "the refi market will reopen." |
| `Q-DIST-01` | What is the projected distribution schedule, and what gates it? A: is the Year-1 7% covered by NOI or by reserves/capital? B: why no distributions at all? | `GEN-11` mechanism (B); coverage (A) | "We'll distribute when the deal supports it"; no milestones; A can't show NOI coverage; B can't explain where five years of cash flow goes. |
| `Q-FEE-01` | Can you provide the complete fee schedule and full distribution waterfall? Is 14% gross or net to LP? | `GEN-16` fired | "Standard market fees"; partial list; "the PPM has it" without producing it. |
| `Q-FEE-03` | Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback? What is the catch-up rate? | `EQUITY-01`/`02`/`03` probes | Deal-by-deal with high promote and no clawback; can't explain the catch-up; "you get paid when we get paid." |
| `Q-FEE-04` | What pref do LPs get before promote, and is it cumulative and compounding? (Critical for B: five years of accrual.) | `EQUITY-04`/`05` probes | Pref below 6% or absent; non-cumulative; simple-only on a back-loaded deal. |
| `Q-FEE-02` | Which service providers are GP-affiliated, what do they charge, and are rates benchmarked? | `GEN-06` probe | "All arm's-length" without naming providers; no benchmark. |
| `Q-RISK-03` | Can you provide T-12 actuals, the rent roll and complete debt terms? | `GEN-15` fired | T-3/T-6 only; rent roll withheld; "confidential until you commit." |
| `Q-RISK-01` | When does the debt mature relative to the projected hold, and what's the refi or extension plan? | `GEN-09` probe; for B, maturity at or before Year 5 forces the exit | Maturity inside the hold; "we'll refinance" with no terms. |
| `Q-RISK-02` | If floating, when does the rate cap expire relative to maturity, and what does extension cost today? | `GEN-10` probe | Cap expires before maturity; extension cost not modeled; "rates should be lower by then." |
| `Q-GP-01` | How much of your own capital is in, on the same terms as LPs? | `GEN-01` probe | "Sweat equity is our investment"; co-invest is a fee waiver; token amount on better terms. |
| `Q-GP-02` | Restate your track record as net-to-LP IRR on fully realized multifamily exits only. | `GEN-05`/`GEN-14` probes | Project- or GP-level IRR only; "most deals are still performing"; can't separate realized from marked. |
| `Q-GP-03` | Any regulatory action, enforcement or investor litigation? | `GEN-02` probe | "Nothing material"; blames the LP/regulator; a search surfaces something undisclosed. |
| `Q-MKT-01` | What submarket supply and absorption data support the rent-growth assumption? | `GEN-18` probe; B's exit value rides on it | Metro-level optimism for submarket data; "rents always go up here." |
| `Q-LIQ-01` | What are my options if I need to exit before the hold ends? (Sharper for B: five years with zero cash.) | Lock-up | "A secondary market may develop"; "we'll try to accommodate"; silence. |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `Q-GP-04` | How have headcount and monitoring capacity grown with AUM? | AUM multiplied while the team stayed flat; "lean and efficient" as the whole answer. |
| `Q-DIST-02` | Are capital calls expected, and what's the consequence of a missed call? (Relevant to B if the zero-distribution period hides a capex shortfall.) | "Calls as needed" with no notice period; punitive dilution buried in the docs. |
| `Q-LIQ-02` | When are K-1s delivered, and historically on time? | "As soon as we can"; a history of extensions. |

## 9. Diligence Checklist

- **PPM / operating agreement** for each deal: fee schedule, waterfall, pref terms, clawback, capital-call provisions.
- **Sponsor background check:** SEC/FINRA/state records and litigation search for both sponsors (`Q-GP-03`).
- **Realized track record**, independently verified: prior multifamily exits with net-to-LP returns.
- **T-12 and rent roll**, reconciled to bank statements or tax returns. For Deal A, confirm Year-1 NOI covers a 7% payout.
- **Rent and sale comps** in the submarket; for Deal B, exit cap comps for the Year-5 sale.
- **Appraisal / broker opinion of value** against the purchase price.
- **Lender term sheet:** maturity, fixed/floating, rate cap expiry, extension options, prepayment terms (decisive for B's Year-5 exit).

## 10. Verdict

**Deal A: Pass as presented, insufficient disclosure.**

*Screening output only, not investment advice.*

The only stated facts are the asset class, a 14% IRR of unknown gross/net status, and a distribution shape. Every `01` multifamily essential disclosure is absent, and so is the hold. The structure itself is the more LP-friendly of the two. Current cash returns capital early, and the exit share sits under the 60% line in an illustrative 5-year hold, though only just. **Biggest swing factor:** whether the Year-1 7% is real operating cash flow or capital handed back. **Suits** an LP who wants current income and partial de-risking over the hold. **What would have to be true to re-screen as Pursue with conditions:** 14% confirmed net to LP; T-12 coverage of the 7%; hold and the source of the progressive capital return disclosed (not a refi-dependent plan); a full fee/waterfall schedule; realized net-to-LP multifamily exits; and a disclosed debt maturity beyond the hold.

**Deal B: Pass as presented, insufficient disclosure, with `GEN-08` (RED) already standing on stated terms.**

*Screening output only, not investment advice.*

The disclosure is as thin as A's. On top of that, the only structural fact B gives (no distributions; all return at exit) makes it 100% exit-dependent. That is not an automatic Pass on the merits: `GEN-08` is a financial flag, and a strong flat-exit-cap answer could carry it. But it raises the bar. **Biggest swing factor:** the Year-5 exit cap and the debt market on that date. **Suits** only an LP with no liquidity need for five years and high conviction in this sponsor's exit execution. **What would have to be true:** everything listed for A, plus a flat-exit-cap IRR that still clears the pref (`Q-DS-01`, `Q-EXIT-01`); no exit cap below going-in; debt maturity and any rate cap extending past Year 5 with room to hold; a cumulative, compounding pref; and a premium over VNQ and Treasuries at the top of the lock-up band to pay for five years with no cash.

**Head-to-head.** Equal headline IRRs are not equal deals. If both re-screen with identical sponsor quality, fees and debt, **Deal A is the better risk-adjusted structure at 14%**. Deal B carries more timing risk, more severe-loss exposure (capital back needs ≈52% vs ≈45% of planned exit proceeds; zero cash in hand vs ≈35% by Year 5) and a full five-year lock-up with no income. For an LP to prefer B, it should show a **higher** projected net IRR than A, not the same one.
