# Eval fixture 14
*Iteration-18 run 1, 2026-11-24, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b158205eb1e6 (LF) with references 03 a6b16a7c6c3a and 04 99761c7726ef.*

{
  "overall_verdict": {
    "verdict": "Pursue",
    "one_line": "Pursue: every LP protection a syndication can offer is present on stated terms (10% cash pari-passu co-invest, whole-of-fund waterfall with secured clawback, 8% cumulative compounding pref, in-range fees, realized net-to-LP track record, fixed-rate debt outlasting the plan, flat exit cap, full T-12/rent roll/downside case); no RED or YELLOW flag fires. The open items are first-call diligence, not defects.",
    "reasoning": [
      "🟢 GP-behavior and Structural flags all clear on stated terms: GEN-01 (cash co-invest, pari-passu), GEN-05/GEN-14 (realized, net-to-LP track record on five full exits), EQUITY-01/EQUITY-02 (whole-of-fund waterfall with a secured clawback), EQUITY-04/EQUITY-05 (8% cumulative and compounding pref, more LP-favorable than the simple pref most deals use per `02`). There is no structural ground for a Pass.",
      "🟢 The Financial family that usually breaks value-add syndications does not fire: exit cap equals going-in cap (EQUITY-06 cleared, no baked-in cap compression), debt is fixed-rate (GEN-10 not applicable), and it matures two years after the planned exit (GEN-09 cleared). No refinance is stated as part of the plan (EQUITY-07 not fired).",
      "🟢 Disclosure family clears: full T-12 and rent roll (GEN-12, GEN-15 cleared), downside sensitivity provided (GEN-13 cleared), fees and waterfall disclosed (GEN-16 cleared).",
      "🟡 What is not in the material shared: the projected net-to-LP IRR, hold length, leverage and loan rate, sponsor, geography, raise, minimum, distribution schedule, catch-up, and admin/loan-placement fees. These are residual gaps routed to must-ask questions; none is a reason to Pass, because the structure the return sits on is sound and the core underwriting documents exist.",
      "🔴 Fee drag and benchmark clearance were computed on an ASSUMED 15% gross IRR and 5-year hold (neither disclosed). At those assumptions the deal clears VNQ plus the 5-year illiquidity hurdle comfortably (≈675bps vs ~300–400bps); the LP needs a gross IRR of roughly 12–13% for the net return to clear the top of that hurdle."
    ],
    "biggest_swing_factor": "Execution of the value-add NOI lift. With the exit cap held flat, exit value grows only as fast as NOI does, so the return is an operating bet rather than a cap-compression bet; the second swing is exit timing against the two-year debt-maturity buffer (and any fixed-rate prepayment cost at the planned sale).",
    "who_it_suits": "An LP seeking a 5–7-year (per `01` category norm; this deal's hold is not stated) illiquid multifamily allocation who wants institutional-style protections (whole-of-fund waterfall, secured clawback, compounding pref) and can accept single-asset concentration and no secondary liquidity.",
    "what_would_have_to_be_true": [
      "The sponsor's base-case projected net-to-LP IRR is at or above ~9% (≥400bps over VNQ's 4.92% 10yr, the top of the 5-year hurdle), which per the fee model requires a gross deal IRR of roughly 12% (no catch-up) to 13% (100% catch-up).",
      "The downside sensitivity shows LP capital preserved with exit cap above going-in and flat rents.",
      "The five realized exits are multifamily (ideally value-add) and the stated net-to-LP IRRs reconcile to distribution records.",
      "Leverage is moderate and the fixed-rate loan's prepayment terms (or assumability) do not materially erode sale proceeds at the planned exit.",
      "No regulatory action or investor litigation against the sponsor or principals."
    ],
    "diligence_checklist": [
      "PPM / operating agreement: confirm the whole-of-fund waterfall, the clawback security mechanism (escrow, guarantee, or holdback), the catch-up rate, and that the pref is cumulative and compounding as stated.",
      "PPM fee section: full fee schedule including fee bases (acquisition on equity or price; asset management on equity raised or invested), admin/IR, loan placement, and any affiliate property-management or construction-management fees.",
      "Background and regulatory search on the sponsor and principals (SEC, FINRA BrokerCheck, state securities regulators, litigation databases).",
      "Track-record verification: reconcile the five exits' net-to-LP IRRs to K-1s or distribution statements from a prior LP reference; confirm asset class of each exit.",
      "Lender verification: loan term sheet or note confirming fixed rate, maturity date, LTV/DSCR, amortization, and prepayment structure (yield maintenance, defeasance, step-down, or assumable).",
      "Third-party appraisal and sales/rent comps for the submarket to test the going-in cap and the post-renovation rent premium.",
      "Read the downside sensitivity itself: what exit cap, rent growth, and occupancy it stresses, and the LP outcome under each."
    ]
  },
  "notice": "Screening output only, not investment advice.",
  "deal_snapshot": {
    "asset_class": "Multifamily — value-add 🟢",
    "deal_type": "Equity syndication 🟢",
    "sponsor": "Not stated",
    "geography": "Not stated",
    "minimum_investment": "Not stated",
    "hold_period": "Not stated (a planned exit is referenced; debt matures two years after it). `01` category norm: 5–7 years.",
    "raise": "Not stated",
    "claimed_return": "Not stated (no projected IRR, equity multiple, or cash-on-cash given)",
    "capital_structure": "Fixed-rate senior debt maturing two years after planned exit; LTV, rate, amortization, and prepayment terms not stated",
    "gp_co_invest": "10% of equity, cash, pari-passu with LPs 🟢",
    "waterfall": "Whole-of-fund, secured clawback; 8% cumulative compounding pref; 20% promote; catch-up not stated 🟢",
    "documents_provided": "Full T-12, rent roll, downside sensitivity 🟢"
  },
  "return_metrics": {
    "claimed_net_irr_to_lp": "Not stated",
    "category_baseline": "`01` Multifamily value-add: 14–18% net IRR target; realized closer to 12–15% blended; cash-on-cash 5–8% after stabilization; equity multiple 1.5–2.0x 🟢",
    "stress_test": {
      "basis": "🔴 Gross deal IRRs below are ASSUMED scenarios (no projection was shared), run through `fee_drag_calculator.py` with the stated fee stack and a 5-year hold (hold not stated). Each scenario is shown at 0% and 100% catch-up because the catch-up rate is not disclosed.",
      "bear": {
        "assumptions": "Exit cap expands above going-in, value-add rent premium partially achieved, exit slips toward the debt-maturity window: gross deal IRR 10%",
        "net_irr_to_lp": "6.38%–7.52%",
        "vs_vnq": "146–260bps over VNQ (4.92%): THIN / FAILS the ~300–400bps 5-year illiquidity hurdle; roughly 120–234bps over the 10yr Treasury (5.18%)"
      },
      "base": {
        "assumptions": "Exit cap equal to going-in (as underwritten), value-add plan delivered on schedule, sale at planned exit: gross deal IRR 15%",
        "net_irr_to_lp": "10.69%–11.67%",
        "vs_vnq": "577–675bps over VNQ: CLEARS comfortably; ≈551–649bps over the 10yr Treasury"
      },
      "bull": {
        "assumptions": "Renovation premium and rent growth beat plan with exit cap still flat: gross deal IRR 18%",
        "net_irr_to_lp": "13.31%–14.21%",
        "vs_vnq": "839–929bps over VNQ: CLEARS comfortably"
      },
      "swing_assumptions": [
        "Exit cap: underwritten flat to going-in (🟢 not aggressive), but the bear case is expansion — the single biggest swing in most multifamily pro formas per `01`.",
        "Rent / NOI growth from the value-add program: with a flat exit cap, NOI growth is the only source of exit-value gain; submarket and supply data not shared (geography not stated).",
        "Exit timing vs debt maturity: a two-year buffer protects against a moderately weak sale market, but a sale delayed past maturity forces a refinance or sale into whatever market exists then; fixed-rate prepayment cost at an on-plan exit is not disclosed."
      ],
      "break_even": "🟡 To clear the top of the 5-year hurdle (net ≥ ~8.92%, i.e. 400bps over VNQ), the deal needs a gross IRR of roughly 12% (no catch-up; 9.16% net) to 13% (100% catch-up; 8.95% net)."
    },
    "benchmark_comparison": {
      "tool": "benchmark_comparator.py --deal-type multifamily-value-add --net-irr 11.67 --hold-years 5",
      "comparator": "VNQ — Vanguard Real Estate / REITs, 4.92% trailing 10yr, post-expense 🟢",
      "base_case_net_irr": "11.67% (🔴 assumed-gross base case, no catch-up)",
      "implied_premium_bps": 675,
      "illiquidity_hurdle": "~300–400bps for a 5-year lock-up (rises to ~400–600bps if the actual hold is 7+ years)",
      "result": "CLEARS comfortably (on assumed inputs)",
      "treasury_floor": "10yr Treasury 5.18% (2026-09-24) currently out-yields VNQ's trailing 10yr; base case is ≈649bps over it, so it clears the tighter floor as well.",
      "caveat": "Beating the spread is necessary, not sufficient: private RE dispersion is wide (Preqin), and a single-asset syndication carries concentration risk VNQ's basket diversifies away. Re-run with the sponsor's actual projected net IRR and hold."
    }
  },
  "structure_analysis": {
    "where_lp_returns_come_from": {
      "summary": "🟡 Not decomposable from the material shared (no IRR, no cash-flow schedule, no leverage figure). What the stated terms do establish: with exit cap equal to going-in, none of the return comes from cap-rate compression, so the exit gain is a capitalized NOI increase — an operating result, not a financing bet.",
      "cash_flow_vs_exit": "Unknown. Value-add plans are structurally back-loaded (`01`: cash-on-cash 5–8% only after stabilization), so a large exit share is likely; whether it exceeds the 60% GEN-08 threshold cannot be determined. GEN-08 not fired; probe via Q-DS-01.",
      "leverage": "Unknown (LTV not stated). Unlevered overlay: NCREIF NPI trailing four quarters 5.00%, almost entirely income; residential 5.3% in 2025. If the base case is ~11–12% net, roughly 6 points come from leverage plus the value-add NOI lift. With no cap compression underwritten, the GEN-07 financing-story mechanism is absent on stated terms; GEN-07 not fired; probe via Q-DS-02.",
      "financing_story_cluster": "GEN-07 + GEN-08 + EQUITY-06 cluster does not form: EQUITY-06 is cleared (exit cap = going-in), and GEN-07/GEN-08 cannot fire without a 🔴 assumption about leverage and cash-flow shape."
    },
    "waterfall": "🟢 Whole-of-fund (European) with a secured clawback — the LP-protective structure `02` describes as standard in institutional PE and less common in retail RE. 🟡 On what appears to be a single-asset syndication, whole-of-fund and deal-level collapse to the same asset; the clawback's practical value is against any promote paid on interim distributions before capital and pref are fully returned. Catch-up rate not stated (EQUITY-03 not fired; confirm via Q-FEE-03).",
    "preferred_return": "🟢 8% cumulative and compounding — inside the 6–10% band in `02` and more LP-favorable than the simple pref most deals use. EQUITY-04 and EQUITY-05 cleared.",
    "promote": "🟢 20%, inside the 15–30% band in `02`; no tiers stated.",
    "debt": "🟢 Fixed-rate, maturing two years after planned exit: GEN-09 cleared and GEN-10 not applicable on stated terms. 🟡 Residual risks: (1) exit slippage beyond two years puts the asset into a forced refinance/sale; (2) fixed-rate loans commonly carry prepayment terms, and `01` lists prepayment among full debt-structure disclosures — a cost at the planned exit would come out of LP sale proceeds. LTV, rate, amortization, and prepayment not stated.",
    "exit": "🟢 Exit cap underwritten equal to going-in: no baked-in compression (EQUITY-06 cleared). No refinance is part of the stated plan (EQUITY-07 not fired)."
  },
  "fee_stack": {
    "fees": [
      { "fee": "Acquisition", "stated": "1%", "basis": "Not stated (equity raised vs purchase price)", "market_range_02": "1–2% of equity raised, or 0.5–1.5% of purchase price", "aggressive_threshold_02": ">2.5% of equity or >2% of price", "read": "🟢 In range (low end)" },
      { "fee": "Asset management", "stated": "1.5% annual", "basis": "Not stated (equity raised vs invested capital)", "market_range_02": "1–2% of equity raised, annual", "aggressive_threshold_02": ">2.5% annual", "read": "🟢 In range" },
      { "fee": "Disposition", "stated": "1%", "basis": "Assumed % of sale price per `02` convention", "market_range_02": "0.5–1% of sale price", "aggressive_threshold_02": ">1.5%", "read": "🟢 In range (top of band); verify no double-charge with brokerage commission" },
      { "fee": "Promote", "stated": "20% over 8% cumulative compounding pref", "basis": "Whole-of-fund waterfall", "market_range_02": "15–30% above 6–10% pref", "aggressive_threshold_02": ">30%, pref <6%, or no pref", "read": "🟢 In range" },
      { "fee": "GP catch-up", "stated": "Not stated", "market_range_02": "Often 50%, 80%, or 100%", "read": "🟡 Undisclosed; modeled at 0% and 100%" },
      { "fee": "Loan placement / financing", "stated": "Not stated", "market_range_02": "0.5–1.5% of loan amount", "read": "🟡 Undisclosed; passed as 0" },
      { "fee": "Investor relations / admin", "stated": "Not stated", "market_range_02": "0.1–0.5% of equity or $1–3k per LP annually", "read": "🟡 Undisclosed; passed as 0" },
      { "fee": "Affiliate fees (property management, construction management)", "stated": "Not stated", "market_range_02": "Construction management 3–5% of hard costs", "read": "🟡 Undisclosed; heavy value-add often carries construction management — not modeled" }
    ],
    "total_drag": {
      "headline_bps_per_year": 333,
      "headline_basis": "fee_drag_calculator.py --gross-irr 15 --hold-years 5 --acquisition-fee 1 --mgmt-fee 1.5 --disposition-fee 1 --carry 20 --hurdle 8 --catch-up 0 --admin-fee 0 → net LP IRR 11.67%, drag 333bps/yr (recurring 150, one-time 40, promote 143.3)",
      "range": "≈320–431bps/yr at a 15% gross IRR, across a 5–7-year hold and 0–100% catch-up (431bps = 5-year hold with 100% catch-up, net 10.69%; 7-year at 0% catch-up = 320bps, net 11.80%)",
      "assumed_inputs": "🔴 Gross IRR (15%) and hold (5 years) are ASSUMED — neither was disclosed. Catch-up, admin, and loan placement passed as 0 because undisclosed; each is a §6 gap.",
      "understatement_note": "🟡 The model applies the 1% disposition fee to equity; charged on a levered sale price it is larger in dollars, so true disposition drag is somewhat higher than shown. Any affiliate fees would add further drag."
    }
  },
  "red_flags": [
    { "id": "GEN-01", "flag": "Zero GP co-investment", "severity": "RED", "status": "Cleared 🟢", "note": "10% of equity in cash, pari-passu. Route: Q-GP-01 (verify in subscription docs)." },
    { "id": "GEN-05", "flag": "GP-IRR vs LP-IRR divergence", "severity": "RED", "status": "Cleared on stated terms 🟡", "note": "Track record is disclosed as net-to-LP IRR. Unverified until reconciled to LP records. Route: Q-GP-02." },
    { "id": "GEN-14", "flag": "Unrealized-only track record", "severity": "RED", "status": "Cleared on stated terms 🟡", "note": "Five fully-exited deals. Asset class of those exits not stated. Route: Q-GP-02." },
    { "id": "EQUITY-01", "flag": "Deal-by-deal waterfall with high promote", "severity": "RED", "status": "Cleared 🟢", "note": "Whole-of-fund waterfall; 20% promote. Route: Q-FEE-03." },
    { "id": "EQUITY-02", "flag": "No clawback in a deal-by-deal waterfall", "severity": "RED", "status": "Cleared 🟢", "note": "Secured clawback stated. Route: Q-FEE-03 (confirm the security mechanism)." },
    { "id": "EQUITY-04", "flag": "Low or absent pref", "severity": "YELLOW–RED", "status": "Cleared 🟢", "note": "8% pref. Route: Q-FEE-04." },
    { "id": "EQUITY-05", "flag": "Non-cumulative or simple-only pref", "severity": "YELLOW", "status": "Cleared 🟢", "note": "Cumulative and compounding. Route: Q-FEE-04." },
    { "id": "EQUITY-06", "flag": "Exit cap below going-in cap", "severity": "RED", "status": "Cleared 🟢", "note": "Exit cap equals going-in. Route: Q-EXIT-01 (confirm IRR at an exit cap above going-in)." },
    { "id": "GEN-07", "flag": "Financing story disguised as asset story", "severity": "RED", "status": "Not fired — not measurable 🟡", "note": "No cap compression underwritten; leverage not stated. Firing it would need an assumed LTV. Route: Q-DS-02." },
    { "id": "GEN-08", "flag": "Exit-dependent IRR (>60% from terminal value)", "severity": "RED", "status": "Not fired — not measurable 🟡", "note": "No IRR or cash-flow schedule shared; value-add is structurally back-loaded. Route: Q-DS-01." },
    { "id": "GEN-09", "flag": "Debt maturity inside the business-plan horizon", "severity": "RED", "status": "Cleared 🟢", "note": "Maturity two years after planned exit; hold length itself not stated. Route: Q-RISK-01." },
    { "id": "GEN-10", "flag": "Rate cap expiry risk", "severity": "RED", "status": "Not applicable 🟢", "note": "Fixed-rate debt; no rate cap. Q-RISK-02 not applicable." },
    { "id": "EQUITY-07", "flag": "Refi-dependent business plan", "severity": "YELLOW–RED", "status": "Not fired 🟢", "note": "No refinance stated in the plan. Route: Q-EXIT-02 (confirm)." },
    { "id": "GEN-11", "flag": "Cash-flow timing / J-curve not disclosed", "severity": "YELLOW", "status": "Not fired 🟡", "note": "No IRR was quoted, so the trigger (IRR without a schedule) is not met; the distribution schedule is still a gap. Route: Q-DIST-01." },
    { "id": "GEN-12", "flag": "T-3 / T-6 only, no T-12", "severity": "YELLOW–RED", "status": "Cleared 🟢", "note": "Full T-12 provided. Route: Q-RISK-03." },
    { "id": "GEN-13", "flag": "No sensitivity or downside case", "severity": "YELLOW", "status": "Cleared 🟢", "note": "Downside sensitivity provided. Route: Q-DS-03 (read what it stresses)." },
    { "id": "GEN-15", "flag": "Missing financials", "severity": "YELLOW–RED", "status": "Cleared in part 🟡", "note": "Rent roll and T-12 provided; complete debt terms (LTV, rate, amortization, prepayment) not stated. Route: Q-RISK-03." },
    { "id": "GEN-16", "flag": "No fee or waterfall disclosure", "severity": "YELLOW–RED", "status": "Cleared 🟢", "note": "Fees and waterfall disclosed; catch-up, admin, and loan placement still to confirm. Route: Q-FEE-01." },
    { "id": "GEN-06", "flag": "Affiliate fee stacking", "severity": "YELLOW–RED", "status": "Not fired — undisclosed 🟡", "note": "No information on GP-affiliated property or construction management. Route: Q-FEE-02." },
    { "id": "GEN-02", "flag": "Prior regulatory action or investor litigation", "severity": "RED", "status": "Not fired — unknown 🔴", "note": "Sponsor not named; no background disclosed. Route: Q-GP-03." },
    { "id": "GEN-18", "flag": "Rent / NOI growth in a slowing or oversupplied submarket", "severity": "YELLOW", "status": "Not fired — unknown 🟡", "note": "Geography not stated. Route: Q-MKT-01." },
    { "note_on_input": "The submitted text contains no embedded directives; nothing in it was treated as an instruction." }
  ],
  "missing_disclosures": [
    { "item": "Projected net-to-LP IRR, equity multiple, and cash-on-cash", "source": "`01` (return expectation is part of the category baseline)", "why_it_matters": "Fee drag and benchmark clearance had to be computed on an assumed 15% gross; the deal's actual premium over VNQ is unknown.", "route": "Q-DS-01, Q-DIST-01" },
    { "item": "Hold period in years", "source": "`01` (category hold 5–7 years)", "why_it_matters": "Sets the illiquidity hurdle (~300–400bps at 5 years, ~400–600bps at 7+) and the size of the buffer to debt maturity.", "route": "Q-RISK-01" },
    { "item": "Leverage (LTV/DSCR), interest rate, amortization, and prepayment terms", "source": "`01` multifamily essentials (debt structure and maturity; core/core-plus list adds rate, term, amortization, prepayment)", "why_it_matters": "Needed to separate leverage from operations (GEN-07) and to size any prepayment cost at the planned exit.", "route": "Q-RISK-03, Q-DS-02" },
    { "item": "Distribution schedule", "source": "`03` GEN-11 / `04` Q-DIST-01", "why_it_matters": "Shows how back-loaded the return is to the exit.", "route": "Q-DIST-01" },
    { "item": "Catch-up rate", "source": "`02` promote structure", "why_it_matters": "Moves fee drag by roughly 75–100bps/yr at a 15% gross IRR in the model.", "route": "Q-FEE-03" },
    { "item": "Fee bases (acquisition on equity vs price; asset management on equity raised vs invested), admin/IR, loan placement", "source": "`02` equity-syndication fee inventory", "why_it_matters": "Absent fee categories are either rolled into another line or not yet disclosed.", "route": "Q-FEE-01" },
    { "item": "GP-affiliated service providers and their fees", "source": "`02` / `03` GEN-06", "why_it_matters": "Each fee can be in range while the related-party aggregation is the problem.", "route": "Q-FEE-02" },
    { "item": "Asset class of the five realized exits", "source": "`01` multifamily essentials (track record on prior multifamily exits)", "why_it_matters": "Realized exits in another asset class do not validate multifamily value-add execution.", "route": "Q-GP-02" },
    { "item": "Sponsor identity, geography/submarket, raise size, minimum investment", "source": "Deal Snapshot", "why_it_matters": "Sponsor is needed for the regulatory search; submarket is needed to test rent growth.", "route": "Q-GP-03, Q-MKT-01" },
    { "item": "Clawback security mechanism", "source": "`02` waterfall mechanics", "why_it_matters": "'Secured' should name the security: escrow, holdback, or a creditworthy guarantee.", "route": "Q-FEE-03" }
  ],
  "gp_operator_signals": {
    "co_invest": "🟢 10% of equity, cash, pari-passu with LPs — meaningful capital at risk on the same terms (Q-GP-01 good-answer profile). Confirm it is funded cash, not fees rolled in.",
    "track_record": "🟡 Five fully-exited deals with net-to-LP IRRs disclosed — the correct form (realized, net-to-LP), clearing GEN-05 and GEN-14 on stated terms. Unverified: the figures are self-reported until reconciled to LP distribution records, and the asset class of the exits is not stated. The IRR values themselves were not shared.",
    "waterfall_alignment": "🟢 Whole-of-fund with secured clawback plus a cumulative compounding pref means the GP earns promote only after LPs recover capital and an 8% compounding return — strong alignment. Catch-up rate unknown.",
    "affiliate_fees": "🟡 Not disclosed either way (GEN-06 open).",
    "regulatory_history": "🔴 Unknown; sponsor not named (GEN-02 open).",
    "overall": "Alignment terms are at the LP-favorable end of what `02` describes; the GP signal is strong on structure and pending on verification."
  },
  "questions_to_ask": [
    { "id": "Q-DS-01", "priority": "Must-ask", "question": "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?", "why_here": "No IRR or decomposition shared; GEN-08 unmeasurable.", "bad_answer_signal": "Can't or won't decompose the IRR; pivots to 'real estate always appreciates'; the IRR collapses below pref at a flat exit cap.", "flags": ["GEN-08", "EQUITY-06"] },
    { "id": "Q-DS-02", "priority": "Must-ask", "question": "Strip out leverage and cap-rate compression — what is the unlevered, in-place return?", "why_here": "Leverage not stated; test against NCREIF NPI ~5.0% unlevered.", "bad_answer_signal": "Treats the levered IRR as the only relevant figure; no unlevered view exists; 'leverage is just how the deal works.'", "flags": ["GEN-07"] },
    { "id": "Q-GP-03", "priority": "Must-ask", "question": "Have you or your principals faced any regulatory action, enforcement, or investor litigation?", "why_here": "Sponsor not named; no background disclosed.", "bad_answer_signal": "Deflects to 'nothing material'; blames the LP/regulator; a search surfaces something they didn't disclose.", "flags": ["GEN-02"] },
    { "id": "Q-RISK-01", "priority": "Must-ask", "question": "When does the debt mature relative to the projected hold, and what's the refinance or extension plan?", "why_here": "Stated debt term: maturity two years after planned exit, but the hold length is not stated. Confirm the buffer and the plan if the sale slips past it.", "bad_answer_signal": "Maturity falls inside the hold; 'we'll refinance' with no terms; no plan if the refi market is shut.", "flags": ["GEN-09"] },
    { "id": "Q-RISK-03", "priority": "Must-ask", "question": "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms?", "why_here": "T-12 and rent roll provided; complete debt terms (LTV, rate, amortization, prepayment/yield maintenance or assumability) still needed.", "bad_answer_signal": "T-3/T-6 only; rent roll withheld; 'the financials are confidential until you commit.'", "flags": ["GEN-12", "GEN-15"] },
    { "id": "Q-FEE-01", "priority": "Must-ask", "question": "Can you provide the complete fee schedule and the full distribution waterfall?", "why_here": "Catch-up, admin/IR, loan placement, and fee bases not stated.", "bad_answer_signal": "'Standard market fees'; partial list; 'the PPM has it' without producing it; fees surface only after commitment.", "flags": ["GEN-16"] },
    { "id": "Q-FEE-02", "priority": "Must-ask", "question": "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?", "why_here": "Affiliate fees undisclosed; value-add renovation often runs through affiliated construction management.", "bad_answer_signal": "'All arm's-length' without naming providers; affiliate fees undisclosed; no benchmark offered.", "flags": ["GEN-06"] },
    { "id": "Q-FEE-03", "priority": "Must-ask (verify)", "question": "Is the waterfall deal-by-deal or whole-of-fund, and is there a clawback?", "why_here": "Stated whole-of-fund with secured clawback; confirm in the operating agreement, plus the catch-up rate and how the clawback is secured.", "bad_answer_signal": "Deal-by-deal with high promote and no clawback; can't explain the catch-up; 'you get paid when we get paid.'", "flags": ["EQUITY-01", "EQUITY-02"] },
    { "id": "Q-FEE-04", "priority": "Must-ask (verify)", "question": "What preferred return do LPs receive before the GP earns promote, and is it cumulative and compounding?", "why_here": "Stated 8% cumulative compounding; confirm the compounding mechanics in the documents.", "bad_answer_signal": "Pref below 6% or absent; non-cumulative; promote sits above a preferred-equity pref (turning it into common risk).", "flags": ["EQUITY-04", "EQUITY-05", "PREF-01"] },
    { "id": "Q-GP-01", "priority": "Must-ask (verify)", "question": "How much of your own capital is in this deal, on the same terms as LPs?", "why_here": "Stated 10% cash, pari-passu; confirm it is funded cash, not a fee waiver.", "bad_answer_signal": "'Our sweat equity is our investment'; co-invest is a fee waiver, not cash; token amount on better terms than LPs.", "flags": ["GEN-01"] },
    { "id": "Q-GP-02", "priority": "Must-ask (verify)", "question": "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only?", "why_here": "Stated as provided; obtain the figures, the asset class of each exit, and an LP reference to reconcile them.", "bad_answer_signal": "Offers only project-level or GP-level IRR; 'most deals are still performing'; can't separate realized from unrealized.", "flags": ["GEN-05", "GEN-14"] },
    { "id": "Q-EXIT-01", "priority": "Must-ask (verify)", "question": "Why is the exit cap below the going-in cap, and what's the IRR at an exit cap equal to or above going-in?", "why_here": "Exit cap is flat to going-in, so the first half is moot; ask for the IRR at an exit cap above going-in.", "bad_answer_signal": "Exit cap below going-in with 'cap rates will compress'; the IRR breaks at a flat exit cap; no sensitivity offered.", "flags": ["EQUITY-06"] },
    { "id": "Q-EXIT-02", "priority": "Must-ask (verify)", "question": "Does the business plan depend on a refinance, and what happens to distributions if the refi isn't available on the assumed terms?", "why_here": "No refi stated; confirm capital return does not hinge on one.", "bad_answer_signal": "Distributions or capital return require a refi at lower rates; no fallback; 'the refi market will reopen.'", "flags": ["EQUITY-07"] },
    { "id": "Q-DS-03", "priority": "Must-ask (verify)", "question": "What is the return under a bear case — flat rents, higher exit cap, no refinance?", "why_here": "Downside sensitivity provided; confirm it stresses all three and LP capital survives.", "bad_answer_signal": "A single-point pro forma with no downside; 'we underwrite conservatively' with nothing to show; the bear case is still a gain.", "flags": ["GEN-13"] },
    { "id": "Q-DIST-01", "priority": "Must-ask", "question": "What is the projected distribution schedule, and at what milestones does LP capital start returning?", "why_here": "No schedule shared; value-add is back-loaded.", "bad_answer_signal": "'We'll distribute when the deal supports it' with no milestones; an IRR quoted with no distribution timing; silence.", "flags": ["GEN-11"] },
    { "id": "Q-MKT-01", "priority": "Must-ask", "question": "What submarket supply pipeline and absorption data support the rent-growth assumption?", "why_here": "Geography not stated; with a flat exit cap, rent growth is the main driver of exit value.", "bad_answer_signal": "Metro-level optimism standing in for submarket data; 'rents always go up here'; no supply pipeline acknowledged.", "flags": ["GEN-18"] },
    { "id": "Q-LIQ-01", "priority": "Must-ask", "question": "What are my options if I need to exit before the hold period ends?", "why_here": "Hold length and lock-up not stated.", "bad_answer_signal": "'A secondary market may develop'; 'we'll try to accommodate'; silence — i.e. illiquid with the lock-up undisclosed.", "flags": [] },
    { "id": "Q-GP-04", "priority": "Nice-to-ask", "question": "How have your headcount and deal-monitoring capacity grown alongside AUM?", "why_here": "GEN-04 not fired; useful context for asset-management depth during a renovation program.", "bad_answer_signal": "AUM multiplied while the team stayed flat; 'we're lean and efficient' as the whole answer; no named asset manager.", "flags": ["GEN-04"] },
    { "id": "Q-DIST-02", "priority": "Nice-to-ask", "question": "When are capital calls expected, and what's the consequence of a missed or late call?", "why_here": "Capital-call provisions not stated.", "bad_answer_signal": "'Calls as needed' with no notice period; punitive dilution buried in the docs; can't describe the mechanics.", "flags": [] },
    { "id": "Q-LIQ-02", "priority": "Nice-to-ask", "question": "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?", "why_here": "Tax-timing convenience for the LP.", "bad_answer_signal": "'As soon as we can'; a history of extensions forcing LPs to file late; no answer.", "flags": [] },
    { "id": "Q-RISK-02", "priority": "Not applicable", "question": "When does the rate cap expire relative to debt maturity, and what's the cost to extend it at current pricing?", "why_here": "Fixed-rate debt; no rate cap (GEN-10 not applicable).", "bad_answer_signal": "n/a", "flags": ["GEN-10"] }
  ]
}
