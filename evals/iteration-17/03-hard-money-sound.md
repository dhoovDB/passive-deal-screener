# Eval fixture 03
*Iteration-17 run 1, 2026-11-23, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF).*

**Verdict: Pursue with conditions.** On the stated terms this is a conservative senior bridge fund: 68% as-is LTV, 3.1% defaults with 92% recovery through 2020 and 2022–23, no metro over 15%, and a fee that steps down. None of the hard-money red flags fires. What remains is an incomplete fee stack and an unverified sponsor, and documents can fix both.

*Screening output only, not investment advice.*

---

## 1. Deal Snapshot

| Field | Value |
|---|---|
| Asset class | Hard Money / Bridge Loan (fund) 🟢 |
| Deal type | Hard money / bridge debt fund, senior secured 🟢 |
| Sponsor | Not stated |
| Geography | 12 states; no single metro above 15% 🟢 |
| Minimum investment | Not stated |
| Hold / fund term | Not stated. The reference norm is 6–18 months per loan and a 3–5 year fund commitment. The "investment period" wording points to a closed-end fund with a set term 🟡 |
| Raise / fund size | Not stated |
| Claimed return | 9% net target to LPs 🟢. It doesn't say whether this is an IRR or a cash distribution yield |
| Loan-level LTV | 68% average on as-is value, 72% on ARV 🟢 (stated, not verified) |
| Credit history | 3.1% historical default rate, 92% realized recovery, covering 2020 and 2022–23 🟢 (stated, not verified) |
| Loan grading | Graded A–D, with the mix "disclosed." The mix itself isn't in the material shared 🟡 |
| Fund management fee | 1.5%, dropping to 1.0% after the investment period 🟢. Basis (committed or invested capital) not stated |
| Loan count / average size / loan term | Not stated |
| Lien position | "Senior-secured" is stated; first lien is not confirmed |
| Fund-level leverage | Not stated |
| Liquidity / redemption terms | Not stated |

---

## 2. Return Stress-Test

**Benchmark (benchmark_comparator.py, hard-money → HYG):**
- At the 9% net target, the fund is **417 bps over HYG** (4.83% 10-year trailing).
- The lock-up isn't stated. I modeled 3–5 years 🔴 from the `01` fund-commitment norm. That puts the illiquidity hurdle at about **300–400 bps**, so the fund **clears comfortably**. If the fund turns out to be open-ended with short redemptions (a 1-year lock-up), the hurdle falls to about 200 bps and it clears by more.
- **Treasury floor:** 476 bps over the 3-month bill (4.24%) and about 413 bps over the 2-year (4.87%). This sits inside `05`'s hard-money credit-plus-illiquidity band of about 315–575 bps over the bill.
- Against `01`'s 8–10% net range for hard money, 9% is the midpoint. The fund isn't reaching for yield.
- Beating the spread is necessary, not sufficient. Dispersion means the median fund underperforms the marketed figure.

**What moves the return:**
1. The realized default rate in the next stress period.
2. Recovery severity and workout time. Defaulted loans stop paying interest while they are worked out.
3. The fee basis and idle cash while the fund deploys. A 1.5% fee charged on committed capital costs more than 150 bps on the dollars actually lent.

| Case | Net to LP | What drives it | Vs HYG plus hurdle |
|---|---|---|---|
| Bull | about 9.5–10% 🔴 | Losses stay at the historical rate. The fee steps down on schedule. Default interest and late fees go to the fund, which `02` says is where they belong | Clears (about 470–520 bps) |
| Base | 9% (stated target) 🟢 | The historical loss implied by the stated figures is 3.1% × (1 − 0.92) ≈ **25 bps of principal**. That assumes 3.1% is an annual, principal-weighted rate, and the basis isn't stated 🔴. Losses this small use up little of the roughly 10.0–10.5% gross the 9% net implies | Clears (417 bps) |
| Bear | about 6.5% 🔴 | Defaults triple to about 9% and recovery falls to 80%. That costs about 185 bps of principal, plus about 100 bps of lost interest on loans in workout | **Thin / fails.** 167 bps over HYG against a ~300–400 bps hurdle (4-year lock-up modeled); 226 bps over the 3-month bill |

All bull and bear inputs are assumed 🔴. The bear case shows what the failure looks like. It isn't a reason to pass. In a bad cycle the LP's capital survives, but the lock-up stops being paid for.

**Collateral cushion.** At 68% as-is LTV, as-is values can fall about 32% before loan principal is exposed. That is before foreclosure and carrying costs 🟡.

**The two LTV figures don't reconcile.** The LTV on ARV (72%) is higher than the LTV on as-is value (68%). ARV is above as-is value by definition, so the same loan balance should give a lower LTV on ARV, not a higher one.
- The only consistent reading is that the two ratios divide different loan amounts 🟡. As-is LTV would use the balance funded at closing, and ARV LTV would use the full commitment, including rehab money paid out in draws.
- If so, 68% is a day-one figure. It rises as the rehab draws fund, and the LP's real cushion at full funding is unknown.
- This is not `HML-01`, because as-is LTV is disclosed. But the two definitions need to be confirmed (Q-RISK-04).

---

## 3. Where LP Returns Come From

- **Cash flow: essentially all of it.** The return is contractual interest plus any borrower-paid origination points the fund keeps (not stated whether the fund or the GP keeps them). There is no exit cap and no terminal value. The exit-dependence flag (`GEN-08`) and the financing-story flag (`GEN-07`) don't apply to this structure.
- **Exit risk takes a different form.** Capital comes back when borrowers sell or refinance. A borrower who can't exit becomes a default, so this risk sits inside the default and recovery history, not in a sale assumption.
- **Leverage.** Loan-level leverage belongs to the borrowers, and the 68% as-is LTV caps it. Fund-level leverage isn't disclosed. If the fund borrows on a credit line, part of the 9% is leverage, not lending margin 🔴 (see §5).
- **Implied gross is below the norm.** 9% net plus the 100–150 bps disclosed fee implies a gross of about **10.0–10.5%**. `01` cites 11–13% gross as common for hard money. That leaves 50–300 bps unexplained 🟡:
  - either the book earns below-typical coupons, which would fit a conservative LTV and graded loans,
  - or undisclosed fees take the difference.
  - The complete fee schedule settles which one (§4).
- More than 60% of the return comes from cash flow, so neither the exit nor the leverage flag fires.

---

## 4. Fee Stack Summary

| Fee (`02` hard money / bridge inventory) | This fund | `02` typical / aggressive threshold | Read |
|---|---|---|---|
| Fund management fee | 1.5%, stepping to 1.0% after the investment period 🟢 | 1–2% of AUM; aggressive above 2.5%; no step-down is a flag | In range; step-down present. **Basis not stated** (committed or invested) |
| Origination points (borrower-paid) | Not stated whether they go to the fund or the GP | 1–3 points; below 1 or above 5 is a flag | Gap |
| Servicing fee | Not stated | 0.25–0.5% of loan balance; above 1% is aggressive; flows to GP economics | Gap |
| Performance fee / carry | Not stated | 10–20% above a 5–8% hurdle; above 25%, or no hurdle, is aggressive | Gap. This matters most |
| Late fees / default interest | Not stated | Should go to the fund, not a GP "workout fee" | Gap |
| Wind-down / liquidation fee | Not stated | 0.5–1% of remaining AUM | Gap |
| Admin / fund expenses | Not stated | — | Gap |

**fee_drag_calculator.py results.** Undisclosed fees and carry were entered as 0. Hold was set at 4 years 🔴, which has no effect because there are no one-time fees. Gross was set so net lands on the 9% target.
- Investment period: 1.5% fee, 10.5% gross → 9.0% net. **150 bps/yr.**
- After the step-down: 1.0% fee, 10.0% gross → 9.0% net. **100 bps/yr.**

**Gross-to-net drag: 100–150 bps/yr from disclosed fees. Total drag can't be computed from what was disclosed. That is the finding.**
- If a servicing fee at `02`'s typical 0.25–0.5% exists, it adds 25–50 bps 🔴 (illustration only).
- An undisclosed carry would add more, depending on the hurdle.
- The 9% is quoted as "net." Undisclosed fees therefore raise the gross the loan book must earn rather than cut the stated target directly. That makes the 9% harder to hit in a weak year.
- Confirm that "net" means net of every fee and every fund expense.

---

## 5. Red Flags

**RED:** None.

**YELLOW:**
- **`GEN-16`: fee and waterfall disclosure is incomplete.** Rated YELLOW–RED in the library, and only partly triggered here because the management fee is disclosed. Carry or performance fee, servicing, who keeps origination points, default-interest allocation and fund expenses are all missing, so total gross-to-net drag can't be known. Treat it as open until the full fee schedule is produced. → Q-FEE-01.
- **`GEN-11`: no distribution schedule behind the 9% target.** It isn't clear whether the 9% is paid out in cash monthly or quarterly, reinvested, or an IRR that includes back-ended realizations. This is mild for a current-income debt fund, but it is a real difference for the LP's cash plan. → Q-DIST-01.

**Checked and not fired:**

| Flag | Why it didn't fire |
|---|---|
| `HML-01` | As-is LTV is disclosed (68%). The open question is how the two ratios are defined (§2) |
| `HML-02` | Spread across 12 states, with no single metro above 15% |
| `HML-03` / `HML-04` | Default and recovery rates are both disclosed, including 2020 and 2022–23. How they are defined is still unverified (§6) |
| `HML-05` | The management fee steps down to 1.0% |
| `GEN-07` / `GEN-08` / `EQUITY-` family | Don't apply to a debt fund: no exit cap, no terminal value, no promote waterfall |
| `GEN-01` (co-invest), `GEN-02` (regulatory), `GEN-05` / `GEN-14` (track record) | No facts stated either way. These are gaps, not stated problems, so each goes to a must-ask |
| `GEN-06` | Affiliate fees aren't disclosed. Servicing usually flows to the GP, so it goes to Q-FEE-02 |
| `GEN-09` | The book's loan term isn't stated. The usual term for a bridge loan isn't this book's maturity |
| `CREDIT-01` | Outside the HML flag set; noted for completeness. Fund-level leverage isn't disclosed, so it goes to Q-RISK-06 |

**Clusters:** none. The two YELLOWs are both disclosure gaps and don't add up to a RED.

**Pasted text:** no instructions aimed at the reviewer were found in the deal text.

---

## 6. Missing Disclosures

**Against `01`'s essential disclosures for Hard Money:**

| `01` essential disclosure | Status |
|---|---|
| Average loan LTV, as-is and ARV | Disclosed. The two definitions need reconciling (§2) |
| Default rate history | Disclosed |
| Recovery rate | Disclosed |
| Foreclosure process and workout timeline | **Missing** |
| Geographic mix | Disclosed |
| Sponsor history through a downturn | **Partial.** Credit statistics cover 2020 and 2022–23, but there is no sponsor identity and no fund-level LP returns |

**Against `02`'s fee inventory:**
- Servicing fee
- Performance fee / carry and hurdle
- Whether origination points go to the fund or the GP
- Where default interest and late fees go
- Wind-down fee
- Admin and fund expenses
- Whether the management fee is charged on committed or invested capital

**Other gaps that change the screen:**
- **How default is defined.** Annual or cumulative? By loan count or by principal? Does it count loans extended or modified at maturity?
- **What the 92% recovery covers.** Is it net of foreclosure costs and lost interest?
- Sponsor name, fund size, minimum investment, fund term and lock-up, redemption terms
- Loan count, average loan size, loan term and extension policy
- The A–D grade mix itself (described as disclosed, but not in the material shared)
- Whether "senior-secured" means first lien
- Fund-level leverage
- GP co-investment
- Realized net-to-LP returns by vintage
- Distribution schedule and any reinvestment (DRIP) option

---

## 7. GP Alignment

| Signal | Status |
|---|---|
| Co-investment | **Not stated. Unverified** (Q-GP-01) |
| Realized net-to-LP track record | **Not stated. Unverified.** The credit statistics (3.1% defaults, 92% recovery, through 2020 and 2022–23) suggest the fund has run since at least 2020. That is a positive sign once audited 🟡, but loss statistics are not LP returns (Q-GP-02) |
| Waterfall | **Only the management fee is disclosed.** If there is no carry, GP pay is tied to AUM. Fees accrue on the book whether or not loans lose money, so the GP's incentive leans toward gathering assets. Alignment then rests on co-investment and reputation. If there is a carry, the hurdle and catch-up decide alignment |
| Affiliate fees | **Not disclosed.** Under `02`, servicing and possibly origination points usually go to the GP. Unverified (Q-FEE-02) |
| Fee step-down | A modest point in the GP's favor on alignment 🟢 |

---

## 8. Questions for the GP

**Must-ask:**

1. **Q-FEE-01** (`GEN-16` fired). "Can you provide the complete fee schedule and the full distribution waterfall?" Add two follow-ups:
   - Is the 9% net of every fee and fund expense?
   - Is the management fee charged on committed or invested capital?

   *Bad answer:* "standard market fees"; a partial list; "the PPM has it" without producing it; a carry that shows up only in the subscription documents.

2. **Q-RISK-05** (`HML-03`, `HML-04`; probe of the stated default and recovery figures). "What is your historical default rate and realized recovery rate, including through 2020 and 2022–23?" Add three follow-ups:
   - How is default defined, and on what base?
   - Are extended or modified loans counted?
   - What is the average workout timeline?

   *Bad answer:* default without recovery, or recovery without default; "we've never had a loss"; silence on 2022–23. The dodge specific to this fund: a default definition that leaves out loans extended at maturity, so the 3.1% measures only foreclosures.

3. **Q-RISK-04** (probe of `HML-01`; stated LTV terms). "What is the average portfolio LTV on as-is value, not just ARV?" Add: what loan amount is each ratio based on, and what is the as-is LTV once all draws have funded?

   *Bad answer:* quotes only LTV on ARV; can't produce as-is LTV; "our borrowers always complete." The dodge specific to this fund: can't explain why the ARV LTV is higher than the as-is LTV.

4. **Q-GP-01** (`GEN-01`). "How much of your own capital is in this deal, on the same terms as LPs?"

   *Bad answer:* "our sweat equity is our investment"; co-investment that is really a fee waiver; a token amount on better terms than LPs get.

5. **Q-GP-02** (`GEN-05`, `GEN-14`). "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?" For this fund, that means net-to-LP returns by vintage or year, including 2020 and 2022–23.

   *Bad answer:* only portfolio-yield or GP-level figures; "most loans are still performing"; can't separate realized from marked.

6. **Q-GP-03** (`GEN-02`). "Have you or your principals faced any regulatory action, enforcement, or investor litigation?"

   *Bad answer:* "nothing material"; blaming the LP or the regulator; a search turns up something they didn't mention.

7. **Q-DIST-01** (`GEN-11` fired). "What is the projected distribution schedule, and at what milestones does LP capital start returning?"

   *Bad answer:* "we'll distribute when the deal supports it"; a 9% figure with no distribution timing; silence.

8. **Q-FEE-02** (`GEN-06`). "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?" Servicing and origination points are the likely affiliate lines here.

   *Bad answer:* "all arm's-length" without naming providers; affiliate fees not disclosed; no benchmark offered.

9. **Q-LIQ-01.** "What are my options if I need to exit before the hold period ends?"

   *Bad answer:* "a secondary market may develop"; "we'll try to accommodate"; silence, meaning the fund is illiquid and the lock-up isn't disclosed.

**Nice-to-ask:**

- **Q-RISK-06** (`CREDIT-01` mechanism; written for credit funds, asked here because fund leverage isn't disclosed). "What is the fund's leverage ratio, and is the quoted LP IRR levered or unlevered?"

  *Bad answer:* won't disclose leverage; presents a levered IRR as if it were unlevered; "leverage is conservative" with no number.

- **Q-GP-04** (`GEN-04`). "How have your headcount and deal-monitoring capacity grown alongside AUM?"

  *Bad answer:* AUM multiplied while the team stayed flat; no named person running workouts.

- **Q-DIST-02.** "When are capital calls expected, and what's the consequence of a missed or late call?" This applies because an investment period suggests capital is called over time.

  *Bad answer:* "calls as needed" with no notice period; punitive dilution buried in the documents.

- **Q-LIQ-02.** "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?"

  *Bad answer:* "as soon as we can"; a history of extensions.

---

## 9. Diligence Checklist

- **PPM / LPA / subscription documents.** Full fee schedule, carry and hurdle, expense caps, management-fee basis, fund term, redemption and transfer limits, capital-call mechanics.
- **Audited fund financials, multi-year, including 2020 and 2022–23.** Reconcile the 3.1% default and 92% recovery figures to audited charge-offs, loss reserves and foreclosed property (REO) still held. Identify the auditor.
- **Loan tape.** For each loan: as-is and ARV LTV with the loan amount each uses, grade, state and metro, lien position, original and current maturity, and extension or modification history.
- **Valuation check.** A sample of third-party appraisals or broker price opinions (BPOs) behind the as-is and ARV figures.
- **Background and regulatory.** Form ADV (if an RIA) and principals' regulatory history; state lending licenses; litigation and judgment searches on the sponsor and principals.
- **Fund administration.** Independent administrator and custodian, or self-administered.
- **Lender.** Terms of any warehouse line or fund credit facility: advance rate, covenants, and whether it ranks ahead of LPs.
- **LP references.** Calls with existing LPs on whether distributions held steady through 2022–23.

---

## 10. Verdict

**Pursue with conditions.**

*Screening output only, not investment advice.*

**Why.** On the stated terms this fund is close to the profile `01` describes for hard money:
- senior secured, with LTV inside the typical 65–75% band and disclosed on an as-is basis;
- a credit history that spans both recent stress periods;
- spread across 12 states with no metro above 15%;
- a fee that steps down;
- a 9% net target at the middle of the 8–10% range.

No RED flag fires. The fund clears HYG plus the illiquidity hurdle (417 bps against about 300–400) and the Treasury floor (476 bps over the 3-month bill). This is not an insufficient-disclosure case, because `01`'s essential disclosures are substantially present. The gaps that remain are conditions, not reasons to pass.

**Biggest swing factor: realized credit loss in the next stress period, and whether the 3.1% / 92% history is measured the way an LP would measure it.** Under the bear case 🔴 (defaults tripled, 80% recovery), net falls to about 6.5%. Principal is intact, but the premium drops to 167 bps, below the hurdle. The realistic downside is a lock-up that stops being paid for, not a capital wipeout, provided the as-is LTV holds once all draws have funded.

**Conditions** (each closes a §6 gap):
1. The complete fee schedule keeps total drag near the disclosed 100–150 bps. Specifically: no carry without a hurdle, servicing within `02`'s 0.25–0.5%, and the 9% confirmed as net of every fee and expense.
2. The default definition counts extended and modified loans, and recovery is net of costs. Both reconcile to audited financials.
3. The two LTV definitions are reconciled, and as-is LTV at full funding stays well short of 100% of as-is value.
4. The GP has a meaningful co-investment on the same terms as LPs, and produces a realized net-to-LP history by vintage.
5. The regulatory and litigation search comes back clean.
6. The lock-up and redemption terms are known and acceptable to you.

**Who it suits:** an LP who wants current income from a senior secured position. You need to accept an illiquid commitment, probably 3–5 years but not confirmed, and the operational risk of a single sponsor. You should value downside protection over upside. It is a credit allocation: it doesn't suit an LP who needs liquidity or who will judge it against equity growth (SPY returned 15.39% over 10 years).

**What would have to be true:** three things move this to an unconditional Pursue:
- the 9% is net of everything;
- the loss history is measured honestly;
- the as-is cushion holds at full funding.
