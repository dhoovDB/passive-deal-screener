# Eval fixture 14
*Iteration-16 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 6dcb6eb59d35 (LF).*

{
  "overall_verdict": {
    "verdict": "Pursue",
    "one_line": "Pursue: on every term stated, the structure is top-tier for LP protection and no RED or YELLOW flag fires. The open items are the return story itself (projected net IRR, hold, leverage), which the next round of diligence has to fill in.",
    "reasoning": [
      "🟢 Alignment is real, not asserted. The GP has 10% of the equity in cash, pari-passu with LPs (GEN-01 cleared). The track record is five fully realized exits with net-to-LP IRRs (GEN-05 and GEN-14 cleared). A whole-of-fund waterfall with a secured clawback is the most LP-protective structure in 02 (EQUITY-01 and EQUITY-02 cleared).",
      "🟢 The pref is better than market: 8% cumulative and compounding. 02 notes that most deals use a simple pref (EQUITY-04 and EQUITY-05 cleared).",
      "🟢 The exit cap equals the going-in cap, so no cap-rate compression is baked into the return (EQUITY-06 cleared). The cap-compression half of the financing story (GEN-07) is closed.",
      "🟢 The fixed-rate debt matures two years after the planned exit. There is no rate-cap expiry exposure (GEN-10 not applicable), no maturity inside the hold (GEN-09 cleared) and no stated refi dependence (EQUITY-07 not fired).",
      "🟢 The full T-12, the rent roll and a downside sensitivity were provided (GEN-12, GEN-13, GEN-15 cleared). Fees sit inside the 02 market ranges (GEN-16 cleared, apart from the catch-up and admin gaps noted below).",
      "🔴 What can't be screened yet: no projected return, hold period, leverage, catch-up rate or distribution schedule was shared. Fee drag and the benchmark test below therefore rest on ASSUMED inputs. These items become must-asks. They are not a reason to pass, because the core underwriting documents (T-12, rent roll, sensitivity) were provided."
    ],
    "biggest_swing_factor": "The exit price, meaning the exit cap and the NOI uplift it gets applied to. A flat exit cap avoids assumed compression. But the 10yr Treasury is at 5.18%, roughly 50-70bps above the June 2026 snapshot (fred-10yr-snapshot), so cap-rate expansion at exit is the realistic bear case. The fee-drag model turns a 300bps gross shortfall (15% to 12%) into roughly 267bps less net to the LP (11.04% to 8.37%). That moves the deal from clearing its illiquidity hurdle to failing it. Second-order: exiting two years before a fixed-rate maturity usually means paying a prepayment cost (yield maintenance or defeasance) or relying on a loan assumption, and neither term was disclosed.",
    "who_it_suits": "A passive LP who can lock up capital for the typical 5-7 year multifamily value-add hold (01) with no liquidity need during it, and who wants single-asset multifamily exposure with institutional-grade LP protections.",
    "what_would_have_to_be_true": [
      "The projected net-to-LP IRR at the planned hold is at or above about 11%. That clears VNQ (4.92%) plus the 7-year illiquidity hurdle of about 400-600bps (a bar of about 8.9-10.9%), and also the tighter 10yr Treasury floor of 5.18% plus the same hurdle (about 9.2-11.2%).",
      "The downside sensitivity stresses the exit cap above going-in, with flat rents, and LP capital survives it (Q-DS-03).",
      "Leverage is moderate, and the unlevered in-place return holds up on its own against the NCREIF NPI residential baseline (5.3% for 2025) (Q-DS-02).",
      "The fixed-rate loan's prepayment or assumption terms make a sale two years before maturity economic (Q-RISK-01, Q-RISK-03).",
      "The five realized exits are multifamily, make up the GP's complete deal list (no omitted losers or unrealized deals), and verify against distribution records (Q-GP-02)."
    ]
  },
  "notice": "Screening output only, not investment advice.",
  "deal_snapshot": {
    "asset_class": "Multifamily, value-add (🟢 stated)",
    "deal_type": "Equity syndication (🟢 stated). Routed to: 02 Equity + Waterfall; 03 GEN- and EQUITY- flags; 05 VNQ comparator plus the NCREIF NPI unlevered overlay.",
    "sponsor": "Not stated",
    "geography_submarket": "Not stated",
    "minimum_investment": "Not stated",
    "total_raise": "Not stated",
    "asset_size_units": "Not stated",
    "hold_period": "Not stated. It is only implied relative to the debt: the planned exit falls two years before maturity. 01 baseline: 5-7 years.",
    "claimed_return": "Not stated (no projected IRR, equity multiple or cash-on-cash)",
    "gp_co_invest": "10% of equity, cash, pari-passu (🟢 stated)",
    "preferred_return": "8%, cumulative, compounding (🟢 stated)",
    "promote": "20% (🟢 stated); catch-up rate and any higher split tiers not stated",
    "waterfall": "Whole-of-fund, with a secured clawback (🟢 stated)",
    "fees": "Acquisition 1%, asset management 1.5% (annual), disposition 1% (🟢 stated; fee bases not stated)",
    "debt": "Fixed rate, maturing two years after the planned exit (🟢 stated); LTV, rate, amortization, prepayment and assumability not stated",
    "exit_cap": "Equal to the going-in cap (🟢 stated; the cap rate itself not stated)",
    "financials_provided": "Full T-12, rent roll and downside sensitivity (🟢 stated as provided; their contents were not shared for this screen)",
    "track_record": "Five fully exited deals with net-to-LP IRRs disclosed (🟢 stated; the figures, asset classes and vintages were not shared for this screen)"
  },
  "return_metrics": {
    "basis_note": "No projected return or hold was disclosed. The scenarios below run the stated fee stack and waterfall through scripts/fee_drag_calculator.py on ASSUMED gross IRRs and an ASSUMED 7-year hold (the top of the 01 5-7 year range). They show what the stated terms do to a plausible return, not what this deal projects. 🔴 assumed inputs throughout.",
    "category_baseline": "01 multifamily value-add: target net IRR 12-18% (detail: 14-18%), realized closer to 12-15% blended, equity multiple 1.5-2.0x, cash-on-cash 5-8% after stabilization. Preqin value-added median net IRR 12.4% with a 12.2-point interquartile range (2001-2017 vintages), so manager selection dominates the outcome.",
    "scenarios": {
      "base": {
        "assumed_gross_irr_pct": 15.0,
        "net_to_lp_irr_pct": 11.04,
        "total_drag_bps": 395.5,
        "vs_vnq": "612bps over VNQ (4.92% 10yr). The 7-year illiquidity hurdle is about 400-600bps, so it CLEARS (benchmark_comparator.py), but only just above the top of the band.",
        "vs_10yr_treasury": "About 586bps over the 10yr Treasury (5.18%). This is the tighter floor at this snapshot (05). It sits at the top of the hurdle band.",
        "swing_assumptions": "Exit cap held equal to going-in; rent growth and renovation premiums achieved as underwritten; sale at the planned date with prepayment cost as modeled."
      },
      "bull": {
        "assumed_gross_irr_pct": 18.0,
        "net_to_lp_irr_pct": 13.75,
        "total_drag_bps": 425.0,
        "vs_vnq": "About 883bps over VNQ. Clears comfortably, and lands inside the 01 realized band of 12-15% net.",
        "swing_assumptions": "Renovation premiums and rent growth beat plan; the exit cap holds; exit lands on schedule."
      },
      "bear": {
        "assumed_gross_irr_pct": 12.0,
        "net_to_lp_irr_pct": 8.37,
        "total_drag_bps": 362.7,
        "vs_vnq": "345bps over VNQ. Below the 400-600bps 7-year hurdle, so it is THIN / FAILS (benchmark_comparator.py).",
        "vs_10yr_treasury": "About 319bps over the 10yr Treasury, which fails the hurdle.",
        "swing_assumptions": "The exit cap expands above going-in in a higher-rate market (10yr at 5.18%); rent growth flattens; the sale incurs a yield-maintenance or defeasance cost on fixed-rate debt two years before maturity, or the exit slips into the two-year debt cushion."
      }
    },
    "clears_lockup": "It depends on the GP's own projection. The stated terms clear the bar if the deal grosses about 15% or more, and fail it at about 12%. The deal needs a projected net-to-LP IRR of about 11% or more to clear both VNQ and the Treasury floor plus the 7-year premium. 🟡",
    "lockup_note": "The two-year gap between planned exit and debt maturity is a real LP positive. It lets the GP hold through a weak sale market without a forced refinance. It also means the lock-up could run up to two years past the planned hold, which raises the illiquidity premium the LP should demand (05 framework).",
    "dispersion_caveat": "Beating the spread is necessary, not sufficient (05). Single-asset concentration and the 12.2-point value-add interquartile range mean the median outcome sits well below a marketed top-quartile figure."
  },
  "fee_stack": {
    "fees": [
      {"fee": "Acquisition", "stated": "1%", "02_range": "1-2% of equity raised, or 0.5-1.5% of purchase price", "read": "Low end of range on either basis. The basis (equity vs purchase price) was not stated.", "confidence": "🟢 stated / 🟡 basis unknown"},
      {"fee": "Asset management", "stated": "1.5% annual", "02_range": "1-2% of equity raised, annual; aggressive above 2.5%", "read": "Mid-range. Ask whether it is charged on equity raised or on invested capital (02 notes invested capital is lower).", "confidence": "🟢 stated / 🟡 basis unknown"},
      {"fee": "Disposition", "stated": "1%", "02_range": "0.5-1% of sale price; aggressive above 1.5%", "read": "Top of range. If it is charged on sale price, on a levered deal it is a multiple of 1% of LP equity, so the script's equity-basis drag understates it. Also verify it does not stack with the brokerage commission (02).", "confidence": "🟢 stated / 🔴 equity-equivalent size depends on undisclosed leverage"},
      {"fee": "Promote", "stated": "20% over 8% cumulative compounding pref", "02_range": "15-30% above a 6-10% pref", "read": "Mid-range promote over a better-than-standard pref. The catch-up rate was not stated.", "confidence": "🟢 stated / 🔴 catch-up unknown"},
      {"fee": "Catch-up", "stated": "Not stated", "02_range": "Often 50%, 80% or 100%; 100% is a YELLOW (EQUITY-03)", "read": "Modeled at ASSUMED 100% (the conservative case for the LP); bounded at 0% below.", "confidence": "🔴 assumed"},
      {"fee": "Admin / IR / K-1", "stated": "Not stated", "02_range": "0.1-0.5% of equity, or $1-3k per LP annually", "read": "Passed as 0 (undisclosed). If charged, it adds 10-50bps a year.", "confidence": "🔴 undisclosed"},
      {"fee": "Loan placement / refinance", "stated": "Not stated", "02_range": "0.5-1.5% of loan / 0.5-1% of new loan", "read": "Passed as 0. Confirm none is charged on the acquisition loan.", "confidence": "🔴 undisclosed"},
      {"fee": "Construction management", "stated": "Not stated", "02_range": "3-5% of hard costs (heavy value-add)", "read": "Common in value-add renovation programs. Confirm whether it is charged, and to whom (GEN-06).", "confidence": "🔴 undisclosed"},
      {"fee": "Property management (affiliate?)", "stated": "Not stated", "02_range": "Arm's-length test, not a fixed range (GEN-06)", "read": "Whether the property manager is GP-affiliated is unknown.", "confidence": "🔴 undisclosed"}
    ],
    "total_gross_to_net_drag_bps": 395.5,
    "total_drag_basis": "fee_drag_calculator.py with stated acquisition 1%, AM 1.5%, disposition 1%, 20% carry over an 8% hurdle; ASSUMED 15% gross, 7-year hold, 100% catch-up; admin, loan placement and refinance passed as 0 (undisclosed). Breakdown: recurring fees 150.0bps, one-time fees 28.6bps, promote 216.9bps. Net to LP: 11.04%.",
    "sensitivity": "With 0% catch-up the total drag is 319.5bps (net 11.80%), and the GP's share of profit falls from 20.0% to 13.25%. Across ASSUMED gross IRRs of 12% / 15% / 18%, the drag is 362.7 / 395.5 / 425.0bps.",
    "model_caveats": [
      "The script models a simple pref. This deal's pref compounds, which helps the LP more than modeled whenever the catch-up is below 100%. At a 100% catch-up the final split is 80/20 regardless, and the pref governs timing only.",
      "The script treats every fee as a percentage of LP equity. A disposition fee on sale price, or an acquisition fee on purchase price, is larger in equity terms on a levered deal. Leverage was not disclosed, so the true drag could sit above 395.5bps.",
      "Drag is additive and assumes a bullet exit (no interim distributions), per the 02 screening convention."
    ],
    "assumed_inputs_for_section_6": ["gross IRR (15%)", "hold (7 years)", "catch-up (100%)", "admin fee (0, undisclosed)", "fee bases"],
    "read": "The fees the deal states are in-market, and the user's characterization holds against 02. Fees alone (excluding promote) cost about 179bps a year. The promote is the largest single drag. The catch-up rate is the one stated-structure gap that moves the total by about 75bps."
  },
  "structure_analysis": {
    "where_lp_returns_come_from": {
      "decomposition": "Can't tell from this. No cash-flow vs exit split, no leverage level and no unlevered return were disclosed. 🔴",
      "exit_dependence": "Value-add returns usually back-load, because the NOI uplift is realized at sale. A share of return from exit above 60% (GEN-08) is plausible but not established on stated facts. It is a must-ask (Q-DS-01), not a fired flag. 🟡",
      "leverage_vs_operations": "The NCREIF NPI unlevered baseline is 5.00% for the trailing four quarters to Q2 2026 (almost entirely income); residential was 5.3% for 2025. A levered net IRR of 11-15% would put about 6-10 points on leverage plus value-add execution. With the exit cap held flat, none of that comes from cap compression: any exit gain has to come from operating NOI growth, which is an asset story. Whether leverage does most of the work is unknown until the LTV and the unlevered return are disclosed. GEN-07 is not fired; probe via Q-DS-02. 🟡",
      "financing_story_cluster": "GEN-07 + GEN-08 + EQUITY-06: not present. EQUITY-06 is cleared on stated terms, and GEN-07 and GEN-08 are open probes rather than findings."
    },
    "waterfall": "Whole-of-fund with a secured clawback, the most LP-protective structure in 02. If this is a single-asset syndication, whole-of-fund and deal-level economics converge. The clawback then mainly protects against promote paid on interim distributions or a capital event that a later loss reverses. Confirm the deal's scope (single asset or multi-asset vehicle), how the clawback is secured (escrow, holdback, guarantee), and the catch-up rate (Q-FEE-03). 🟢 / 🟡",
    "preferred_return": "8% cumulative, compounding: above the 02 norm, where most deals use simple. Unpaid pref carries forward and compounds before any promote. Confirm against the operating agreement (Q-FEE-04). 🟢",
    "debt": "Fixed rate, so no rate-cap expiry exposure (GEN-10 not applicable). Maturity two years after the planned exit gives a sale-timing cushion and no forced refi (GEN-09 cleared; EQUITY-07 not fired, since no refi plan was stated). The specific open risk: fixed-rate loans usually carry yield maintenance or defeasance, so a sale two years before maturity either pays a prepayment cost that falls on LP proceeds or needs the buyer to assume the loan. Prepayment terms are a 01 debt-structure disclosure and were not given (Q-RISK-01, Q-RISK-03). 🟡",
    "exit_cap": "Equal to going-in: meets the Q-EXIT-01 good-answer signal. 'Flat' is not the same as 'conservative' with the 10yr at 5.18% after a 50-70bp rise. The downside sensitivity should show the IRR at an exit cap above going-in (Q-DS-03, Q-EXIT-01). 🟢 / 🟡",
    "financials": "Full T-12 and rent roll provided: meets the 01 essential disclosures and Q-RISK-03. Downside sensitivity provided: GEN-13 cleared, subject to its scenarios stressing the right swing assumptions. 🟢"
  },
  "red_flags": [
    {"id": "none_fired", "severity": "n/a", "summary": "No RED, YELLOW-RED or YELLOW flag fires on the stated terms. The entries below are the flags this screen checked, cited by ID so the clearance is auditable. None is a finding against the deal."},
    {"id": "GEN-01", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "Zero GP co-investment.", "lp_exposure": "None: 10% cash, pari-passu. Verify per Q-GP-01.", "question": "Q-GP-01"},
    {"id": "GEN-05", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "GP-IRR or project-IRR presented instead of net-to-LP.", "lp_exposure": "None on stated terms: net-to-LP IRRs disclosed. Verify the figures and that the deal list is complete.", "question": "Q-GP-02"},
    {"id": "GEN-14", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "Unrealized-only track record.", "lp_exposure": "None: five fully exited deals. Verify asset class, vintages and completeness.", "question": "Q-GP-02"},
    {"id": "EQUITY-01", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "Deal-by-deal waterfall with high promote.", "lp_exposure": "None: whole-of-fund.", "question": "Q-FEE-03"},
    {"id": "EQUITY-02", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "No clawback.", "lp_exposure": "None: secured clawback stated. Verify how it is secured.", "question": "Q-FEE-03"},
    {"id": "EQUITY-03", "severity": "YELLOW (if fired)", "status": "Open probe, not fired", "mechanism": "A 100% GP catch-up accelerates GP economics.", "lp_exposure": "The catch-up rate is undisclosed. It moves modeled drag by about 75bps (319.5 to 395.5bps).", "question": "Q-FEE-03"},
    {"id": "EQUITY-04", "severity": "YELLOW-RED (if fired)", "status": "Cleared", "mechanism": "Pref below 6% or absent.", "lp_exposure": "None: 8% pref.", "question": "Q-FEE-04"},
    {"id": "EQUITY-05", "severity": "YELLOW (if fired)", "status": "Cleared", "mechanism": "Non-cumulative or simple-only pref.", "lp_exposure": "None: cumulative and compounding.", "question": "Q-FEE-04"},
    {"id": "GEN-06", "severity": "YELLOW-RED (if fired)", "status": "Open probe, not fired", "mechanism": "Affiliate fee stacking (property management, construction management).", "lp_exposure": "Affiliate relationships are undisclosed. Each stated fee is in range, but related-party layers sit outside the stated stack.", "question": "Q-FEE-02"},
    {"id": "GEN-07", "severity": "RED (if fired)", "status": "Open probe, not fired", "mechanism": "Financing story: return driven by leverage and cap compression.", "lp_exposure": "Cap compression is ruled out (flat exit cap). The leverage share is unknown against the 5.00% NPI unlevered baseline.", "question": "Q-DS-02"},
    {"id": "GEN-08", "severity": "RED (if fired)", "status": "Open probe, not fired", "mechanism": "More than 60% of IRR from terminal value.", "lp_exposure": "No exit vs cash-flow split was disclosed. Value-add usually back-loads, so this needs decomposing.", "question": "Q-DS-01"},
    {"id": "EQUITY-06", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "Exit cap below going-in.", "lp_exposure": "None: exit cap equal to going-in.", "question": "Q-EXIT-01"},
    {"id": "EQUITY-07", "severity": "YELLOW-RED (if fired)", "status": "Not fired", "mechanism": "Refi-dependent business plan.", "lp_exposure": "No refi plan stated; the debt outlasts the planned exit. Confirm no interim refi is assumed for a capital return.", "question": "Q-EXIT-02"},
    {"id": "GEN-09", "severity": "RED (if fired)", "status": "Cleared", "mechanism": "Debt maturity inside the business-plan horizon.", "lp_exposure": "None: maturity is two years after the planned exit. Open sub-item: prepayment or assumption cost at an early sale.", "question": "Q-RISK-01"},
    {"id": "GEN-10", "severity": "RED (if fired)", "status": "Not applicable", "mechanism": "Rate-cap expiry on floating debt.", "lp_exposure": "None: fixed-rate debt.", "question": "Q-RISK-02 (not applicable)"},
    {"id": "GEN-11", "severity": "YELLOW (if fired)", "status": "Open probe, not fired", "mechanism": "Distribution timing / J-curve not disclosed.", "lp_exposure": "No IRR was quoted, so the trigger (an IRR with no schedule) isn't met. But no distribution schedule was shared either, and value-add typically suppresses distributions during the renovation period.", "question": "Q-DIST-01"},
    {"id": "GEN-12", "severity": "YELLOW-RED (if fired)", "status": "Cleared", "mechanism": "T-3/T-6 only.", "lp_exposure": "None: full T-12 provided.", "question": "Q-RISK-03"},
    {"id": "GEN-13", "severity": "YELLOW (if fired)", "status": "Cleared", "mechanism": "No downside case.", "lp_exposure": "None: downside sensitivity provided. Confirm it stresses exit cap expansion, flat rents and the sale-timing or prepayment cost.", "question": "Q-DS-03"},
    {"id": "GEN-15", "severity": "YELLOW-RED (if fired)", "status": "Cleared in part", "mechanism": "Missing financials or debt terms.", "lp_exposure": "T-12 and rent roll provided. Full debt terms (LTV, rate, amortization, prepayment, assumability) still outstanding.", "question": "Q-RISK-03"},
    {"id": "GEN-16", "severity": "YELLOW-RED (if fired)", "status": "Cleared in part", "mechanism": "No fee or waterfall disclosure.", "lp_exposure": "Core fees and waterfall disclosed. Catch-up, admin and any financing or construction fees outstanding.", "question": "Q-FEE-01"},
    {"id": "GEN-18", "severity": "YELLOW (if fired)", "status": "Open probe, not fired", "mechanism": "Rent growth assumed in a slowing or oversupplied submarket.", "lp_exposure": "Submarket and rent-growth assumption not disclosed.", "question": "Q-MKT-01"},
    {"id": "GEN-02", "severity": "RED (if fired)", "status": "Unknown, not fired", "mechanism": "Prior regulatory action or investor litigation.", "lp_exposure": "Sponsor not named. Background check outstanding.", "question": "Q-GP-03"}
  ],
  "missing_disclosures": [
    {"item": "Projected net-to-LP IRR, equity multiple and cash-on-cash", "baseline": "01 says an omitted return expectation is a flag, not a neutral silence", "impact": "The benchmark test runs on ASSUMED returns only.", "route": "Q-DS-01"},
    {"item": "Planned hold period in years", "baseline": "01 multifamily value-add: 5-7 years", "impact": "Hold ASSUMED at 7 years in both scripts. A shorter hold raises the per-year drag of one-time fees.", "route": "Q-RISK-01"},
    {"item": "Distribution schedule / J-curve", "baseline": "03 GEN-11", "impact": "When LP capital starts to return is unknown.", "route": "Q-DIST-01"},
    {"item": "Debt terms: LTV/LTC, interest rate, amortization or interest-only period, DSCR, prepayment (yield maintenance or defeasance), assumability", "baseline": "01 essential disclosures (debt structure and maturity); 01 core-plus names rate, term, amortization and prepayment", "impact": "The leverage share of return (GEN-07) and the cost of selling two years before maturity can't be assessed.", "route": "Q-RISK-03, Q-RISK-01, Q-DS-02"},
    {"item": "Unlevered, in-place return", "baseline": "05 unlevered overlay vs NCREIF NPI (5.00% trailing; residential 5.3%)", "impact": "The asset story and the leverage story can't be told apart.", "route": "Q-DS-02"},
    {"item": "Catch-up rate and any higher promote tiers", "baseline": "02 waterfall mechanics", "impact": "Moves drag by about 75bps (ASSUMED 100%).", "route": "Q-FEE-03"},
    {"item": "Fee bases (acquisition on equity or purchase price; AM on equity raised or invested; disposition on sale price), plus admin, loan placement, construction management and property management fees", "baseline": "02 equity fee inventory", "impact": "The 395.5bps total may understate true drag on a levered deal.", "route": "Q-FEE-01, Q-FEE-02"},
    {"item": "Affiliate service providers and their rates", "baseline": "03 GEN-06", "impact": "Related-party fee layers fall outside the stated stack.", "route": "Q-FEE-02"},
    {"item": "Rent-growth and renovation-premium assumptions; submarket supply pipeline", "baseline": "01 key LP risk (rent-growth assumption); 03 GEN-18", "impact": "The NOI uplift that drives the flat-cap exit value is unverified.", "route": "Q-MKT-01"},
    {"item": "Contents of the downside sensitivity (which variables it stresses, and by how much)", "baseline": "01 essential disclosure: pro forma exit cap with sensitivity", "impact": "Provided, but whether it stresses exit cap expansion and flat rents isn't known.", "route": "Q-DS-03"},
    {"item": "Track record detail: the five exits' asset classes, vintages, IRR figures, and whether they are the GP's complete deal list", "baseline": "01 essential disclosure: GP track record on prior multifamily exits; Preqin dispersion note on selective presentation", "impact": "Realized and net-to-LP status is stated, but relevance and completeness are not.", "route": "Q-GP-02"},
    {"item": "Sponsor identity, geography, minimum, raise size, unit count", "baseline": "Deal snapshot fields", "impact": "No background check or market screen is possible.", "route": "Q-GP-03, Q-MKT-01"},
    {"item": "Capital-call provisions and LP liquidity options", "baseline": "04 distribution timing and LP liquidity", "impact": "Value-add renovation overruns are a common source of capital calls; the early-exit path for the LP is unknown.", "route": "Q-DIST-02, Q-LIQ-01"}
  ],
  "gp_operator_signals": {
    "co_invest": "10% of equity, in cash, pari-passu with LPs: meets the Q-GP-01 good-answer signal. Verify the co-invest is new GP cash and not funded by recycling the acquisition fee, which would turn it into a fee waiver, the Q-GP-01 bad-answer pattern. 🟢 stated / verify",
    "track_record": "Five fully exited deals with net-to-LP IRRs. Realized-only and net-to-LP is exactly what Q-GP-02 asks for (GEN-05, GEN-14 cleared). Unverified until checked: the figures themselves (not shared for this screen), whether the exits are multifamily (01), their vintages (exits through 2022-24 are the stress test), and whether five exits is the GP's complete deal list or a selection of winners. 🟢 stated / 🟡 unverified",
    "waterfall_alignment": "A whole-of-fund waterfall with a secured clawback and a compounding 8% pref puts the GP's promote behind full LP capital return plus a compounding pref, which is strong alignment. The catch-up rate is the only stated-structure gap. 🟢",
    "affiliate_fees": "Not disclosed. Whether property management or construction management is GP-affiliated is unknown (GEN-06 open). 🔴",
    "regulatory_history": "Sponsor not named. Background check outstanding (GEN-02, Q-GP-03). 🔴",
    "net_read": "On stated terms, the alignment signals are as strong as an LP syndication typically offers. The remaining work is verification, not repair."
  },
  "questions_to_ask": [
    {"id": "Q-DS-01", "priority": "Must-ask", "question": "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?", "why": "No return or split was disclosed; GEN-08 probe.", "bad_answer_signal": "Can't or won't decompose the IRR; pivots to 'real estate always appreciates'; the IRR collapses below the pref at a flat exit cap."},
    {"id": "Q-DS-02", "priority": "Must-ask", "question": "Strip out leverage and cap-rate compression. What is the unlevered, in-place return?", "why": "Leverage not disclosed; GEN-07 probe against the 5.00% NPI baseline.", "bad_answer_signal": "Treats the levered IRR as the only relevant figure; no unlevered view exists; 'leverage is just how the deal works.'"},
    {"id": "Q-DS-03", "priority": "Must-ask", "question": "What is the return under a bear case: flat rents, higher exit cap, no refinance? Show it in the sensitivity you provided.", "why": "A sensitivity was provided; confirm it stresses exit cap expansion above going-in (the biggest swing).", "bad_answer_signal": "The bear case doesn't move the exit cap; 'we underwrite conservatively' with nothing to show; the bear case is still a gain."},
    {"id": "Q-EXIT-01", "priority": "Must-ask", "question": "The exit cap equals going-in. What is the IRR at an exit cap above going-in?", "why": "Stated exit-cap term (EQUITY-06 cleared); the flat cap is set against a 10yr Treasury that rose 50-70bps.", "bad_answer_signal": "'Cap rates will compress' offered as reassurance; the IRR breaks at an exit cap above going-in; no sensitivity offered."},
    {"id": "Q-RISK-01", "priority": "Must-ask", "question": "When does the debt mature relative to the projected hold, and what is the prepayment or assumption path for selling two years before maturity?", "why": "Stated debt term; the planned exit falls inside the fixed-rate term.", "bad_answer_signal": "Maturity or hold left vague; yield-maintenance or defeasance cost not modeled into exit proceeds; no plan if a buyer won't assume the loan."},
    {"id": "Q-RISK-03", "priority": "Must-ask", "question": "Can you provide complete debt terms: LTV, rate, amortization, prepayment and assumability? (T-12 and rent roll are already in hand.)", "why": "GEN-15 partially cleared; debt terms outstanding.", "bad_answer_signal": "Debt terms withheld until commitment; 'the financials are confidential until you commit.'"},
    {"id": "Q-EXIT-02", "priority": "Must-ask", "question": "Does the business plan depend on a refinance at any point, and what happens to distributions if one isn't available on the assumed terms?", "why": "Confirms EQUITY-07 stays unfired; no refi plan was stated.", "bad_answer_signal": "A mid-hold cash-out refi is quietly assumed for capital return; no fallback; 'the refi market will reopen.'"},
    {"id": "Q-GP-01", "priority": "Must-ask", "question": "How much of your own capital is in this deal, on the same terms as LPs?", "why": "Stated 10% cash pari-passu; verify the source of the funds.", "bad_answer_signal": "The co-invest turns out to be the acquisition fee rolled in (a fee waiver, not cash); a token amount on better terms than LPs."},
    {"id": "Q-GP-02", "priority": "Must-ask", "question": "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only, including every deal you have sponsored?", "why": "Stated realized net-to-LP record; confirm completeness, asset class and vintages.", "bad_answer_signal": "Offers only project-level or GP-level IRR; 'most deals are still performing'; can't separate realized from unrealized; other deals beyond the five surface later."},
    {"id": "Q-GP-03", "priority": "Must-ask", "question": "Have you or your principals faced any regulatory action, enforcement, or investor litigation?", "why": "Sponsor not named; GEN-02 unscreened.", "bad_answer_signal": "Deflects to 'nothing material'; blames the LP or regulator; a search surfaces something they didn't disclose."},
    {"id": "Q-FEE-01", "priority": "Must-ask", "question": "Can you provide the complete fee schedule, with the basis for each fee, and the full distribution waterfall?", "why": "Stated fees; catch-up, admin, financing and construction fees and the fee bases are outstanding.", "bad_answer_signal": "'Standard market fees'; a partial list; 'the PPM has it' without producing it; fees surface only after commitment."},
    {"id": "Q-FEE-02", "priority": "Must-ask", "question": "Which service providers are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?", "why": "GEN-06 open; value-add programs often route property and construction management to affiliates.", "bad_answer_signal": "'All arm's-length' without naming providers; affiliate fees undisclosed; no benchmark offered."},
    {"id": "Q-FEE-03", "priority": "Must-ask", "question": "The waterfall is whole-of-fund with a secured clawback. What is the catch-up rate, how is the clawback secured, and does the 'fund' cover more than this one asset?", "why": "Stated waterfall term; EQUITY-03 open (catch-up undisclosed).", "bad_answer_signal": "Can't explain the catch-up; the clawback is 'secured' only by an unfunded GP promise; 'you get paid when we get paid.'"},
    {"id": "Q-FEE-04", "priority": "Must-ask", "question": "Confirm the 8% preferred return is cumulative and compounding in the operating agreement, carrying forward unpaid amounts before any promote.", "why": "Stated pref term.", "bad_answer_signal": "The documents show simple or non-cumulative accrual despite the marketing; the pref resets at a capital event."},
    {"id": "Q-MKT-01", "priority": "Must-ask", "question": "What submarket supply pipeline and absorption data support the rent-growth and renovation-premium assumptions?", "why": "With a flat exit cap, the exit value rests entirely on NOI growth; GEN-18 probe.", "bad_answer_signal": "Metro-level optimism stands in for submarket data; 'rents always go up here'; no supply pipeline acknowledged."},
    {"id": "Q-DIST-01", "priority": "Must-ask", "question": "What is the projected distribution schedule, and at what milestones does LP capital start returning?", "why": "GEN-11 open; value-add usually suppresses distributions during renovation.", "bad_answer_signal": "'We'll distribute when the deal supports it' with no milestones; silence on timing."},
    {"id": "Q-LIQ-01", "priority": "Must-ask", "question": "What are my options if I need to exit before the hold period ends, including if the sale slips into the two-year debt cushion?", "why": "The lock-up could run up to two years past the planned hold.", "bad_answer_signal": "'A secondary market may develop'; 'we'll try to accommodate'; the lock-up left undisclosed."},
    {"id": "Q-DIST-02", "priority": "Nice-to-ask", "question": "When are capital calls expected, and what's the consequence of a missed or late call?", "why": "Renovation overruns are a common source of capital calls.", "bad_answer_signal": "'Calls as needed' with no notice period; punitive dilution buried in the documents."},
    {"id": "Q-GP-04", "priority": "Nice-to-ask", "question": "How have your headcount and deal-monitoring capacity grown alongside AUM?", "why": "GEN-04 not fired; context only.", "bad_answer_signal": "AUM multiplied while the team stayed flat; 'we're lean and efficient' as the whole answer; no named asset manager."},
    {"id": "Q-LIQ-02", "priority": "Nice-to-ask", "question": "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?", "why": "LP tax timing.", "bad_answer_signal": "'As soon as we can'; a history of extensions forcing LPs to file late."}
  ],
  "diligence_checklist": [
    "PPM and operating agreement: confirm whole-of-fund scope, the clawback security mechanism (escrow, holdback or guarantee), the catch-up rate, pref compounding language and every fee with its basis.",
    "Sponsor background: SEC and state securities enforcement search, FINRA BrokerCheck on any affiliated broker-dealer, and a litigation search on the GP entity and its principals (GEN-02).",
    "Track-record verification: exit closing statements and LP distribution records for the five realized deals; references from LPs in at least two of them; confirmation that no other sponsored deals were omitted.",
    "Lender documents: loan term sheet or note covering rate, maturity, amortization, prepayment (yield maintenance or defeasance) and assumability; the lender's own underwriting of DSCR and LTV.",
    "Third-party appraisal and comps: an as-is appraisal, sale comps supporting the going-in and exit cap, and rent comps supporting the renovation premium.",
    "Financials cross-check: reconcile the T-12 to the rent roll (occupancy, concessions, delinquency) and confirm the downside sensitivity's inputs against the base pro forma.",
    "Co-invest verification: evidence the GP's 10% is funded with cash at close, on LP terms, and not recycled from the acquisition fee.",
    "Affiliate disclosure: a written list of GP-affiliated providers (property management, construction management) with contracts and rates."
  ]
}
