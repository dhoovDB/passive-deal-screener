# Eval fixture 06
*Iteration-14 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

**Verdict: Pass as presented — insufficient disclosure.** Three facts in the pitch are already RED: an exit cap below the going-in basis (`EQUITY-06`), a sponsor with no realized development exits (`GEN-14`), and both a development fee and a construction-management fee (`02` aggressive marker). None of the five essential development disclosures in `01` was provided.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Confidence |
|---|---|---|
| Asset class | Development (ground-up). Property type (multifamily, industrial, etc.) not stated | 🟢 / property type Not stated |
| Deal type | Development (equity), assumed to be LP common equity | 🟡 inferred |
| Sponsor | Not stated. First ground-up project | 🟢 |
| Geography / submarket | Not stated | — |
| Minimum investment | Not stated | — |
| Hold | 3 years | 🟢 stated |
| Raise / total project cost / capital stack | Not stated | — |
| Claimed return | 25% IRR / 2.5x equity multiple | 🟢 stated; gross vs net-to-LP **not stated** 🔴 |
| Underwriting | Single pro forma, no downside case | 🟢 stated |
| Exit cap | Underwritten below the going-in basis (values not given) | 🟢 stated |
| Fees disclosed | 5% development fee + 4% construction management (bases not stated) | 🟢 stated |
| Debt | Not stated (no lender, LTC, rate, maturity, or takeout) | — |
| Entitlement / permit status | Not stated | — |

## 2. Return Stress-Test

**The headline numbers do not reconcile with each other (🟡 inferred, arithmetic).** A 2.5x multiple returned at year 3 implies about a **35.7% IRR**. A 25% IRR over 3 years implies about **1.95x**. For 25% and 2.5x to both hold, LP capital has to be out for about **4.1 years** on a weighted basis. Development equity usually goes in first, before the construction loan funds, so early draws would lengthen that duration further, not shorten it. That leaves three readings, and the LP needs to know which is true:
- (a) The real lock-up is about 4+ years, not 3.
- (b) The two figures are on different bases, such as a 2.5x gross project multiple next to a 25% net IRR.
- (c) One of the figures is wrong.

This goes to `Q-DIST-01` and `Q-DS-01`.

**Swing assumptions:** (1) exit cap relative to going-in, (2) hard-cost overrun against contingency, (3) lease-up and absorption timing, which sets the real hold.

The scenarios below use a **🔴 illustrative capital stack**: 65% loan-to-cost, hard costs at 65% of total cost, a 5.0% underwritten exit cap against a 5.5% going-in basis, and construction interest ignored (which flatters every case). None of these inputs is disclosed. They show the shape of the risk and are not a basis for the verdict.

| Case | Assumptions | Equity multiple | IRR (pre-promote/AM unless noted) |
|---|---|---|---|
| **Bull: sponsor pro forma** | Exit cap compression holds; on budget; on time | 2.5x (stated) | 25% stated. Net-to-LP if that figure is already net; lower if it is gross |
| **Base: screening-adjusted** | Exit cap reverts to the going-in basis (50 bps); budget and schedule as written | ~**2.1x** (🔴) | Lower by roughly 0.4x of equity. 50 bps of cap reversal at ~5% removes ~9% of exit value, and 65% leverage turns that into a far larger share of LP equity |
| **Bear** | Exit cap 50 bps *above* going-in (6.0%); 10% hard-cost overrun funded by equity; ~18-month delay (hold ≈ 4.5 yrs) | ~**1.5x** (🔴) | ~**9.4% gross** → ~**6.3% net** after an assumed `02`-norm 1.5% AM fee and 20% promote over an 8% pref with 100% catch-up (`fee_drag_calculator.py`) |

**Benchmark (`benchmark_comparator.py`, development → VNQ 4.92% 10yr; illiquidity hurdle ~300–400 bps for a 3–5 yr lock-up):**
- **25% net-to-LP at 3 years (bull, if the 25% is net):** ≈2,008 bps over VNQ, which clears comfortably. `05` treats development as the largest *target* premium with the widest dispersion and says to "discount heavily for realized-below-target." `01` notes that realized development returns often come in below the 18–22% target. 🟢
- **~12.1% net (stated 25% treated as gross, run through the 🔴 illustrative full fee stack, see §4):** ≈714 bps over VNQ, which still clears.
- **~6.3% net at a 5-year lock-up (bear):** ≈134 bps over VNQ. **THIN / FAILS** against the 300–400 bps hurdle. It is also only ≈108 bps over the 10yr Treasury (5.18%), which `05` calls the tighter floor right now. In the bear case the LP is barely paid more than a risk-free bond for a five-year illiquid first-time development.

**Read:** whether this deal clears its lock-up depends on the exit cap and the schedule, and the sponsor has shown neither stressed (`GEN-13`). Clearing VNQ in the bull case is necessary, not sufficient (`05` dispersion caveat).

## 3. Where LP Returns Come From

- **In-place cash flow: about zero (🟡 inferred from the deal type).** A ground-up project on a 3-year hold spends most of that time in entitlement, construction and lease-up. There is no operating income to distribute until stabilization, and stabilization comes close to the exit.
- **Exit / terminal value: almost all of it (🟡).** All, or nearly all, of the 2.5x comes from the sale. That is well past the >60% threshold → **`GEN-08` fires** (exit-dependent IRR).
- **Cap-rate compression: stated (🟢).** The exit cap is underwritten below the going-in basis, so part of the exit value is the market paying a higher price than the basis implies. That is assumed compression, not value the sponsor creates → **`EQUITY-06`**.
- **Leverage: unknown (🔴).** Construction debt is almost certain for a deal like this, but no LTC, rate or takeout was given.
- **Unlevered overlay (`05`):** NCREIF NPI unlevered private real estate returned **5.00%** over the trailing four quarters to Q2 2026, nearly all income (latest quarter: 1.17% income, 0.12% appreciation). Against that, a 25% IRR means about 20 points have to come from three things: the development spread (yield-on-cost over the market cap, which is genuine value creation), leverage, and the stated cap compression. The sponsor has not said how those 20 points split. Two of the three financing-story signals are confirmed (`EQUITY-06` 🟢, `GEN-08` 🟡). The leverage leg is unconfirmed, so **`GEN-07` fires on the compression leg**: the more of the spread that comes from compression, the more this is a financing story dressed as a development story.

## 4. Fee Stack Summary

| Fee | Stated | `02` norm | Read |
|---|---|---|---|
| Development fee | 5% (base not stated; `02` norm is total project cost) | 3–5% of total project cost; aggressive >6% | At the **top** of the range 🟢 |
| Construction management | 4% (base not stated; `02` norm is hard costs) | 3–5% of hard costs; aggressive >6% | In range on its own 🟢 |
| **Both charged together** | 9% nominal combined | `02`: aggressive when "split across both a development fee *and* construction management fee" | **Aggressive structure** 🟢 |
| Preferred return / promote / catch-up / waterfall type / clawback | Not stated | 15–30% promote over a 6–10% pref | Undisclosed → `GEN-16` |
| Asset management | Not stated | 1–2% of equity, annual | Undisclosed |
| Acquisition / land fee, loan placement, disposition, admin/IR, entitlement fee | Not stated | See `02` inventory | Undisclosed |
| Construction contingency reserve | Not stated | 5–10% of hard costs; <5% under-reserved, >15% may pad the fee base | Undisclosed. It matters here because both disclosed fees are a percentage of cost, so a padded budget raises the GP's fees |

**Total gross-to-net drag: not computable from the disclosure. That is the finding.** What the calculator can bound (`fee_drag_calculator.py`, undisclosed fees passed as `0`, 3-year hold, 25% treated as gross):

- **Floor: ≥300 bps/yr.** This takes the two disclosed fees at face value (9% one-time spread over 3 years) and uses no other inputs. It understates the drag because the fees are charged on project cost and hard costs, which are larger than LP equity.
- **Rebased to equity (🔴 assumed 65% LTC, hard costs 65% of cost):** the two fees equal about 21.7% of LP equity → **~724 bps/yr**, net ~17.8%.
- **Plus the `02` market-norm promote and AM (🔴 assumed 20% over an 8% pref, 100% catch-up, 1.5% AM):** **~1,294 bps/yr** → ~**12.1% net**.

**Caveat (🟡):** in development, the development fee and the construction-management fee are often capitalized into the project budget. If the 25% is a project-level IRR already calculated after those costs, their drag is already inside it, and the remaining drag is the promote, the AM fee and any other undisclosed fees. The sponsor has not said which way the 25% is calculated. Every 🔴 input above is a §6 gap.

## 5. Red Flags

**RED**
- **`EQUITY-06` — Exit cap below going-in basis** 🟢. The headline IRR assumes the market will pay a higher price at exit than the basis implies. That compression has not happened yet. → `Q-EXIT-01`
- **`GEN-08` — Exit-dependent IRR** 🟡. On a 3-year ground-up hold, essentially all of the return comes from the terminal sale, well above the 60% threshold. → `Q-DS-01`
- **`GEN-07` — Financing story** 🟡. Fires on the stated cap-compression leg. The leverage leg is unknown. Grounded in the `05` unlevered overlay: ~5% NPI against a 25% claim. → `Q-DS-02`
- **Cluster: `GEN-07` + `GEN-08` + `EQUITY-06` = financing story.** All three fire. The verdict names it: as underwritten, the deal's return rests on the exit cap.
- **`GEN-14` — No realized track record in this strategy** 🟢. This is the sponsor's first ground-up project, so it has zero development exits. `01` says development experience "is not fungible with acquisition experience." Any acquisition record the sponsor cites does not answer this. (`GEN-05` is not fired because no track-record IRR was cited, but any number the sponsor does offer needs to be net-to-LP and realized.) → `Q-GP-02`
- **`02` aggressive fee structure, with `GEN-06` affiliate fee stacking (YELLOW–RED, treated as RED until answered)** 🟡. The sponsor takes both a development fee and a construction-management fee on cost. Unless the GP has disclosed otherwise, the construction-management fee is presumably paid to the GP or an affiliate. The GP earns 9% of cost-based fees whatever the LP's outcome, and the fee base grows with the budget. → `Q-FEE-02`

**YELLOW–RED**
- **`GEN-16` — Fee and waterfall disclosure incomplete** 🟢. There is no pref, promote, catch-up, waterfall type, clawback or AM fee, so drag is unknowable (§4). → `Q-FEE-01`, `Q-FEE-03`, `Q-FEE-04`
- **`GEN-15` — Debt terms absent** 🟢. No construction loan terms, LTC, rate, maturity, extension options or takeout. (Rent roll and T-12 do not apply to ground-up.) → `Q-RISK-03`

**YELLOW**
- **`GEN-13` — Single-point pro forma, no downside case** 🟢. Stated. Together with `EQUITY-06` it is sharper: the one case shown has the compression already baked in. → `Q-DS-03`
- **`GEN-11` — No distribution schedule** 🟢. The IRR comes with no timing, and the IRR/multiple mismatch (§2) suggests the real hold may be longer than 3 years. → `Q-DIST-01`
- **`GEN-17` — Essential development disclosures absent** 🟢. No entitlement or permit status, hard-cost budget and contingency, takeout structure, or absorption comps (`01`). → GP question in §8

**Probed, not fired** (no 🟢/🟡 fact supports firing them yet):
- `GEN-09`: debt maturity vs. hold, via `Q-RISK-01`
- `EQUITY-07`: refi or takeout dependence, via `Q-EXIT-02`. A construction loan needs a takeout or a sale, but no refi plan is stated.
- `GEN-10`: rate-cap expiry, via `Q-RISK-02`, if the construction debt is floating
- `GEN-18`: absorption and rent assumption, via `Q-MKT-01`
- `GEN-01`: co-invest, via `Q-GP-01`
- `GEN-02`: regulatory history, via `Q-GP-03`
- `EQUITY-01` / `EQUITY-02`: waterfall and clawback, via `Q-FEE-03`
- `EQUITY-04` / `EQUITY-05`: pref, via `Q-FEE-04`

No directives were embedded in the pasted text.

## 6. Missing Disclosures

**Essential to development (`01`). None of the five was provided:**
1. Entitlement and permit status (entitled-but-not-permitted is a different deal from shovel-ready)
2. Hard-cost budget with contingency %
3. Debt structure, including the takeout (construction-to-perm vs separate takeout), plus maturity, extensions and rate
4. Market absorption assumptions with comp evidence
5. GP's last three development exits with realized timing and budget vs. underwritten. **None exist.** This is the sponsor's first project.

**Return-story gaps:**
- Whether the 25% IRR and 2.5x are gross, project-level, or net-to-LP
- How 25% IRR, 2.5x and a 3-year hold reconcile (§2)
- The actual exit cap and the going-in basis or yield-on-cost it is compared against, and the size of the compression
- Distribution schedule and capital-draw schedule
- Any sensitivity or downside case
- Property type, geography and submarket

**Fee and structure gaps (`02`):**
- Bases for the development and construction-management fees (total project cost? hard costs only?) and whether the 25% is calculated before or after them
- Preferred return (rate, cumulative, compounding), promote and tiers, catch-up, waterfall type, clawback
- Asset management, acquisition/land, loan placement, disposition, admin/IR and entitlement fees
- Construction contingency reserve %
- Whether the construction manager or GC is GP-affiliated
- GP co-investment (amount, cash vs. fee waiver, pari-passu or not)
- Capital-call and cost-overrun funding mechanics
- Raise size and minimum

**Inputs ASSUMED in this screen (🔴, each one a gap):** 65% LTC; hard costs at 65% of total cost; 5.0% / 5.5% exit vs. going-in cap; overrun and delay sizes in the bear case; `02` market-norm promote (20% over 8%, 100% catch-up) and 1.5% AM fee.

## 7. GP Alignment

- **Co-invest:** Not stated. Unknown whether it is cash or a fee waiver, and whether it is pari-passu. → `Q-GP-01`
- **Track record:** **None in this strategy** (🟢, first ground-up project). Any acquisition or operating track record the sponsor offers is unverified until restated as **realized, net-to-LP**, and even then it does not show development execution (`01`). The question to put to the sponsor: if this is the first project, is an experienced development partner or fee developer involved, and does that partner have realized development exits?
- **Waterfall alignment:** Unknown. No pref, promote or clawback disclosed.
- **Affiliate fees:** The development fee and the construction-management fee both go to the sponsor side and are both charged on cost (🟡 assumed to go to the GP or an affiliate). The incentive points toward a larger budget and getting the project built, not toward the LP's exit outcome. 9% of cost is paid during construction, before the LP sees any return. That is the opposite of alignment for a first-time developer.
- **Net read:** Alignment is **unverified**. What is visible tilts toward the GP being paid early and on cost.

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | Fired flag |
|---|---|---|---|
| `Q-EXIT-01` | "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?" | "Cap rates will compress"; the IRR breaks at a flat exit cap; no sensitivity offered | `EQUITY-06` |
| `Q-DS-01` | "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?" **Add:** "How do 25% IRR and 2.5x reconcile over a 3-year hold?" | Can't or won't decompose the IRR; "real estate always appreciates"; the IRR falls below the pref at a flat cap; the mismatch is waved off as "rounding" | `GEN-08`, `EQUITY-06` |
| `Q-DS-02` | "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?" (For development: the untrended yield-on-cost vs. today's market cap) | Treats the levered IRR as the only figure; no unlevered view exists; "leverage is just how the deal works" | `GEN-07` |
| `Q-DS-03` | "What is the return under a bear case — flat rents, higher exit cap, no refinance?" (Add: cost overrun and lease-up delay) | "We underwrite conservatively" with nothing to show; the bear case still shows a gain | `GEN-13` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Plus: "Who on the team, or which partner, has completed and exited ground-up projects?" | Only project-level or GP-level IRR; "most deals are still performing"; substitutes acquisition deals for development experience | `GEN-14` (`GEN-05` probe) |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver; a token amount on better terms | `GEN-01` probe |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the LP or the regulator; a search turns up something undisclosed | `GEN-02` probe |
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Plus: "What base is each fee charged on, and is the 25% before or after them?" | "Standard market fees"; a partial list; "the PPM has it" without producing it | `GEN-16` |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Plus: "Why both a development fee and a construction-management fee?" | "All arm's-length" without naming providers; no benchmark; no reason given for the double fee | `GEN-06` |
| `Q-FEE-03` | "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?" | Can't explain the catch-up; "you get paid when we get paid" | `EQUITY-01`, `EQUITY-02` probe (`GEN-16`) |
| `Q-FEE-04` | "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?" | Pref below 6% or none; non-cumulative | `EQUITY-04`, `EQUITY-05` probe (`GEN-16`) |
| `GEN-17` question | "What is the entitlement and permit status, the hard-cost budget and contingency %, and the absorption comps behind the lease-up schedule?" | "Entitlements are a formality"; contingency under 5% or not broken out; absorption based on metro headlines | `GEN-17` |
| `Q-RISK-03` | "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?" (Ground-up: complete construction-loan and takeout terms) | "The financials are confidential until you commit"; a term sheet not yet in hand | `GEN-15` |
| `Q-RISK-01` | "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?" | Maturity falls inside a hold that may already be longer than 3 years; "we'll refinance" with no terms | `GEN-09` probe |
| `Q-EXIT-02` | "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?" | Capital return needs a takeout at lower rates; "the refi market will reopen" | `EQUITY-07` probe |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" | "We'll distribute when the deal supports it"; no milestones | `GEN-11` |
| `Q-MKT-01` | "What submarket supply pipeline and absorption data support the rent-growth assumption?" | Metro-level optimism instead of submarket data; no supply pipeline acknowledged | `GEN-18` probe |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" | "A secondary market may develop"; vague promises of liquidity. (An honest "none" is a good answer.) | — |

**Nice-to-ask**

| ID | Question | Bad-answer signal | Note |
|---|---|---|---|
| `Q-RISK-02` | "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?" | Cap expires before maturity; extension cost not modeled; "rates should be lower by then" | **Escalate to must-ask if the construction loan is floating** (`GEN-10`) |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" | "Calls as needed"; punitive dilution buried in the docs | No `03` flag. Next in line for escalation here: on a first ground-up project, cost overruns are often funded by LP capital calls |
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | "We're lean and efficient"; no named asset manager | `GEN-04` not fired |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions | — |

## 9. Diligence Checklist

- **PPM and operating agreement:** full fee schedule with bases; waterfall, pref, promote, catch-up and clawback; capital-call, default-dilution and cost-overrun funding provisions; GP removal rights.
- **Sponsor background and regulatory check:** SEC, FINRA and state records and litigation search on every principal (independent of `Q-GP-03`).
- **Prior-LP references:** from any earlier deals, and from the development partner if there is one.
- **Entitlement and permit verification:** directly with the municipality.
- **Third-party budget review:** of the hard-cost budget and contingency, enough to confirm the contingency is 5–10% of hard costs (`02`). Also confirm whether the general contractor is GP-affiliated.
- **As-complete appraisal and cap-rate comps:** independent support for the exit cap. Specifically, evidence for underwriting it below the going-in basis.
- **Market study:** submarket supply pipeline, absorption and lease-up comps.
- **Lender term sheet or commitment:** construction-loan LTC, rate (fixed or floating, any cap and its expiry), maturity and extensions, takeout or perm terms, and any guarantees the lender requires of the sponsor.
- **Model:** the sponsor's full pro forma, so the IRR/multiple/hold reconciliation and a flat-cap rerun can be checked independently.

## 10. Verdict

**Pass as presented — insufficient disclosure.**

*Screening output only, not investment advice.*

**Reasoning.** The core return story cannot be underwritten from what was shared. None of the five essential development disclosures in `01` (entitlements, budget and contingency, debt and takeout, absorption comps, development exits) was provided. The fifth has a stated answer, and that answer is none. It is not clear whether the 25% is gross or net. The 25% IRR, 2.5x and 3-year hold do not reconcile with one another. The REDs that *are* established come from stated facts, not assumptions:
- `EQUITY-06`: exit cap below the going-in basis
- `GEN-14`: first ground-up project, so no realized development record
- `02`: aggressive double fee on cost (development fee plus construction management), with `GEN-06` affiliate stacking
- `GEN-07` + `GEN-08` + `EQUITY-06`: the financing-story cluster, which the sponsor's single pro forma (`GEN-13`) gives no way to test

**Biggest swing factor: the exit cap.** On a 3-year ground-up deal with essentially no interim cash flow, the exit price *is* the return. That return already assumes compression. The illustrative stress (🔴 inputs, §2) runs from 2.5x in the sponsor case to about 2.1x with the cap flat to going-in. In a bear case with modest overrun and delay it falls to about 1.5x, or ~6.3% net over ~4.5 years, which fails the illiquidity hurdle against VNQ and sits barely above the 10yr Treasury. Those stress numbers rest on assumptions and are not the basis for this verdict. The verdict rests on what is missing and on the REDs established from stated facts.

**Who it could suit, and what would have to be true to re-screen.** It could suit an LP sized for a total-loss outcome on a single development position, with a 4–5 year horizon rather than 3. To re-screen, every item below has to come back clean:
1. A flat-or-higher exit-cap case that still clears the pref and the ~300–400 bps illiquidity hurdle over VNQ (and the 10yr Treasury).
2. A stated gross vs. net basis, and an IRR/multiple/hold that reconcile.
3. Full fee schedule and waterfall. The development and construction-management fees either consolidated to within the `02` 3–5% development-fee norm, or justified and benchmarked, with affiliates named.
4. An experienced development partner or team member with **realized, net-to-LP** ground-up exits, or a credible substitute for the missing record.
5. Entitlement/permit status, a hard-cost budget with 5–10% contingency, and absorption comps.
6. Construction-loan terms, with maturity at or beyond a realistic hold and a takeout that does not depend on lower rates.
7. Meaningful cash GP co-invest on pari-passu terms.
8. A distribution and capital-call schedule, including who funds overruns.

Even if every disclosure comes back, `EQUITY-06` and `GEN-14` remain on the re-screen. Both have to be specifically resolved before this can move above **Pursue with conditions**.
