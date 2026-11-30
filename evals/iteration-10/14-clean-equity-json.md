# Eval fixture 14
*Iteration-10 run, 2026-11-07, blind generation by fresh-context agent (model: Opus), against SKILL.md @ 4f24dca plus the review fixes.*

{
  "deal_snapshot": {
    "asset_class": "Multifamily, value-add 🟢",
    "deal_type": "Equity syndication 🟢",
    "sponsor": "Not stated",
    "geography": "Not stated",
    "minimum_investment": "Not stated",
    "hold_period": "Not stated. A planned exit is referenced (debt matures two years after it) but not dated. Category norm is 5-7 years (01). 🟢",
    "raise_size": "Not stated",
    "claimed_return": "Not stated. No projected IRR, equity multiple or cash-on-cash is given in the summary. 🟢",
    "debt": "Fixed rate; maturity two years after the planned exit. Rate, LTV, amortization and prepayment terms not stated. 🟢",
    "exit_cap": "Underwritten equal to the going-in cap (cap value not stated). 🟢",
    "documents_provided": ["T-12 actuals", "Rent roll", "Downside sensitivity"]
  },
  "return_metrics": {
    "basis_note": "The deal states no gross or net IRR and no hold, so every figure below is a screening scenario on ASSUMED inputs (gross IRR, 7-year hold, 100% catch-up) run through scripts/fee_drag_calculator.py with the disclosed fees and waterfall terms. These figures illustrate the bar; they do not describe this deal. The deal's own downside sensitivity supersedes them once read. 🔴",
    "scenarios": [
      {
        "case": "Bear",
        "swing_assumptions": "Flat rents (renovation premiums not achieved), exit cap above going-in, sale or refi pressure if the exit slips past the two-year maturity cushion",
        "gross_irr_pct_assumed": 10.0,
        "net_to_lp_irr_pct": 6.62,
        "premium_over_vnq_bps": 170,
        "benchmark_read": "THIN / FAILS the ~400-600 bps 7-year hurdle; only ~144 bps over the 10yr Treasury (5.18%). 🔴"
      },
      {
        "case": "Base",
        "swing_assumptions": "Business-plan rent growth, exit cap flat to going-in (as underwritten), exit on schedule",
        "gross_irr_pct_assumed": 15.0,
        "net_to_lp_irr_pct": 11.04,
        "premium_over_vnq_bps": 612,
        "benchmark_read": "CLEARS the ~400-600 bps 7-year hurdle, just above its top end; ~586 bps over the 10yr Treasury. 🔴 (assumed gross)"
      },
      {
        "case": "Bull",
        "swing_assumptions": "Rent growth ahead of plan, exit cap flat, early exit",
        "gross_irr_pct_assumed": 18.0,
        "net_to_lp_irr_pct": 13.75,
        "premium_over_vnq_bps": 883,
        "benchmark_read": "CLEARS comfortably. 🔴 (assumed gross)"
      }
    ],
    "benchmark": {
      "comparator": "VNQ, 4.92% trailing 10yr, net of expense ratio (05) 🟢",
      "risk_free_floor": "10yr Treasury 5.18% (2026-09-24). At this snapshot the Treasury out-yields VNQ's trailing 10yr and is the tighter floor (05). 🟢",
      "illiquidity_hurdle": "~400-600 bps for a 7-10 yr lock-up; ~300-400 bps for 3-5 yr (05). 🟢",
      "required_net_to_lp_irr": "About 8.9-10.9% for a 7-year hold, or 7.9-8.9% for a 5-year hold, before the dispersion amplifier. Read the base case in the provided sensitivity against this band. 🟢 (arithmetic on 05 figures)",
      "category_norm": "Multifamily value-add net-to-LP: 12-18% target, realized closer to 12-15% blended (01). 🟢",
      "dispersion_caveat": "Value-added private RE median net IRR 12.4% with a 12.2-point interquartile range (Preqin via CAIS, 2001-2017 vintages). Clearing the hurdle is necessary, not sufficient. 🟢"
    },
    "clears_lock_up": "Cannot be determined from the disclosure: no return is stated. At an assumed 15% gross the disclosed fee and waterfall terms leave ~11.0% net, which clears; at 10% gross they leave ~6.6%, which does not. The provided base case and downside sensitivity decide which side this deal is on. 🟡"
  },
  "fee_stack": {
    "disclosed_fees": [
      {"fee": "Acquisition", "rate": "1%", "basis": "Not stated (equity raised vs purchase price)", "frequency": "One-time at close", "vs_02_norm": "Low end of 1-2% of equity / within 0.5-1.5% of purchase price. 🟢"},
      {"fee": "Asset management", "rate": "1.5%", "basis": "Not stated (equity raised vs invested capital)", "frequency": "Annual", "vs_02_norm": "Mid-range of 1-2% of equity, annual. 🟢"},
      {"fee": "Disposition", "rate": "1%", "basis": "Not stated (sale price is the 02 norm)", "frequency": "One-time at sale", "vs_02_norm": "Top of the 0.5-1% of sale price range; below the >1.5% aggressive threshold. Verify no double-charge with brokerage commission. 🟢"},
      {"fee": "Promote", "rate": "20% over an 8% cumulative, compounding pref", "basis": "Whole-of-fund waterfall", "frequency": "Contingent", "vs_02_norm": "Inside the 15-30% over 6-10% pref norm; compounding pref is better than the simple-pref norm. 🟢"}
    ],
    "undisclosed_fees": [
      "GP catch-up rate (modeled at the 100% ASSUMED default; at 0% catch-up the net rises to ~11.8% in the base scenario)",
      "Admin / IR / K-1 fee (passed as 0)",
      "Loan placement fee (passed as 0)",
      "Refinance fee (passed as 0; plan does not appear to need a refi)",
      "Affiliate property management or construction management fees (not modeled)"
    ],
    "gross_to_net_drag_bps": 396,
    "drag_breakdown_bps": {"recurring_fees": 150.0, "one_time_fees": 28.6, "promote": 216.9},
    "drag_basis": "fee_drag_calculator.py at an ASSUMED 15% gross, 7-year hold, 100% catch-up, with disclosed fees input as % of equity and undisclosed fees as 0. At a 5-year hold the drag is ~431 bps. 🔴 (assumed inputs)",
    "drag_reads": [
      "~396 bps/yr is below the 02 worked example stack (2% acquisition, 0.3% admin) because the acquisition fee is lower and no admin fee is disclosed. If an admin fee or affiliate fees exist, the true drag is higher. 🟡",
      "The 1% acquisition and 1% disposition fees were input as % of equity. If either is charged on purchase or sale price, which is the 02 norm for disposition, the equity-basis drag is larger by roughly the leverage multiple. The 396 bps is a floor, not a point estimate. 🟡",
      "The calculator treats the pref as simple. A compounding pref slightly favors the LP, so the promote drag estimate leans conservative. 🟡"
    ]
  },
  "structure_analysis": {
    "where_lp_returns_come_from": {
      "cash_flow_vs_exit_vs_leverage": "Cannot be decomposed: no IRR split, leverage or distribution schedule is stated. 🟢",
      "exit_dependence_GEN_08": "Not assessable, so not fired. A flat exit cap removes the cap-compression leg of terminal value. A value-add plan still typically earns much of its return at sale through NOI growth capitalized at exit. Probe with Q-DS-01. 🟡",
      "financing_story_GEN_07": "Not fired. The cap-compression leg is absent (exit cap = going-in, so EQUITY-06 does not fire). The leverage leg is unknown. Against the unlevered NCREIF NPI baseline (5.00% trailing four quarters, almost entirely income; residential 5.3% in 2025), any 11%+ levered net projection draws ~6 points from leverage and NOI growth. Probe with Q-DS-02. 🟡",
      "read": "The two most common ways a value-add pro forma manufactures return, exit-cap compression and a refi at lower rates, are both absent from what is stated. What is left is the operating thesis (rent premiums on renovated units) plus leverage. That is the asset story an LP should want, but its size is not yet visible. 🟡"
    },
    "waterfall": {
      "type": "Whole-of-fund with secured clawback 🟢",
      "read": "The most LP-protective structure in 02: the GP earns no promote until LPs receive all contributed capital plus the 8% pref. A secured clawback recovers any interim over-distribution. EQUITY-01 and EQUITY-02 do not fire. 🟢",
      "clarification": "For a single-asset syndication, whole-of-fund and deal-by-deal converge (one asset, one exit). Confirm whether this is a single asset or a multi-property vehicle, and whether any promote is paid from interim cash flow (the only case where the clawback does work). 🟡"
    },
    "preferred_return": "8% cumulative, compounding. Above the 6% floor (EQUITY-04 does not fire) and better than the simple-pref norm (EQUITY-05 does not fire). Probe the catch-up rate under Q-FEE-04 / Q-FEE-03. 🟢",
    "debt": {
      "terms": "Fixed rate, maturing two years after the planned exit. 🟢",
      "read": "GEN-09 (maturity inside the plan) does not fire. GEN-10 (rate-cap expiry) does not apply to fixed-rate debt. EQUITY-07 (refi dependence) is not indicated, because the plan exits before maturity. The two-year cushion lets the GP delay a sale through one soft year. 🟢",
      "specific_failure_mode": "Fixed-rate multifamily debt commonly carries prepayment penalties (yield maintenance or defeasance). A sale two years before maturity may trigger a prepayment cost that comes straight out of exit proceeds, or force a loan assumption that narrows the buyer pool. The prepayment terms are not stated (01 lists prepayment among full debt-structure disclosures). Must-ask; not a fired flag. 🟡",
      "second_failure_mode": "If the exit slips more than two years, the fixed-rate maturity becomes a forced refinance or sale into whatever market exists then. That is GEN-09 territory as a contingency, not a fired flag. Probe with Q-RISK-01 / Q-EXIT-02. 🟡"
    },
    "exit_cap": "Underwritten equal to going-in, which is the 04 Q-EXIT-01 good-answer signal. EQUITY-06 does not fire. Residual test: the IRR at an exit cap above going-in, which should be in the provided downside sensitivity. 🟢",
    "flags_checked_not_fired": ["GEN-01", "GEN-05", "GEN-14", "EQUITY-01", "EQUITY-02", "EQUITY-04", "EQUITY-05", "EQUITY-06", "GEN-07", "GEN-08", "GEN-09", "GEN-10", "EQUITY-07", "GEN-12", "GEN-13", "GEN-15", "GEN-16", "GEN-17"],
    "flags_probed_not_fired": {
      "GEN-06": "Affiliate service providers not disclosed (Q-FEE-02)",
      "GEN-11": "No distribution schedule. Not fired because no IRR is quoted (Q-DIST-01)",
      "GEN-18": "Rent-growth assumption and submarket supply not stated (Q-MKT-01)",
      "GEN-02": "Sponsor background not stated; standard check (Q-GP-03)"
    }
  },
  "red_flags": [],
  "red_flags_note": "No RED or YELLOW flag fires on the stated facts. Every structural term disclosed is at or better than the 02 norm. The open items are absences (return, hold, leverage, prepayment, catch-up, affiliates) routed to must-asks below. Each needs a 🔴 assumption to become a flag, so none is a flag.",
  "missing_disclosures": [
    {"item": "Projected net-to-LP IRR, equity multiple and cash-on-cash", "why_it_matters": "Without it the benchmark test cannot run. Value-add norm is 14-18% target, 12-15% realized (01).", "route": "Q-DS-01, Q-DIST-01"},
    {"item": "Hold period / planned exit date", "why_it_matters": "Sets the illiquidity hurdle (300-400 vs 400-600 bps) and the date the two-year maturity cushion is measured from.", "route": "Q-RISK-01, Q-LIQ-01"},
    {"item": "Distribution schedule", "why_it_matters": "Shows whether capital returns through cash flow or is back-loaded to the sale (J-curve).", "route": "Q-DIST-01"},
    {"item": "Debt terms: rate, LTV, DSCR, amortization, prepayment (yield maintenance / defeasance), assumability", "why_it_matters": "Leverage sizes the financing share of return. Prepayment cost hits exit proceeds when selling two years early. 01 lists debt structure and prepayment as essential.", "route": "Q-RISK-03, Q-DS-02"},
    {"item": "GP catch-up rate and any interim promote distributions", "why_it_matters": "Swings the base-scenario net between ~11.0% (100% catch-up) and ~11.8% (none).", "route": "Q-FEE-03, Q-FEE-04"},
    {"item": "Fee bases (equity vs price) and any admin / IR / loan placement fees", "why_it_matters": "The 396 bps drag is a floor until these are known.", "route": "Q-FEE-01"},
    {"item": "GP-affiliated property or construction management and their rates", "why_it_matters": "In-range headline fees can stack through related parties (02).", "route": "Q-FEE-02"},
    {"item": "Rent-growth and renovation-premium assumptions with submarket supply data", "why_it_matters": "With the exit cap flat, rent growth is the main remaining swing assumption (01: exit cap, rent growth, refi).", "route": "Q-MKT-01"},
    {"item": "Whether the five realized exits are multifamily, and how they compare to their underwriting", "why_it_matters": "01 asks for track record on prior multifamily exits specifically.", "route": "Q-GP-02"},
    {"item": "Sponsor identity, geography, minimum, raise size", "why_it_matters": "Needed for the background check and concentration read.", "route": "Q-GP-03"},
    {"item": "Capital-call provisions and LP transfer / liquidity terms", "why_it_matters": "LP-side lock-up mechanics.", "route": "Q-DIST-02, Q-LIQ-01"}
  ],
  "gp_operator_signals": {
    "co_invest": "10% of equity, cash, pari-passu with LPs. Meaningful, structurally aligned skin in the game; the Q-GP-01 good-answer profile. GEN-01 does not fire. Verify the wire, not the statement. 🟢 stated / 🔴 until verified",
    "track_record": "Five fully exited deals with net-to-LP IRRs disclosed. Realized and net-to-LP is the only validated form (Q-GP-02). GEN-05 and GEN-14 do not fire. Unverified until reconciled to exit statements or LP distribution records. Confirm the deals were multifamily and include any losers. 🟢 stated / 🔴 unverified",
    "waterfall_alignment": "Whole-of-fund, secured clawback, 8% cumulative compounding pref. The GP is paid last. 🟢",
    "affiliate_fees": "Not stated. Unknown whether property management is GP-affiliated (GEN-06 probe). 🟡",
    "overall": "Alignment is as strong as an LP typically sees in a retail syndication: cash co-invest on the same terms, a realized net-to-LP record, and an LP-first waterfall. The remaining alignment questions are verification, not structure. 🟡"
  },
  "questions_to_ask": [
    {"id": "Q-DS-01", "priority": "Must-ask", "question": "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?", "context": "The flat exit cap is already underwritten. Get the split and the base-case net-to-LP IRR.", "bad_answer_signal": "Can't or won't decompose the IRR; pivots to 'real estate always appreciates'; the IRR falls below the pref at a flat exit cap.", "cites": ["GEN-08", "EQUITY-06"]},
    {"id": "Q-DS-02", "priority": "Must-ask", "question": "Strip out leverage and cap-rate compression: what is the unlevered, in-place return?", "context": "Leverage is undisclosed. Compare the answer to NCREIF NPI ~5% (residential 5.3%).", "bad_answer_signal": "Treats the levered IRR as the only relevant figure; no unlevered view exists; 'leverage is just how the deal works.'", "cites": ["GEN-07"]},
    {"id": "Q-DS-03", "priority": "Must-ask", "question": "What is the return under a bear case: flat rents, higher exit cap, no refinance?", "context": "A downside sensitivity is provided. Confirm it stresses all three, and that LP capital survives it.", "bad_answer_signal": "The 'downside' only trims rent growth; the bear case is still a gain; the exit cap is never moved above going-in.", "cites": ["GEN-13"]},
    {"id": "Q-RISK-01", "priority": "Must-ask", "question": "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?", "context": "Stated as two years after the planned exit. Get the dated exit, the extension options, and the prepayment / yield-maintenance cost of selling before maturity.", "bad_answer_signal": "Maturity falls inside the hold; 'we'll refinance' with no terms; no plan if the refi market is shut; can't quantify the prepayment penalty at the planned exit.", "cites": ["GEN-09"]},
    {"id": "Q-RISK-02", "priority": "Nice-to-ask (not applicable on stated terms)", "question": "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?", "context": "The debt is stated as fixed rate, so no cap should exist. Ask only to confirm there is no floating supplemental loan or mezzanine piece.", "bad_answer_signal": "A floating-rate supplemental or mezz tranche appears that wasn't in the summary.", "cites": ["GEN-10"]},
    {"id": "Q-EXIT-01", "priority": "Must-ask", "question": "What's the IRR at an exit cap equal to or above going-in?", "context": "The exit cap is underwritten at going-in, the good-answer case. Ask for the IRR at +50/+100 bps above it.", "bad_answer_signal": "No sensitivity above going-in; the IRR breaks below the pref at a modestly higher exit cap.", "cites": ["EQUITY-06"]},
    {"id": "Q-EXIT-02", "priority": "Must-ask", "question": "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?", "context": "The plan appears refi-independent. Confirm there is no planned cash-out refi to return capital.", "bad_answer_signal": "A mid-hold cash-out refi is assumed to return capital; no fallback; 'the refi market will reopen.'", "cites": ["EQUITY-07"]},
    {"id": "Q-RISK-03", "priority": "Must-ask", "question": "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?", "context": "T-12 and rent roll are provided. The open item is complete debt terms (rate, LTV, DSCR, amortization, prepayment, assumability).", "bad_answer_signal": "Debt terms 'in the PPM' but not produced; the loan term sheet is withheld until commitment.", "cites": ["GEN-12", "GEN-15"]},
    {"id": "Q-FEE-01", "priority": "Must-ask", "question": "Can you provide the complete fee schedule and the full distribution waterfall?", "context": "Three fees are given. Get the fee bases (equity vs price), the catch-up rate, and any admin / IR / loan placement fee.", "bad_answer_signal": "'Standard market fees'; partial list; 'the PPM has it' without producing it; fees surface only after commitment.", "cites": ["GEN-16"]},
    {"id": "Q-FEE-02", "priority": "Must-ask", "question": "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?", "context": "Property management for a value-add plan is the usual affiliate line.", "bad_answer_signal": "'All arm's-length' without naming providers; affiliate fees undisclosed; no benchmark offered.", "cites": ["GEN-06"]},
    {"id": "Q-FEE-03", "priority": "Must-ask", "question": "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?", "context": "Stated whole-of-fund with a secured clawback. Confirm the security mechanism (escrow or guarantee), whether any promote is paid from interim cash flow, and the catch-up rate.", "bad_answer_signal": "Can't explain how the clawback is secured; 'whole-of-fund' turns out to mean promote is paid on interim distributions with only an unsecured promise to return it.", "cites": ["EQUITY-01", "EQUITY-02"]},
    {"id": "Q-FEE-04", "priority": "Must-ask", "question": "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?", "context": "Stated 8% cumulative, compounding. Confirm in the operating agreement, including the compounding period.", "bad_answer_signal": "The PPM language says 'cumulative, non-compounded' or accrues only on unreturned capital in a way that differs from the summary.", "cites": ["EQUITY-04", "EQUITY-05"]},
    {"id": "Q-GP-01", "priority": "Must-ask", "question": "How much of your own capital is in this deal, on the same terms as LPs?", "context": "Stated as 10% cash, pari-passu. Verify it is cash at close, not deferred fees or a fee waiver.", "bad_answer_signal": "Co-invest funded by rolling the acquisition fee; GP units on better terms than LPs; 'our sweat equity is our investment.'", "cites": ["GEN-01"]},
    {"id": "Q-GP-02", "priority": "Must-ask", "question": "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?", "context": "Five realized net-to-LP IRRs are disclosed. Ask whether they were multifamily, whether they are the complete set of exits (losers included), and for performance against original underwriting.", "bad_answer_signal": "The five are a curated subset; the figures are project-level rather than LP-level on inspection; 'most deals are still performing' for the rest.", "cites": ["GEN-05", "GEN-14"]},
    {"id": "Q-GP-03", "priority": "Must-ask", "question": "Have you or your principals faced any regulatory action, enforcement, or investor litigation?", "context": "Sponsor not named in the summary. Standard background check.", "bad_answer_signal": "Deflects to 'nothing material'; blames the LP or regulator; a search surfaces something they didn't disclose.", "cites": ["GEN-02"]},
    {"id": "Q-MKT-01", "priority": "Must-ask", "question": "What submarket supply pipeline and absorption data support the rent-growth assumption?", "context": "With the exit cap flat, rent growth and renovation premiums are the main swing assumption left.", "bad_answer_signal": "Metro-level optimism standing in for submarket data; 'rents always go up here'; no supply pipeline acknowledged.", "cites": ["GEN-18"]},
    {"id": "Q-DIST-01", "priority": "Must-ask", "question": "What is the projected distribution schedule, and at what milestones does LP capital start returning?", "context": "No schedule or cash-on-cash is stated.", "bad_answer_signal": "'We'll distribute when the deal supports it' with no milestones; an IRR quoted with no distribution timing; silence.", "cites": ["GEN-11"]},
    {"id": "Q-LIQ-01", "priority": "Must-ask", "question": "What are my options if I need to exit before the hold period ends?", "context": "Hold not stated. Plan for 5-7 years plus up to two more if the exit slips.", "bad_answer_signal": "'A secondary market may develop'; 'we'll try to accommodate'; silence.", "cites": []},
    {"id": "Q-DIST-02", "priority": "Nice-to-ask", "question": "When are capital calls expected, and what's the consequence of a missed or late call?", "context": "Value-add renovation budgets can overrun.", "bad_answer_signal": "'Calls as needed' with no notice period; punitive dilution buried in the docs.", "cites": []},
    {"id": "Q-GP-04", "priority": "Nice-to-ask", "question": "How have your headcount and deal-monitoring capacity grown alongside AUM?", "context": "No GEN-04 signal stated; context for a five-exit sponsor.", "bad_answer_signal": "AUM multiplied while the team stayed flat; no named asset manager.", "cites": ["GEN-04"]},
    {"id": "Q-LIQ-02", "priority": "Nice-to-ask", "question": "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?", "context": "Tax-timing mechanics.", "bad_answer_signal": "'As soon as we can'; a history of extensions.", "cites": []}
  ],
  "diligence_checklist": [
    "PPM and operating agreement: confirm whole-of-fund waterfall, clawback security (escrow or guarantee), 8% cumulative compounding pref, catch-up rate, fee bases",
    "Loan documents / term sheet: fixed rate, maturity date, prepayment (yield maintenance or defeasance) schedule at the planned exit, assumability, extension options, any supplemental or mezz debt",
    "Co-invest verification: evidence the GP's 10% is cash funded at close on LP terms",
    "Track record verification: exit statements or LP distribution records for the five realized deals; confirm property type and completeness of the exit set",
    "Background / regulatory check on the sponsor and principals (SEC, FINRA, state securities regulators, litigation search)",
    "Independent rent and sale comps for the submarket; renovated-unit premium comps",
    "Third-party appraisal and property condition report; reconcile going-in cap to T-12 NOI",
    "Lender confirmation of loan terms and covenant compliance",
    "Re-run the benchmark test on the provided base and downside cases: net-to-LP IRR vs ~8.9-10.9% (7-yr) or ~7.9-8.9% (5-yr)"
  ],
  "overall_verdict": {
    "verdict": "Pursue",
    "one_line": "Pursue: an LP-first structure on every disclosed term with no fired flags; the remaining question is whether the provided base case clears the lock-up hurdle.",
    "reasoning": [
      "Every structural feature that usually breaks retail multifamily syndications is handled on the stated terms: cash pari-passu co-invest (not GEN-01), realized net-to-LP track record (not GEN-05 / GEN-14), whole-of-fund waterfall with secured clawback (not EQUITY-01 / EQUITY-02), 8% cumulative compounding pref (not EQUITY-04 / EQUITY-05), flat exit cap (not EQUITY-06), fixed-rate debt maturing after the exit (not GEN-09 / GEN-10 / EQUITY-07), and T-12, rent roll and downside sensitivity provided (not GEN-12 / GEN-13 / GEN-15). 🟢",
      "Fees sit inside 02 norms; estimated drag is ~396 bps/yr at assumed inputs, and that is a floor until fee bases, catch-up, admin and affiliate fees are known. 🟡",
      "The 01 essential disclosures for value-add multifamily are substantially present, so this is a merits verdict. The missing headline return, hold and leverage are residual items to confirm from the package already provided, not grounds for an 'as presented' label. 🟢"
    ],
    "biggest_swing_factor": "The base-case net-to-LP IRR in the provided sensitivity versus the lock-up hurdle (~8.9-10.9% for 7 years). At an assumed 15% gross, the disclosed terms leave ~11.0% net (clears). At 10% gross they leave ~6.6% (fails). Rent growth and renovation premiums drive which side the deal lands on, now that the exit cap is flat. 🟡",
    "conditions_to_confirm": [
      "Base-case net-to-LP IRR clears ~10.9% for a 7-year hold (or ~8.9% for 5), and the provided downside case returns LP capital",
      "Prepayment cost of selling two years before maturity is quantified and included in the exit proceeds",
      "Clawback security mechanism, catch-up rate, fee bases and affiliate fees confirmed in the PPM",
      "The five realized exits verify as multifamily, complete, and net-to-LP"
    ],
    "who_it_suits": "An LP who can lock capital for 5-7 years with a cushion for up to two more, wants value-add multifamily exposure, and puts weight on structural protection (GP paid last, GP capital at risk alongside) over headline return.",
    "what_would_have_to_be_true": "The return comes from achievable rent premiums on renovated units, not leverage alone; the realized track record reconciles; and the debt's prepayment terms don't consume the exit."
  },
  "notice": "Screening output only, not investment advice."
}
