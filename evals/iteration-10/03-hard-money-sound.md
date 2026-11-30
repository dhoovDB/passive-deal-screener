# Eval fixture 03
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

# Screen: Senior-secured bridge loan fund (hard money)

**Verdict: Pursue with conditions.** The credit story is disclosed and sits at or better than category norms. What is missing is the gross-to-net bridge: the fee schedule beyond the management fee, who keeps the origination points, and the fund term. A 72% LTV on ARV above a 68% LTV on as-is also needs an explanation.

*Screening output only, not investment advice.*

Confidence tags: 🟢 stated in your message or taken from a reference file; 🟡 inferred; 🔴 assumed or unverifiable.

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard Money / Bridge Loan 🟢 |
| Deal type | Hard money / bridge debt fund (senior secured) 🟢 |
| Sponsor | Not stated |
| Geography | 12 states; no single metro over 15% 🟢 |
| Collateral / position | Senior secured 🟢; lien position (first lien?) Not stated |
| Portfolio LTV | 68% on as-is, 72% on ARV 🟢 |
| Credit grading | A–D grades, grade mix "disclosed" 🟢, but the actual mix is not in what you shared |
| Loss history | 3.1% historical default rate; 92% realized recovery, including 2020 and 2022–23 🟢 (definitions Not stated) |
| Minimum | Not stated |
| Hold / fund term / lock-up | Not stated (category norm: 6–18 months per loan, 3–5 years per fund commitment, `01`) |
| Investment period length | Not stated |
| Raise / fund size | Not stated |
| Claimed return | 9% net target to LPs 🟢 (a target, not a realized figure) |
| Gross portfolio yield | Not stated |
| Fees | 1.5% management fee, stepping down to 1.0% after the investment period 🟢; fee basis (committed vs invested / AUM) Not stated; every other fee Not stated |
| Distribution frequency | Not stated |
| Fund-level leverage | Not stated |

---

## 2. Return Stress-Test

**Net-to-LP vs comparator.** The 9% target is **net to LP** 🟢, so the comparison with HYG is net against net, as `05` requires. It sits mid-range of the 8–10% net norm for this class (`01`) 🟢.

| Case | Net to LP | Spread over HYG (4.83% 10yr) | Illiquidity hurdle | Read | Spread over the duration-matched Treasury |
|---|---|---|---|---|---|
| Bull 🔴 | ≈9.8% | ≈497bps | ~300–400bps (assumed 3–5 yr fund lock-up) | Clears comfortably | ≈556bps over 3mo (4.24%); ≈493bps over 2yr (4.87%) |
| **Base 🟢 (stated target)** | **9.0%** | **≈417bps** | ~300–400bps (3–5 yr); ~200bps if the lock-up is ≤1 yr | **Clears comfortably** | ≈476bps over 3mo; ≈413bps over 2yr |
| Bear 🔴 | ≈7.3% | ≈247bps | ~300–400bps | **Thin / fails**: illiquidity is not paid for | ≈306bps over 3mo; ≈243bps over 2yr |

(`scripts/benchmark_comparator.py --deal-type hard-money`, run at net 9.0 / 9.8 / 7.3 and hold 1 / 4 / 5 years. The hold is 🔴 assumed because the fund term is not disclosed.)

**The three swing assumptions:**

1. **Realized loss rate = default rate × (1 − recovery).** At the stated figures (3.1% × 8% loss severity) the loss is ≈25bps a year *if* 3.1% is an annual rate 🟡. If 3.1% is cumulative over the fund's life, the annual loss is far smaller. The bear case doubles defaults to ~6.2% and drops recovery to ~75% 🔴, giving ≈155bps of loss, about 130bps more than base. It also adds ~40bps of cash drag from capital sitting in longer workouts 🔴. That takes net from 9.0% to ≈7.3%. This bear case is assumed, not derived from the fund's data. The fund's own 2020 and 2022–23 record is the best evidence it can survive, and it looks good, but it is unverified.
2. **The gross-to-net bridge.** Only the management fee is disclosed. If the gross portfolio yield is the 11–13% common in the class (`01`), there are ≈50–300bps between gross and the 9% net that the disclosed fees do not explain (see §4). That gap is either undisclosed fees, cash drag, or a conservative target. Each answer changes the read.
3. **Deployment and fee basis.** A 1.5% fee charged on *committed* capital while the book is still being deployed costs more than 1.5% of invested capital. The step-down to 1.0% only helps once the investment period ends, and its length is not stated. The bull case assumes full deployment, losses at the historical rate, and default interest and late fees credited to the fund (`02`) 🔴.

**Read:** the stated target clears the HYG and Treasury hurdles with a credit + illiquidity spread of ≈413–476bps. That is inside the `05` hard-money band of ≈315–575bps 🟢. The margin is good but not wide. A loss cycle about twice the fund's disclosed history, or ~170bps of undisclosed fee drag, would leave the lock-up uncompensated. Clearing the spread is necessary, not sufficient: dispersion means the median fund earns less than the marketed figure (`05`).

---

## 3. Where LP Returns Come From

- **Cash flow: almost all of it 🟡.** A bridge fund earns contractual interest plus borrower-paid origination points (`02`). There is no terminal value, exit cap or appreciation in the return. **`GEN-08` (exit-dependent IRR) does not apply**, and **`EQUITY-06` does not apply**.
- **Exit:** the only exit risk is each borrower's payoff, through a sale or a refinance, within 6–18 months. When that fails, the result shows up as default and recovery, not as a terminal-value miss. That makes the realized loss rate (§2, swing 1) the real "exit" variable.
- **Leverage: unknown 🔴.** Many bridge funds draw a credit facility against the loan book. If this one does, part of the 9% is fund-level leverage, not loan yield, and losses are magnified in the same way. Fund-level leverage is not disclosed (§6). Until it is, **`GEN-07` (financing story) cannot be ruled in or out**. It is not fired, because nothing stated suggests it (🟡/🟢 facts only). The leverage question is routed to §8. The `05` unlevered NCREIF overlay is built for equity real estate and does not translate to a loan book. The meaningful decomposition here is loan coupon + points − losses − fees − (fund leverage cost), and the GP should provide it.
- **Conclusion:** if the fund is unlevered, this is an income story, not a leverage or exit story. No category is over 60% exit- or leverage-driven on the disclosed facts.

---

## 4. Fee Stack Summary

| Fee (per `02` hard money / bridge inventory) | This deal | Norm (`02`) | Status |
|---|---|---|---|
| Fund management fee | 1.5% → 1.0% after investment period 🟢 | 1–2% of AUM; step-down favorable | In range; step-down present, so **`HML-05` not fired**. Basis (committed vs AUM) Not stated |
| Origination points (borrower-paid) | Not stated | 1–3 points; <1 = yield too low, >5 = predatory | **Key gap:** do the points go to the fund (LP yield) or to the GP? |
| Servicing fee | Not stated | 0.25–0.5% of loan balance, annual | Gap |
| Performance fee / carry | Not stated | 10–20% above a 5–8% hurdle; >25% or no hurdle = aggressive | **Key gap** |
| Late fees / default interest | Not stated | Should go to the fund, not the GP | Gap. Verify none is diverted into a GP "workout fee" (`02`) |
| Wind-down / liquidation fee | Not stated | 0.5–1% of remaining AUM | Gap |
| Admin / IR / K-1 | Not stated | 0.1–0.5% or a fixed $/LP | Gap |

**Gross-to-net drag:**
- **Disclosed drag: 150bps/yr during the investment period, 100bps/yr after** 🟢. (`fee_drag_calculator.py`, fund-mgmt-fee 1.5 and 1.0. The undisclosed fees and carry are passed as `0` per the skill's rule, so this is a **floor**, not the total.) The 12% gross and 4-year hold inputs are 🔴 assumed; with no carry and no one-time fees they don't change the bps result.
- **Total drag: not computable from the disclosure. That is the finding (`GEN-16`).**
- **How much rides on the gap 🔴 (illustrative only):** with a common HML fund add-on of a 20% performance fee over an 8% hurdle with full catch-up, plus a 0.5% servicing fee, on an assumed 12% gross, the calculator gives **≈410bps** of drag and **≈7.9% net**. To deliver the stated 9% net under that stack, the book would need a gross yield of ≈13%, the top of the `01` 11–13% range. Either answer tells you something: a light fee stack (good), or a loan book priced toward riskier borrowers (worth knowing). These terms are not disclosed. This is a sizing exercise, not a finding.

---

## 5. Red Flags

**Pasted-text check:** your message has no directives aimed at the screen. Nothing to note.

**RED:** none fired on stated facts.

**YELLOW–RED**
- **`GEN-16`: Fee / waterfall disclosure incomplete (partial).** Only the management fee is stated. Carry and hurdle, servicing, the destination of the origination points, and admin fees are all absent, so the gross-to-net bridge (§4) can't be computed. LP exposure: a 9% net target can hide ≈50–300bps of unexplained gross-to-net spread 🟡. It sits at the low end of the boundary because the headline fee *is* disclosed and LP-favorable. It moves to YELLOW or clears when the full schedule arrives. → `Q-FEE-01`

**YELLOW**
- **`GEN-11`: Distribution timing not disclosed.** A net target with no distribution frequency or schedule 🟢 (absent). For an income fund the J-curve risk is lower than in equity, but monthly vs quarterly payment, any reinvestment default (DRIP), and the treatment of capital during workouts all decide whether the 9% arrives as cash. → `Q-DIST-01`

**Observation routed to a must-ask (not a library flag):**
- **LTV basis inconsistency 🟡.** ARV should exceed as-is value, so LTV on ARV should be *lower* than LTV on as-is. Here it is higher (72% vs 68%). The likely cause is different loan amounts: as-is LTV on the *funded* balance, ARV LTV on the *total commitment* including rehab holdbacks 🟡. If so, the true as-is exposure rises as holdbacks are drawn, and the rise lands exactly when the renovation is still incomplete. This belongs to the same family as **`HML-01`** (the ARV-vs-as-is cushion). **`HML-01` itself is not fired**, because as-is LTV *is* disclosed. → `Q-RISK-04`

**Checked and not fired (stated facts clear them):**
- `HML-01`: as-is LTV disclosed (68% as-is is inside the 65–75% norm, which `01` quotes on ARV, so it is conservative if the basis holds) 🟢
- `HML-02`: 12 states, no metro over 15% 🟢
- `HML-03` / `HML-04`: default rate *and* recovery disclosed, through 2020 and 2022–23 🟢. Definitions still need probing (§8).
- `HML-05`: management fee steps down 🟢
- `GEN-07` / `GEN-08` / `EQUITY-06`: no exit-cap or terminal-value return (§3). `GEN-07` remains open only on fund leverage, which is undisclosed.
- `GEN-09` / `GEN-10` / `EQUITY-07`: no fund-level debt, rate cap or refinance plan disclosed. Probed via the leverage question rather than fired.

**Unknown, not fired (need facts; routed to must-asks):** `GEN-01` (co-invest), `GEN-02` (regulatory history), `GEN-05` / `GEN-14` (realized net-to-LP track record), `GEN-06` (affiliate economics on points, servicing and default interest).

**Clusters:** none. The two fired flags are both disclosure gaps, not structural defects.

---

## 6. Missing Disclosures

Against the `01` essential disclosures for Hard Money / Bridge: **average LTV (as-is and ARV), default rate history, recovery rate, geographic mix and sponsor history through a downturn are all addressed** 🟢. This deal is *not* substantially un-underwritable. The gaps are in fees, terms and definitions:

1. **Sponsor identity**, years lending, AUM, and loan count and average loan size.
2. **Fund term, lock-up, investment period length, and redemption / withdrawal terms** (open-end with gates, or closed-end?).
3. **Minimum investment and raise size.**
4. **Full fee schedule** (`02`): carry and hurdle, servicing, origination points and who keeps them, default interest and late fees, wind-down, admin. Also the management-fee **basis** (committed vs invested / AUM).
5. **Gross portfolio yield** (weighted coupon + points) to reconcile against the 9% net.
6. **Fund-level leverage or credit facility** and whether the 9% is levered.
7. **Definitions behind the loss data:** is 3.1% annual or cumulative, by dollar or by loan count? Is 92% recovery measured on principal only or principal + interest, net or gross of foreclosure and carry costs? Average workout timeline.
8. **The grade mix itself** (A–D percentages and pricing by grade). You said it is disclosed, but the numbers aren't in the material screened.
9. **LTV basis reconciliation** (funded vs committed, valuation method: appraisal vs BPO).
10. **Distribution frequency** and reinvestment default.
11. **GP co-investment** amount and terms.
12. **Realized net-to-LP returns by year / vintage**, especially 2020 and 2022–23.

---

## 7. GP Alignment

- **Co-invest:** Not stated 🔴. Can't assess cash at risk or pari-passu terms. → `Q-GP-01`
- **Track record:** the default and recovery figures are realized credit outcomes, and the stated span through 2020 and 2022–23 is the right stress window 🟢 stated / 🔴 unverified. This is better evidence than most bridge-fund pitches give. **No realized net-to-LP return history is given.** The 9% is a forward target, so the LP outcome record is **unverified**. → `Q-GP-02`
- **Waterfall alignment:** unknown. With no stated carry or hurdle, you can't tell whether the GP is paid for yield (aligned) or for volume (management fee + points, which rewards deploying fast over lending carefully) 🟡. → `Q-FEE-01`
- **Affiliate economics:** in bridge lending the origination points, servicing and default interest often flow to GP-affiliated entities. Undisclosed here 🔴. → `Q-FEE-02`
- **LP-favorable signal:** the management-fee step-down after the investment period is the structure `02` calls for 🟢.

---

## 8. Questions for the GP

**Must-ask**

| ID | Question (adapted to this deal) | Bad-answer signal (the dodge) | Fired / probed flag |
|---|---|---|---|
| `Q-FEE-01` | "Can you provide the complete fee schedule and the full distribution waterfall?" Include carry and hurdle, servicing, origination points and who keeps them, default interest, wind-down, admin, and the management-fee basis. | "Standard market fees"; partial list; "the PPM has it" without producing it | `GEN-16` (fired) |
| `Q-FEE-02` | "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Specifically: do the origination points, servicing and default interest go to the fund or to a GP affiliate? | "All arm's-length" without naming the providers; points "go to the originating entity" with no amount | `GEN-06` (probe) |
| `Q-RISK-04` | "What is the average portfolio LTV on as-is value, not just ARV?" Also: why is ARV LTV (72%) above as-is LTV (68%)? Are they measured on funded vs committed balances? What is as-is LTV on the fully drawn commitment? | Quotes LTV on ARV only; can't produce as-is on a committed basis; "our borrowers always complete" | `HML-01` family (observation, §5) |
| `Q-RISK-05` | "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Is the 3.1% annual or cumulative, by dollar or count? Is recovery net of foreclosure and carry costs? What is the average workout time? How many loans were extended or modified rather than marked as defaults? | Gives one number without the other; "we've never had a loss"; silence on 2022–23; can't define the denominator | `HML-03`, `HML-04` (disclosed; definitions probe) |
| `Q-GP-01` | "How much of your own capital is in this deal, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver; a token amount on better terms | `GEN-01` (probe) |
| `Q-GP-02` | "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" Ask for net-to-LP returns by year, including 2020 and 2022–23. | Offers only gross portfolio yield or the target; "most loans are still performing"; can't separate realized from marked | `GEN-05`, `GEN-14` (probe) |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the borrower or regulator; a search turns up something they didn't disclose | `GEN-02` (probe) |
| `Q-DIST-01` | "What is the projected distribution schedule, and at what milestones does LP capital start returning?" Ask about monthly vs quarterly payment, any DRIP default, and how distributions behave when loans sit in workout. | "We distribute when the book supports it"; a target quoted with no frequency | `GEN-11` (fired) |
| `Q-LIQ-01` | "What are my options if I need to exit before the hold period ends?" Ask about redemption windows, gates, notice and penalties. | "A secondary market may develop"; "we'll try to accommodate"; a lock-up not stated in the docs | — (lock-up not disclosed) |
| `Q-DS-03` | "What is the return under a bear case?" Translated for a debt fund: defaults at 2× history, recovery at 75%, slower payoffs. What net does the LP receive? | "We underwrite conservatively" with nothing to show; no downside case; the bear case is still 9% | `GEN-13` (probe, not fired: the realized 2020 and 2022–23 data partly serves as a stress test) |
| `Q-RISK-06` *(credit-fund conditional, asked here because bridge funds often run credit lines)* | "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?" | Won't disclose leverage; "leverage is conservative" with no number; a levered 9% presented as loan yield | `GEN-07` (open; §3) |

**Nice-to-ask**

| ID | Question | Bad-answer signal |
|---|---|---|
| `HML-02` response (`03`) | "What is the geographic distribution of the loan book?" Ask for the state and metro table behind "12 states, no metro over 15%," plus the A–D grade mix by state. | Can't produce the table; concentration hidden in "other" |
| `Q-GP-04` | "How have your headcount and deal-monitoring capacity grown alongside AUM?" | AUM multiplied while the team stayed flat; no named asset manager or workout lead |
| `Q-DIST-02` | "When are capital calls expected, and what's the consequence of a missed or late call?" (only if the fund calls capital rather than taking it up front) | "Calls as needed" with no notice period; punitive dilution buried in the docs |
| `Q-LIQ-02` | "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?" | "As soon as we can"; a history of extensions |

(`Q-DS-01`, `Q-DS-02`, `Q-EXIT-01`, `Q-EXIT-02`, `Q-RISK-01`, `Q-RISK-02` and `Q-RISK-03` are equity-shaped and don't apply to a loan book with no exit cap. The fund-debt angle is covered by `Q-RISK-06`.)

---

## 9. Diligence Checklist

- **PPM / LPA / subscription agreement:** confirm the fee schedule, carry and hurdle, management-fee basis, investment period, term, redemption and gate terms, and where points, default interest and late fees go.
- **Background and regulatory:** SEC / state securities searches on the GP and principals, investor litigation, and **state lending licensure** in the 12 states. Form ADV Part 2 if the manager is an RIA (`02` provenance); Form D filing.
- **Audited fund financials:** name the auditor. Check that the realized loss history and recovery figures tie to audited statements, not marketing.
- **Loan tape:** loan-level as-is and ARV LTV (funded and committed), grade, state / metro, status, extensions and modifications, and REO held. Reconcile it to the 68% / 72% / 3.1% / 92% headline figures.
- **Valuation method:** independent appraisals vs broker price opinions (BPOs) or internal values. Review a sample of the valuations behind the LTV figures.
- **Defaulted-loan sample:** walk 3–5 resolved defaults from 2020 and 2022–23 from default through foreclosure or workout to final recovery and timeline.
- **Credit facility lender (if any):** facility size, advance rate, covenants, and what happens to LP distributions on a covenant breach.
- **Fund administrator / custody:** is there a third-party administrator, and who controls the cash?
- **LP references:** existing LPs who were invested through 2022–23, especially on distribution continuity.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** The core return story is disclosed and holds up on its face. The `01` essentials for this class are all present: LTV on both bases, default *and* recovery through 2020 and 2022–23, and geographic dispersion. Every one is at or better than category norms (68% as-is LTV; no metro over 15%; a 3.1% default / 92% recovery profile that implies ≈25bps of annual loss if 3.1% is an annual rate 🟡). The 9% net target is mid-range of the 8–10% norm and clears HYG by ≈417bps and the 2yr Treasury by ≈413bps. That is enough for a 3–5 year lock-up 🟢. The fee step-down is LP-friendly. No RED flag fires. This is a merits verdict, not an "as presented" label: the open items are conditions, not a reason to pass.

**Biggest swing factor: the gross-to-net bridge.** Only the management fee is disclosed. Undisclosed carry, servicing, or origination points kept by the GP could account for 50–300bps 🟡, which would turn a 9% target from "lightly charged, conservatively priced book" into "fully charged, aggressively priced book." The second swing is the definition behind the loss data: annual vs cumulative, dollar vs count, and recovery net vs gross of costs. In the bear case (defaults at 2×, recovery at 75%, 🔴 assumed), net falls to ≈7.3% and the HYG spread shrinks to ≈247bps, below the illiquidity hurdle.

**Conditions (all must clear before committing):**
1. A full fee schedule (`Q-FEE-01`, `Q-FEE-02`) showing that origination points, default interest and late fees go to the fund, and that any carry sits above a hurdle in the `02` 10–20% / 5–8% range, so that the 9% net reconciles to a gross yield inside 11–13%.
2. A reconciliation of LTV on ARV (72%) above LTV on as-is (68%), with as-is LTV on a fully committed basis (`Q-RISK-04`).
3. Loss data defined and tied to audited financials, with the extension and modification count disclosed (`Q-RISK-05`).
4. Fund term, lock-up and redemption terms in writing (`Q-LIQ-01`), plus fund-level leverage disclosed (`Q-RISK-06`).
5. GP co-invest in cash, plus a realized net-to-LP history by year (`Q-GP-01`, `Q-GP-02`), and a clean regulatory and licensing search (`Q-GP-03`).

**Who it suits.** An income-oriented LP who wants senior-secured, short-duration real-estate credit, can leave capital in for the (still unstated) fund term, and is comfortable that the return is capped at the coupon. It does not suit an LP who needs liquidity on short notice or wants equity upside.

**What would have to be true.** The book is unlevered or lightly levered. The GP's economics come mainly from the disclosed management fee, not from points it keeps. The 2020 and 2022–23 loss figures survive audit with extensions counted. If all three hold, 9% net for senior-secured bridge credit at a 68% as-is LTV is fair compensation for the risk and the lock-up.
