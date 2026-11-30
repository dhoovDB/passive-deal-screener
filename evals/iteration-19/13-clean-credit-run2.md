# Eval fixture 13
*Iteration-19 run 2, 2026-11-29, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 40c2e33bfd62 (LF).*

# Passive Deal Screen: Diversified BDC-style private credit fund

**Verdict: Pursue with conditions.** The structure is LP-friendly on every axis this deal type is usually weak on: leverage, how the IRR is presented, diversification, loss history, and incentive-fee design. The conditions are the numbers behind those disclosures, plus one fee fact: a fee charged on gross assets comes to about 3.1% of LP capital at 1.1x leverage.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value | Tag |
|---|---|---|
| Asset class | Private Credit (fund): senior secured corporate lending baseline per `01` | 🟢 |
| Deal type | Private credit fund, BDC-style, with fund-level leverage | 🟢 |
| Sponsor / adviser | Not stated | — |
| Geography | Not stated | — |
| Minimum investment | Not stated | — |
| Hold / lock-up / redemption terms | Not stated (`01` baseline for this class: 3–7 yrs) | — |
| Raise / fund size | Not stated ("large") | — |
| Claimed return | Net IRR stated on a levered basis, with the unlevered figure also shown. **The figures themselves were not included in what was shared for this screen.** | 🟢 (structure) / — (values) |
| Management fee | 1.5% on gross assets; 1.0% on the assets that push asset coverage below 200% | 🟢 |
| Incentive fee | Two-part, with a hurdle and a high-water mark. Rates, hurdle level, hurdle type and catch-up: Not stated | 🟢 (structure) / — (terms) |
| Fund leverage | ~1.1x, disclosed, "within the standard range" | 🟢 |
| Portfolio | 400+ loans, diversified across sectors. Average loan size, sector weights and seniority mix: Not stated | 🟢 / — |
| Credit history | Through-cycle default and recovery rates disclosed (values not shared) | 🟢 (disclosed) / — (values) |

---

## 2. Return Stress-Test

**What the return is made of.** A BDC-style credit fund earns contractual interest on its loans, minus credit losses, plus the spread between what the loans yield and what the fund pays on its own borrowings, minus fees. No exit-cap or terminal-value assumption drives it. The swing assumptions are therefore credit and financing assumptions, not property assumptions.

**Leverage amplification (arithmetic on stated terms).** 🟡 Reading "~1.1x" as debt-to-equity (the usual BDC convention), the fund holds about **2.1x its equity in loans**, with asset coverage of about **191%** (2.1 ÷ 1.1). So every 1 point of loss on the loan book costs LP capital about **2.1 points**.

| Swing assumption | Why it swings LP net |
|---|---|
| **1. Realized loss rate (default rate × (1 − recovery))** | `01`: recoveries are historically ~60–80% on defaults, with wide dispersion by vintage. Each 1 point of annual defaults costs the loan book 0.20–0.40 points at those recoveries, which is **≈0.42–0.84 points of LP NAV** at 2.1x assets to equity. 🟡 |
| **2. Cost and availability of fund-level leverage** | The levered return depends on the gap between loan yield and the fund's borrowing cost. If the facilities reprice or mature into a tighter market, that gap narrows on 1.1x of equity. Debt cost, fixed vs floating, and maturity ladder are not stated. 🔴 |
| **3. Base-rate path on the loan book** | If the loans float, falling base rates cut gross income directly. If the fund's borrowings are fixed, the squeeze is doubled. Whether the loans are fixed or floating is not stated. 🔴 |

| Scenario | Shape (no figures assumed beyond `01`/`05`) |
|---|---|
| **Base** | The stated levered net IRR, provided realized losses track the disclosed through-cycle default and recovery history. |
| **Bull** | Defaults below the through-cycle average, recoveries at the top of `01`'s 60–80% band, borrowing cost stable. Upside is capped, because a credit fund's best case is "coupons paid in full." |
| **Bear** | A stress-period default rate (the fund's own worst year from its disclosed history) at a 60% recovery (low end of `01`). Fund borrowings reprice upward while loan base rates fall. Each point of defaults costs ≈0.84 points of NAV, and the 2.1x assets-to-equity ratio that lifts the base case cuts just as hard here. |

**Net-to-LP vs the `05` comparator** (`scripts/benchmark_comparator.py`, deal type `private-credit` → HYG). The fund's net IRR figure was not shared, so the script was run at the ends of `01`'s 8–12% net range to show where the bar sits. These runs are illustrative only and decide nothing. 🟡

| Net IRR (illustrative, `01` range) | Lock-up (assumed) | Premium over HYG (4.83% 10yr) | Illiquidity hurdle | Script read |
|---|---|---|---|---|
| 8.0% | 5 yr | 317 bps | ~300–400 bps | CLEARS (thin) |
| 12.0% | 5 yr | 717 bps | ~300–400 bps | CLEARS comfortably |
| 8.0% | 7 yr | 317 bps | ~400–600 bps | THIN / FAILS |

- **The bar, in plain numbers** 🟢 (from `05`): the stated *levered net* IRR needs to be at least **≈7.8–8.8%** for a 3–5 yr lock-up, or **≈8.8–10.8%** for a 7–10 yr lock-up (HYG 4.83% + the `05` hurdle band).
- **Treasury floor** 🟢: the duration-matched 2yr is 4.87%, and for a 3–7 yr credit fund the true floor sits between that and the 10yr at 5.18%. At this snapshot the 10yr out-yields HYG's trailing 10yr return, so the Treasury is the tighter floor. An 8–12% net is ≈313–713 bps over the 2yr.
- **The test this fund makes possible, because it shows the unlevered figure** 🟢: compare the **unlevered** number to HYG + premium as well. HYG is itself unlevered high yield. If the unlevered figure clears HYG + the lock-up hurdle on its own, the LP is being paid for credit and illiquidity, and leverage is extra. If only the levered figure clears, the premium is being manufactured by leverage (`05` → private-credit row; `CREDIT-01`).
- **Dispersion caveat** (`05`, Preqin note): clearing the spread is necessary, not sufficient. Private-fund outcomes spread widely by manager and vintage, and private-credit marks are smoothed, so the fund's reported volatility understates its true risk.

---

## 3. Where LP Returns Come From

| Source | Share | Tag |
|---|---|---|
| In-place cash flow (loan interest) | The dominant source, structurally, for a performing-loan credit fund | 🟡 |
| Exit / terminal value | Not a material driver. Loans repay at par, there is no exit-cap bet, so the 60% exit-dependence test (`GEN-08`) does not apply. | 🟡 |
| Leverage | **Directly computable** as (levered net IRR − unlevered IRR) ÷ levered net IRR, because the fund shows both. Not computable here because neither figure was shared. | 🟢 (method) / — (value) |

**Read.** This deal type cannot be an exit story, but it can be a leverage story. The rule: if more than 60% of the levered net IRR comes from the levered/unlevered gap, the fund matches the financing-story pattern (`GEN-07`, via `CREDIT-01`). At 1.1x that is unlikely but possible if the unlevered yield is thin. Run that one division as soon as both figures are in hand; it settles the question. Neither `GEN-07` nor `GEN-08` fires on the stated terms.

---

## 4. Fee Stack Summary

| Fee (`02` → Private credit funds) | Stated | `02` norm / aggressive threshold | LP drag |
|---|---|---|---|
| Management fee | 1.5% on gross assets; 1.0% on the leverage tranche that takes coverage below 200% | 1–2% of committed / invested capital; aggressive **>2%** | **≈310 bps/yr of LP capital** 🟡 (see below) |
| Incentive fee, two-part | Hurdle + high-water mark; rates, hurdle level, hurdle type, catch-up not stated | 10–20% above a 5–7% hurdle; aggressive >25% or hurdle <5%; a soft hurdle with 100% catch-up is aggressive, a hard hurdle is more LP-favorable | Not computable from disclosure |
| Servicing fee | Not stated | 0.25–0.5% of loan balance | Not stated |
| Fund-level leverage costs | ~1.1x, disclosed; borrowing cost not stated | *Variable*; >1.5x equity = compounded credit risk | Embedded in the levered return; cost not stated |
| Admin / IR / fund operating expenses | Not stated | $1–3k per LP or 0.1–0.3% of capital | Not stated |

**The fee-base finding** 🟡 (arithmetic on stated terms, reading 1.1x as debt-to-equity). The fee is charged on **gross assets**, which is 2.1x equity. Assets up to 2.0x equity (the point where coverage hits 200%) carry 1.5%, which is 3.0% of NAV. The remaining 0.1x carries 1.0%, which is 0.1% of NAV. Together that is **≈3.1% of LP capital per year**, before any incentive fee. Expressed on the same basis as `02`'s capital-based norm, this is above the >2% aggressive threshold. The 1.0% tier means the adviser earns less on the most-levered dollars, which partly offsets the incentive to add leverage. The fee is still paid on borrowed money as well as LP money. The stated net IRR already has this fee taken out, so it does not invalidate the net. It does mean the loan book has to earn about 310 bps a year just to cover the management fee.

**Fee drag** (`scripts/fee_drag_calculator.py`, management fee entered as a 3.1% annual fund fee on LP capital; acquisition, disposition, asset-management, admin and servicing entered as 0 because none were disclosed):

- **Total gross-to-net drag computable from disclosure: ≈310 bps/yr.** 🟡 This is the floor. It excludes the incentive fee, servicing, operating expenses and the cost of fund borrowing, none of which is disclosed.
- **Illustrative all-in range: ≈380–540 bps/yr.** 🔴 Every input beyond the management fee is ASSUMED: 14% gross levered return on equity, a 5-yr hold, and `02`'s incentive range. At 10% over a 7% hard hurdle, the incentive fee adds 69 bps and net lands ≈10.2%. At 20% over a 5% hurdle with 100% catch-up, it adds 228 bps and net lands ≈8.6%. Two caveats on the model: it has a single carry tier where a BDC's incentive fee has two parts (income and capital gains), and it computes the incentive on gross before the management fee, which overstates. These assumed figures are §6 gaps, not findings.

**Bottom line for §4:** the management fee is fully computable and heavy in LP-capital terms. Whether the total drag is acceptable depends on incentive-fee terms that weren't disclosed (→ `Q-FEE-01`, `Q-FEE-04`). Fees were partly disclosed, so `GEN-16` does not fire, but the incentive terms are a must-ask.

---

## 5. Red Flags

**RED:** none on the stated terms.

**YELLOW**
- **`GEN-11` Distribution schedule not disclosed (YELLOW).** A net IRR is stated but there is no distribution schedule or payout policy. For an income-oriented credit vehicle the J-curve risk is lower than in equity, but the LP still can't see whether income is paid out or reinvested, or whether part of the income is non-cash (PIK). → `Q-DIST-01`. 🟢 (absence) / 🟡 (severity)

**Material, but no `03` flag ID**
- **Fee on gross assets ≈3.1% of LP capital at 1.1x leverage** (§4). The fee rises with leverage and asset growth regardless of LP return. Not a RED, because the fee is disclosed and the 1.0% tier mitigates it, but it is the largest known drag line. → `Q-FEE-01`. 🟡

**Considered, not fired, with the reason**
- `CREDIT-01` Fund leverage stacked on loan leverage: **not fired.** 1.1x is below `02`/`03`'s 1.5x trigger, and the fund shows both the levered and the unlevered IRR, which is exactly the good-answer signal for `Q-RISK-06`. Residual: confirm the leverage cost and that the unlevered figure is net of fees on the same basis. 🟢
- `CREDIT-02` Sector concentration: **not fired.** 400+ loans across sectors; still confirm the largest single-sector weight (`Q-RISK-06` context; §6). 🟢 / 🟡
- `HML-03` / `HML-04` Default / recovery not disclosed: **not fired.** Both are disclosed, through-cycle. Confirm the window covers 2020 and 2022–23 (`Q-RISK-05`). 🟢
- `HML-05` No management-fee step-down: **can't tell.** The fee is on gross assets with no investment-period / post-investment-period distinction stated. → `Q-FEE-01`. 🔴
- `HML-01` LTV on ARV, `HML-02` geographic concentration: **not applicable / not fired.** This is corporate lending, not renovation bridge lending; geography isn't stated but 400+ loans make single-metro concentration unlikely (§6).
- `GEN-07` financing story / `GEN-08` exit-dependent IRR: **not fired** (§3). `GEN-07` stays testable with the levered/unlevered figures.
- `GEN-09` debt maturity inside the hold: **not fired.** Neither the fund's borrowing maturities nor the hold is stated, so the trigger has nothing to run on. Probe via `Q-RISK-01`.
- `GEN-16` No fee or waterfall disclosure: **not fired.** The fee structure is disclosed; the incentive-fee parameters are a must-ask gap (`Q-FEE-01`).
- `GEN-13` No downside case: **can't tell** (`Q-DS-03`).
- GP behavior, `GEN-01`, `GEN-02`, `GEN-04`, `GEN-05`, `GEN-14`, and affiliate fees `GEN-06`: **can't tell.** Sponsor, co-invest, track record and affiliates are all unstated. These are unverified, not cleared (§7, §8).

**Clusters:** none. One YELLOW and one unflagged fee observation do not form a cluster.

---

## 6. Missing Disclosures

Against `01`'s private-credit essential disclosures and `02`'s private-credit fee inventory:

| Missing item | Baseline source | Why it matters |
|---|---|---|
| **Seniority position** (first-lien / unitranche / second-lien / mezz mix) | `01` essential | `01`'s ~60–80% recovery band assumes senior secured. Junior paper recovers less, and the 2.1x assets-to-equity ratio amplifies the difference. |
| **Average loan size** | `01` essential | 400+ loans could still be top-heavy. A few large loans would carry concentration risk that the loan count hides. |
| **Sector weights / largest sector** | `01` essential (stated only as "diversified") | Correlated default risk (`CREDIT-02`). |
| **Default and recovery figures, and window** | `01` essential (disclosed; values not shared) | Whether "through-cycle" includes 2020 and 2022–23. |
| **Net IRR figures (levered and unlevered), basis, period, realized vs marked** | `05`, `GEN-05`/`GEN-14` | §2's comparator test and §3's leverage-share test both need them. |
| **Incentive fee terms** (income-fee rate, hurdle level, soft vs hard, catch-up %, capital-gains fee basis, high-water-mark / lookback mechanics) | `02` Private credit | Decides whether the incentive layer is in-range or aggressive. |
| **Servicing, admin and fund operating expenses** | `02` | Undisclosed lines are still paid. |
| **Fund borrowing terms** (cost, fixed/floating, maturity ladder, covenants) | `02` fund-level leverage costs | Swing assumption 2. |
| **Loan rate type** (floating vs fixed) | `01` key LP risks (vintage / cycle exposure) | Swing assumption 3. |
| **Hold / lock-up / redemption mechanics** | `01` (3–7 yr baseline), `05` illiquidity framework | Sets which illiquidity hurdle applies (≈300–400 vs ≈400–600 bps). |
| **Distribution schedule / payout policy** | `GEN-11` | Cash vs PIK income, payout vs reinvestment. |
| **Sponsor identity, co-invest, realized track record, affiliates** | `03` GP behavior; `04` | Alignment can't be scored (§7). |
| **Minimum, fund size, geography** | §1 snapshot | Basic terms. |

These are residual gaps on a deal that discloses its core risk story (leverage, IRR basis, diversification, loss history). They are **conditions, not grounds for "insufficient disclosure."**

---

## 7. GP Alignment

| Item | Status | Tag |
|---|---|---|
| GP co-investment (cash, pari-passu?) | Not stated. **Unverified.** | — |
| Realized-only net-to-LP track record | Not stated whether the stated IRR is realized or marked, fund-level or LP-level. **Unverified.** | — |
| Incentive-fee alignment | Hurdle + high-water mark is the LP-protective shape `02` describes ("usually with a high-water mark (no carry on losses recouped)"): no incentive fee until the LP has earned the hurdle and losses have been made good. Its strength depends on the hurdle type and catch-up, which are not stated. | 🟢 (structure) / 🔴 (terms) |
| Management-fee alignment | The gross-asset base pays the adviser more as assets and leverage grow, regardless of LP return. The 1.0% tier on assets past the 200% coverage line reduces, but does not remove, that pull. | 🟡 |
| Affiliate fees | Not stated (`GEN-06`). Any transaction, structuring or servicing fees the adviser keeps from borrowers would sit outside the stated fee stack. **Unverified.** | — |
| Regulatory history | Not stated (`GEN-02`). **Unverified.** | — |

---

## 8. Questions for the GP

**Must-ask**

| ID | Question | Bad-answer signal (the specific dodge) | `03` ref |
|---|---|---|---|
| `Q-FEE-01` | "Can you provide the complete fee schedule, including income-fee rate, hurdle level, catch-up, capital-gains fee basis, high-water-mark mechanics, servicing, operating expenses, and whether the fee steps down at any point?" | "Standard market fees"; partial list; "the PPM has it" without producing it; fees surface only after commitment. | `GEN-16`, `HML-05` |
| `Q-FEE-04` | "What hurdle does the LP earn before the incentive fee is paid, is it a hard or a soft hurdle, and does a shortfall carry forward (cumulative)?" | Hurdle below `02`'s 5% floor or absent; non-cumulative; a soft hurdle with a 100% catch-up described as "standard." | (`02` hurdle thresholds; equity flags `EQUITY-04`/`05` don't apply to this deal type) |
| `Q-FEE-03` | "How does the high-water mark / capital-gains incentive work: is it measured on cumulative realized gains net of realized and unrealized losses, and can incentive fees already paid be clawed back?" | Can't explain how losses offset gains; incentive measured period-by-period with no lookback; "you get paid when we get paid." | (waterfall probe; `EQUITY-01`/`02` don't apply to this deal type) |
| `Q-RISK-06` | "What is the fund's leverage ratio, what does that leverage cost, and is the quoted LP IRR levered or unlevered?" | *Largely answered already (good signal).* Residual dodge: an unlevered figure that is gross of fees while the levered one is net; leverage cost withheld; "leverage is conservative" with no number. | `CREDIT-01` |
| `Q-DS-02` | "What is the unlevered return, net of fees on the same basis as the levered figure?" | Treats the levered IRR as the only relevant figure; the unlevered number turns out to be on a different fee basis. | `GEN-07` |
| `Q-RISK-05` | "What are your historical default and realized recovery rates, including through 2020 and 2022–23, and how do you define default (restructurings, PIK toggles, amendments)?" | Default without recovery (or the reverse); "we've never had a loss"; silence on 2022–23; a narrow default definition that leaves out amend-and-extend workouts. | `HML-03`, `HML-04` |
| `Q-DS-03` | "What is the return under a bear case: stress-period defaults, low-end recoveries, higher borrowing cost?" | A single-point projection with no downside; "we underwrite conservatively" with nothing to show; the bear case is still a gain. | `GEN-13` |
| `Q-RISK-01` | "When do the fund's credit facilities and notes mature relative to the fund's life or my lock-up, and what is the refinance or extension plan?" | Borrowings mature inside the hold; "we'll refinance" with no terms; no plan if credit markets shut. | `GEN-09` |
| `Q-DIST-01` | "What is the distribution schedule and payout policy, and what share of income is cash vs PIK?" | "We'll distribute when the portfolio supports it" with no policy; an IRR quoted with no distribution timing; silence on PIK. | `GEN-11` (fired) |
| `Q-LIQ-01` | "What are my options if I need to exit before the fund's term ends: redemption windows, caps, gates?" | "A secondary market may develop"; "we'll try to accommodate"; silence, meaning illiquid with the lock-up undisclosed. | — |
| `Q-GP-01` | "How much of your own capital is in this fund, on the same terms as LPs?" | "Our sweat equity is our investment"; co-invest is a fee waiver, not cash; a token amount on better terms than LPs. | `GEN-01` |
| `Q-GP-02` | "Can you restate your track record as net-to-LP returns on fully realized, exited loans and funds only?" | Only fund-level or gross figures; "most loans are still performing"; can't separate realized from marked. | `GEN-05`, `GEN-14` |
| `Q-GP-03` | "Have you or your principals faced any regulatory action, enforcement, or investor litigation?" | "Nothing material"; blames the regulator or LP; a search surfaces something not disclosed. | `GEN-02` |
| `Q-FEE-02` | "Which service providers are adviser-affiliated, and does the adviser keep any origination, structuring or servicing fees paid by borrowers?" | "All arm's-length" without naming providers; borrower-paid fees kept by the adviser, undisclosed; no benchmark offered. | `GEN-06` |

**Nice-to-ask**

| ID | Question | Bad-answer signal | `03` ref |
|---|---|---|---|
| `Q-GP-04` | "How have headcount and loan-monitoring capacity grown alongside AUM?" (400+ loans is a monitoring load) | AUM multiplied while the team stayed flat; "we're lean and efficient" as the whole answer; no named portfolio-monitoring owner. | `GEN-04` |
| `Q-DIST-02` | "If this is a drawdown structure, when are capital calls expected, and what happens on a missed call?" | "Calls as needed" with no notice period; punitive dilution buried in the docs. | — |
| `Q-LIQ-02` | "When are tax documents delivered each year, and have you met that window historically?" | "As soon as we can"; a history of extensions; no answer. | — |

Not applicable to this deal type, so not asked: `Q-RISK-02` (rate cap), `Q-RISK-03` (rent roll / T-12), `Q-RISK-04` (as-is LTV), `Q-EXIT-01`/`Q-EXIT-02` (exit cap / refi), `Q-MKT-01`/`Q-MKT-02` (property submarkets).

---

## 9. Diligence Checklist

- [ ] **Offering documents and advisory agreement:** confirm the exact management-fee wording (which assets are charged 1.0%), every incentive-fee parameter, the high-water-mark/lookback mechanics, and the expense cap or pass-through.
- [ ] **Schedule of investments:** verify the 400+ loan count, average and largest position size, sector weights, seniority mix, and fixed vs floating.
- [ ] **Default and recovery methodology:** get the definition of default, the window (2020 and 2022–23 included?), and whether restructurings and PIK conversions count as defaults.
- [ ] **Audited financials and valuation process:** independent auditor; third-party valuation of hard-to-value loan marks. Private-credit marks are smoothed (`05`), so check how often marks are independently tested.
- [ ] **Fund borrowings:** facility and note terms, pricing, covenants, maturity ladder, asset-coverage cushion vs the 200% line (≈191% at 1.1x, 🟡).
- [ ] **Adviser background / regulatory check:** SEC Form ADV (fee schedules and disclosures, per `02` provenance), enforcement and litigation searches on the adviser and principals.
- [ ] **Track record:** realized, net-to-LP results for prior vehicles, including any that ran through 2020 and 2022–23.
- [ ] **Liquidity terms:** redemption or repurchase mechanics, caps and gates, and any early-exit discount.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Reasoning.** This is the clean version of a deal type that usually fails on the very disclosures this fund makes. Leverage is moderate (1.1x, below the 1.5x line where `02`/`03` call it compounded credit risk). The IRR is shown levered *and* unlevered, which defuses the main private-credit trap (`CREDIT-01`). The book is broad (400+ loans across sectors). Default *and* recovery history is disclosed through-cycle. The incentive fee has both a hurdle and a high-water mark. No RED fires. The only flag is a YELLOW on distribution timing (`GEN-11`). Nothing in the GP-behavior or structural categories fires on stated terms, and the core return story is disclosed, so neither a merits Pass nor an insufficient-disclosure Pass is warranted.

**Biggest swing factor:** the realized loss rate on the loan book. At 1.1x leverage, each point of loss on the loans costs LP capital about 2.1 points. That makes seniority mix and the actual default/recovery figures (including 2020 and 2022–23) the facts that decide this fund. Close behind is the fee base: about 310 bps a year of LP capital goes to the management fee before any incentive fee (§4).

**Conditions to clear before committing:**
1. **The stated levered net IRR clears HYG + the lock-up hurdle:** at least ≈7.8–8.8% for a 3–5 yr lock-up, ≈8.8–10.8% for 7+ yrs, and above the 4.87–5.18% Treasury floor by a real margin (`05`).
2. **The unlevered figure, on the same fee basis, clears HYG on its own,** and leverage supplies no more than 60% of the levered net (§3). Otherwise the spread is leverage, not credit skill (`CREDIT-01`, `GEN-07`).
3. **Incentive-fee terms land inside `02`'s range:** ≤20% (aggressive >25%), hurdle ≥5%, and not a soft hurdle with a 100% catch-up (`Q-FEE-01`, `Q-FEE-04`, `Q-FEE-03`).
4. **The loan book is predominantly senior secured,** and the disclosed default/recovery window includes 2020 and 2022–23 (`Q-RISK-05`).
5. **Redemption/lock-up terms are disclosed and acceptable** (`Q-LIQ-01`), and the distribution policy shows cash vs PIK income (`Q-DIST-01`).
6. **Alignment is verified:** cash co-invest, realized net-to-LP track record, clean regulatory record, disclosed affiliate and borrower-paid fees (`Q-GP-01`, `Q-GP-02`, `Q-GP-03`, `Q-FEE-02`).

**Who it suits:** an income-seeking LP who accepts high-yield-like corporate credit risk amplified by moderate fund leverage, can live with limited liquidity for the fund's term, and accepts a fee charged on gross assets in exchange for diversification and institutional disclosure.

**What would have to be true:** the net figure comfortably clears the `05` bar after a ~310 bps management fee; the unlevered figure shows real credit spread before leverage; losses through 2020 and 2022–23 stayed within the disclosed through-cycle history; and the incentive fee is a hard or fair-catch-up hurdle at or below 20%. If conditions 1 or 2 fail, the lock-up is uncompensated, and the verdict moves to Pass on the merits.
