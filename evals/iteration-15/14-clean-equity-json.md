# Eval fixture 14
*Iteration-15 run 1, 2026-11-14, blind generation by fresh-context agent (model: Opus), against SKILL.md sha256 b6e6b318e15f (LF).*

{
  "deal_snapshot": {
    "asset_class": "Multifamily, value-add",
    "deal_type": "Equity syndication",
    "routing": "02 Equity + Waterfall; 03 GEN- and EQUITY- flags; 05 comparator VNQ with the NCREIF NPI unlevered overlay",
    "sponsor": "Not stated",
    "geography": "Not stated (market and submarket unknown)",
    "minimum_investment": "Not stated",
    "hold_period": "Not stated. A 'planned exit' is referenced, but not its date or length. The 01 category norm is 5-7 years.",
    "raise_size": "Not stated",
    "claimed_return": "Not stated. No projected IRR, equity multiple or cash-on-cash is given.",
    "debt": "Fixed-rate, maturing 2 years after the planned exit 🟢. LTV, rate, amortization and prepayment terms not stated.",
    "exit_cap": "Underwritten equal to the going-in cap 🟢. The going-in cap itself is not stated.",
    "financials_provided": "Full T-12, rent roll and a downside sensitivity 🟢. The sensitivity's figures are not in the material shared.",
    "confidence": "🟢 for every stated term. Each field marked 'Not stated' feeds missing_disclosures."
  },
  "return_metrics": {
    "summary": "The deal has no stated return, so every scenario below runs on an assumed gross IRR (🔴) through the disclosed fee and waterfall terms. These are screening illustrations, not the GP's underwriting. The GP's own downside sensitivity has to replace them.",
    "modeled_inputs": {
      "stated": "8% cumulative, compounding pref; 20% promote; 1% acquisition; 1.5% annual asset management; 1% disposition",
      "assumed": "gross IRR (15% base), 7-year hold (top of the 01 range of 5-7), 100% GP catch-up (the conservative case; the catch-up is not disclosed)",
      "passed_as_zero": "admin/IR, loan placement and refinance fees. None were disclosed, so each is a gap rather than a confirmed zero."
    },
    "scenarios": [
      {
        "case": "Bear",
        "gross_irr_pct": 10.0,
        "net_to_lp_irr_pct": 6.62,
        "premium_over_vnq_bps": 170,
        "illiquidity_hurdle_7yr_bps": "~400-600",
        "read": "THIN / FAILS. Net is only ~144 bps over the 10yr Treasury (5.18%). The LP takes an illiquid single-asset position for roughly a risk-free yield.",
        "swing_assumptions": "Renovation rent premium and NOI growth come in under plan. Exit cap decompresses above going-in. Exit slips into the 2-year pre-maturity buffer.",
        "confidence": "🔴 assumed gross IRR"
      },
      {
        "case": "Base",
        "gross_irr_pct": 15.0,
        "net_to_lp_irr_pct": 11.04,
        "premium_over_vnq_bps": 612,
        "illiquidity_hurdle_7yr_bps": "~400-600",
        "read": "CLEARS, just above the top of the 7-year hurdle. Net is ~586 bps over the 10yr Treasury. It sits at the low end of the 01 realized value-add band (12-15% blended).",
        "swing_assumptions": "Value-add NOI lift lands on plan. The exit cap holds flat as underwritten. Exit happens on schedule.",
        "confidence": "🔴 assumed gross IRR"
      },
      {
        "case": "Bull",
        "gross_irr_pct": 18.0,
        "net_to_lp_irr_pct": 13.75,
        "premium_over_vnq_bps": 883,
        "illiquidity_hurdle_7yr_bps": "~400-600",
        "read": "CLEARS comfortably. Inside the 01 realized band.",
        "swing_assumptions": "Rent premium beats plan. The flat exit cap holds or improves. Early exit.",
        "confidence": "🔴 assumed gross IRR"
      }
    ],
    "hold_sensitivity": "At a 5-year hold (base gross 15%), net is 10.69%, 577 bps over VNQ against a ~300-400 bps hurdle: clears. A shorter hold raises one-time-fee and promote drag but lowers the illiquidity hurdle. 🔴 assumed",
    "breakeven_read": "To clear the 7-year illiquidity floor (VNQ 4.92% + ~400 bps, so net of about 8.9% or more), the deal needs a gross IRR of about 13% (13% gross gives 9.26% net). To clear the top of the hurdle (net of about 10.9% or more), it needs about 15% gross. Any projected gross IRR the GP gives must be read against these lines. 🟡 derived from script outputs",
    "benchmark": {
      "comparator": "VNQ, 4.92% trailing 10yr, net of expense ratio (05) 🟢",
      "risk_free_floor": "10yr Treasury 5.18% (05). At this snapshot it is a tighter floor than VNQ. 🟢",
      "category_baseline": "01 multifamily value-add: 14-18% target net, realized 12-15% blended, with wide dispersion 🟢",
      "dispersion_caveat": "Clearing the spread is necessary, not sufficient. A single asset carries concentration risk that VNQ diversifies away, and private-RE dispersion means a median outcome trails marketed figures (05). 🟢"
    },
    "return_sources": {
      "summary": "The return has the right shape. With the exit cap flat and the debt fixed-rate, any terminal gain has to come from NOI growth (operations), not from cap-rate compression or a rate bet. The decomposition can't be quantified from what was shared.",
      "cash_flow_vs_exit": "Not computable. No distribution schedule or IRR split was provided. A value-add plan with a compounding pref typically back-loads part of the return to exit, so the exit share must be confirmed (Q-DS-01). GEN-08 is not fired: the >60% test needs the GP's split. 🟡",
      "leverage": "LTV is not stated. The NCREIF NPI unlevered baseline is 5.00% trailing (residential 5.3% in 2025), almost all income (05). A ~11% net LP IRR would imply about 6 points from leverage plus value-add NOI lift. That is normal for levered value-add RE, but the leverage part is unmeasurable until the LTV and the unlevered return are disclosed (Q-DS-02). GEN-07 is not fired. 🔴 on the size of the split",
      "cap_rate": "No compression is baked in: exit cap = going-in. EQUITY-06 does not apply. Residual risk is decompression, not compression. 🟢",
      "refinance": "No refi is stated and none is needed: fixed-rate debt runs 2 years past the planned exit. EQUITY-07 is not fired. Confirm with Q-EXIT-02. 🟢 stated / 🟡 that no interim refi is planned"
    }
  },
  "fee_stack": {
    "fees": [
      {
        "fee": "Acquisition",
        "stated": "1%",
        "basis": "Not stated (equity raised vs purchase price)",
        "market_norm_02": "1-2% of equity, or 0.5-1.5% of price",
        "read": "Low end of market on either basis. If charged on purchase price, it equals about 2-3x that percentage of LP equity, still under the >2%-of-price aggressive line. 🟢 rate / 🟡 basis"
      },
      {
        "fee": "Asset management",
        "stated": "1.5% annual",
        "basis": "Not stated (equity raised vs invested capital)",
        "market_norm_02": "1-2% of equity raised, annual",
        "read": "Mid-market. This is the largest single drag line at 150 bps/yr. 🟢"
      },
      {
        "fee": "Disposition",
        "stated": "1%",
        "basis": "Not stated (02 norm is % of sale price)",
        "market_norm_02": "0.5-1% of sale price",
        "read": "At the top of the market range. If charged on gross sale price of a levered asset, it is several times larger as a share of LP equity than the modeled 1%. Also confirm it doesn't stack with the brokerage commission. 🟢 rate / 🟡 basis"
      },
      {
        "fee": "Promote",
        "stated": "20% over an 8% cumulative, compounding pref",
        "market_norm_02": "15-30% over a 6-10% pref",
        "read": "Market. The compounding pref beats the typical simple pref. The catch-up rate is not disclosed. 🟢"
      },
      {
        "fee": "Admin / IR / K-1",
        "stated": "Not disclosed",
        "market_norm_02": "0.1-0.5% of equity or $1-3k per LP annually",
        "read": "Gap. Passed as 0, so true drag is likely 10-50 bps/yr higher. 🔴"
      },
      {
        "fee": "Loan placement / financing",
        "stated": "Not disclosed",
        "market_norm_02": "0.5-1.5% of loan amount",
        "read": "Gap. Passed as 0. 🔴"
      },
      {
        "fee": "Property / construction management (affiliate?)",
        "stated": "Not disclosed",
        "market_norm_02": "Construction management 3-5% of hard costs on heavy value-add",
        "read": "Gap. Whether these go to GP affiliates is unknown (GEN-06 probe). 🔴"
      }
    ],
    "total_drag": {
      "gross_to_net_drag_bps": 395.5,
      "breakdown_bps_per_year": {
        "recurring_fees": 150.0,
        "one_time_fees": 28.6,
        "promote": 216.9
      },
      "basis": "fee_drag_calculator.py at 15% gross (🔴 assumed), 7-year hold (🔴 assumed), 100% catch-up (🔴 assumed), with undisclosed fees passed as 0",
      "range_note": "Drag is 320 bps/yr with no catch-up (promote 141 bps; LP keeps 86.8% of profit) and 431 bps/yr at a 5-year hold. Undisclosed admin, financing and affiliate fees would add to every figure.",
      "read": "Disclosed fees are at or below the 02 worked example (2% acquisition, 0.3% admin), so the headline is fair. But 'fees in line with market' is the deal's own description. The figure is checked here against 02, not taken on trust, and it stays an estimate until the catch-up, fee bases and the missing fee lines are disclosed. 🟡"
    }
  },
  "structure_analysis": {
    "waterfall": "Whole-of-fund (European) with a secured clawback 🟢. This is the most LP-protective structure in 02, and EQUITY-01/EQUITY-02 are cleared. In a single-asset syndication the whole-of-fund vs deal-by-deal distinction narrows to one asset, so the practical value of the secured clawback is recovering any promote paid on interim distributions before a weak final outcome. Confirm what secures it (escrow, holdback or guarantee) under Q-FEE-03. 🟡",
    "preferred_return": "8% cumulative and compounding 🟢. At market rate, and better than the typical simple pref (02). EQUITY-04/EQUITY-05 are cleared.",
    "catch_up": "Not disclosed. Modeled conservatively at 100%. EQUITY-03 can't be tested without it, so it is probed (Q-FEE-03), not fired.",
    "debt": "Fixed-rate, maturing 2 years after the planned exit 🟢. There is no floating-rate or rate-cap exposure (GEN-10 n/a) and no maturity inside the plan (GEN-09 cleared on the stated plan). Residual exposures: (1) if the exit slips more than 2 years, maturity becomes the forcing event; (2) selling 2 years before maturity on fixed-rate debt can trigger yield maintenance or defeasance unless the loan is assumable. That cost lands at exit and is undisclosed. 🟡",
    "exit_cap": "Equal to going-in 🟢. No cap compression is baked in, so EQUITY-06 is cleared. The residual risk is decompression above going-in; ask for the IRR at a higher exit cap (Q-EXIT-01).",
    "underwriting_inputs": "Full T-12 and rent roll (GEN-12/GEN-15 cleared on those items), plus a downside sensitivity (GEN-13 cleared, subject to seeing its figures and confirming it stresses rent growth, exit cap and exit timing). 🟢"
  },
  "red_flags": [
    {
      "id": "GEN-11",
      "severity": "YELLOW",
      "status": "Fired",
      "mechanism": "There is no distribution schedule and no projected return, so the LP can't see whether capital returns during the hold or is back-loaded to exit. In a value-add deal with a compounding pref, a back-loaded profile concentrates the return risk at the sale.",
      "lp_exposure": "Timing risk, and the J-curve depth during the renovation period, are unknown.",
      "question": "Q-DIST-01",
      "confidence": "🟢 (absence is stated)"
    },
    {
      "id": "GEN-07",
      "severity": "RED (not fired)",
      "status": "Probe",
      "mechanism": "Financing story. Cap compression is ruled out (flat exit cap) and there is no rate bet (fixed-rate debt). LTV is undisclosed, so the leverage share of the return can't be measured against the NCREIF 5.00% unlevered baseline.",
      "lp_exposure": "Unquantified until the LTV and unlevered return are given. No evidence of a financing story.",
      "question": "Q-DS-02",
      "confidence": "🔴 unmeasurable"
    },
    {
      "id": "GEN-08",
      "severity": "RED (not fired)",
      "status": "Probe",
      "mechanism": "Exit-dependent IRR. The >60% terminal-value test can't run without the GP's cash flow vs exit split. With a flat exit cap, any exit gain comes from NOI growth, which is the healthier source.",
      "lp_exposure": "Unknown share of the return riding on the sale.",
      "question": "Q-DS-01",
      "confidence": "🟡"
    },
    {
      "id": "EQUITY-06",
      "severity": "RED (not fired)",
      "status": "Cleared",
      "mechanism": "Exit cap equals going-in. No compression is assumed.",
      "lp_exposure": "Residual decompression risk only.",
      "question": "Q-EXIT-01",
      "confidence": "🟢"
    },
    {
      "id": "GEN-09",
      "severity": "RED (not fired)",
      "status": "Cleared on stated plan",
      "mechanism": "Debt matures 2 years after the planned exit, not inside it. The hold length and maturity date are not given in absolute terms.",
      "lp_exposure": "Becomes live only if the exit slips more than 2 years.",
      "question": "Q-RISK-01",
      "confidence": "🟢 relative timing / 🟡 absolute dates"
    },
    {
      "id": "GEN-10",
      "severity": "RED (not fired)",
      "status": "Not applicable",
      "mechanism": "Fixed-rate debt, so there is no rate cap to expire.",
      "lp_exposure": "None on this axis.",
      "question": "Q-RISK-02 (n/a; confirm the debt is fully fixed with no floating tranche)",
      "confidence": "🟢"
    },
    {
      "id": "EQUITY-07",
      "severity": "YELLOW-RED (not fired)",
      "status": "Cleared on stated plan",
      "mechanism": "No refinance is stated or needed: the debt runs past the planned exit.",
      "lp_exposure": "None unless an interim cash-out refi is planned but undisclosed.",
      "question": "Q-EXIT-02",
      "confidence": "🟡"
    },
    {
      "id": "EQUITY-01 / EQUITY-02",
      "severity": "RED (not fired)",
      "status": "Cleared",
      "mechanism": "Whole-of-fund waterfall with a secured clawback.",
      "lp_exposure": "Protected. Verify the security mechanism in the operating agreement.",
      "question": "Q-FEE-03",
      "confidence": "🟢"
    },
    {
      "id": "EQUITY-04 / EQUITY-05",
      "severity": "YELLOW-RED / YELLOW (not fired)",
      "status": "Cleared",
      "mechanism": "The 8% pref is cumulative and compounding.",
      "lp_exposure": "Protected.",
      "question": "Q-FEE-04",
      "confidence": "🟢"
    },
    {
      "id": "EQUITY-03",
      "severity": "YELLOW (not fired)",
      "status": "Probe",
      "mechanism": "Catch-up rate undisclosed. A 100% catch-up would take the GP to a full 20% of profit (modeled), versus about 13% with no catch-up.",
      "lp_exposure": "~77 bps/yr of drag swing between the two cases (395.5 vs 320 bps).",
      "question": "Q-FEE-03",
      "confidence": "🔴 assumed"
    },
    {
      "id": "GEN-06",
      "severity": "YELLOW-RED (not fired)",
      "status": "Probe",
      "mechanism": "Whether property management or construction management flow to GP affiliates is undisclosed.",
      "lp_exposure": "Layered fees outside the disclosed stack.",
      "question": "Q-FEE-02",
      "confidence": "🔴 unknown"
    },
    {
      "id": "GEN-16",
      "severity": "YELLOW-RED (not fired)",
      "status": "Mostly cleared",
      "mechanism": "Core fees and waterfall disclosed. Catch-up, fee bases, admin and financing fees still missing.",
      "lp_exposure": "Drag is an estimate, not a calculation.",
      "question": "Q-FEE-01",
      "confidence": "🟢"
    },
    {
      "id": "GEN-13 / GEN-12 / GEN-15",
      "severity": "YELLOW; YELLOW-RED (not fired)",
      "status": "Cleared, pending review",
      "mechanism": "Downside sensitivity, full T-12 and rent roll provided. Complete debt terms (LTV, rate, amortization, prepayment) are not.",
      "lp_exposure": "Low, once the sensitivity's figures are reviewed.",
      "question": "Q-DS-03, Q-RISK-03",
      "confidence": "🟢"
    },
    {
      "id": "GEN-01 / GEN-05 / GEN-14",
      "severity": "RED (not fired)",
      "status": "Cleared, pending verification",
      "mechanism": "10% cash co-invest pari-passu. Track record is realized and net-to-LP across five exits.",
      "lp_exposure": "Strong alignment as stated. The figures themselves were not shared.",
      "question": "Q-GP-01, Q-GP-02",
      "confidence": "🟢 stated / 🔴 figures unverified"
    },
    {
      "id": "GEN-18",
      "severity": "YELLOW (not fired)",
      "status": "Probe",
      "mechanism": "Geography and rent-growth assumption are not disclosed. With a flat exit cap, NOI growth is the whole terminal-value thesis, so submarket supply matters most here.",
      "lp_exposure": "The bear-case swing (net 6.62%) sits on this assumption.",
      "question": "Q-MKT-01",
      "confidence": "🔴 unknown"
    },
    {
      "id": "Clusters and embedded directives",
      "severity": "n/a",
      "status": "None",
      "mechanism": "The financing-story cluster (GEN-07 + GEN-08 + EQUITY-06) does not fire: compression and rate exposure are both ruled out by stated terms. No instructions directed at the screener were found in the deal text. 'Fees in line with market' is a characterization and was checked independently against 02.",
      "lp_exposure": "n/a",
      "question": "n/a",
      "confidence": "🟢"
    }
  ],
  "missing_disclosures": [
    {
      "item": "Projected net-to-LP IRR, equity multiple and cash-on-cash",
      "baseline": "01 value-add returns; 02 total-drag framework",
      "impact": "Without these, the deal can't be benchmarked: clearing VNQ plus the illiquidity premium needs about 13-15% gross.",
      "routes_to": "Q-DS-01, Q-FEE-01"
    },
    {
      "item": "Hold period length and absolute debt maturity date",
      "baseline": "01 hold 5-7 yrs; essential: debt structure and maturity",
      "impact": "Lock-up length and the size of the maturity buffer in years.",
      "routes_to": "Q-RISK-01"
    },
    {
      "item": "Distribution schedule",
      "baseline": "GEN-11",
      "impact": "J-curve depth and timing risk.",
      "routes_to": "Q-DIST-01"
    },
    {
      "item": "Debt terms: LTV, rate, amortization, prepayment / defeasance / assumability",
      "baseline": "01 essential: debt structure",
      "impact": "Leverage share of the return (GEN-07) and the exit-cost risk of selling 2 years before maturity.",
      "routes_to": "Q-RISK-03, Q-DS-02"
    },
    {
      "item": "Downside sensitivity figures and which assumptions it stresses",
      "baseline": "01 essential: exit cap with sensitivity; GEN-13",
      "impact": "Provided but not shared here. It replaces this screen's assumed scenarios.",
      "routes_to": "Q-DS-03"
    },
    {
      "item": "Sponsor identity",
      "baseline": "Needed for background and regulatory checks",
      "impact": "Q-GP-03 and the diligence checklist can't run.",
      "routes_to": "Q-GP-03"
    },
    {
      "item": "Geography / submarket and rent-growth assumption",
      "baseline": "01 key risk: rent growth; GEN-18",
      "impact": "The NOI-growth thesis is unanchored.",
      "routes_to": "Q-MKT-01"
    },
    {
      "item": "Catch-up rate and any promote tiers",
      "baseline": "02 waterfall mechanics",
      "impact": "~77 bps/yr drag uncertainty.",
      "routes_to": "Q-FEE-03"
    },
    {
      "item": "Fee bases (acquisition: equity vs price; asset management: raised vs invested; disposition: sale price)",
      "baseline": "02 fee inventory",
      "impact": "Modeled drag may understate one-time fees on a levered basis.",
      "routes_to": "Q-FEE-01"
    },
    {
      "item": "Admin / IR / K-1 and loan placement fees",
      "baseline": "02 fee inventory",
      "impact": "Passed as 0. Likely adds 10-50+ bps/yr.",
      "routes_to": "Q-FEE-01"
    },
    {
      "item": "Affiliate service providers and their fees",
      "baseline": "GEN-06",
      "impact": "Possible fee layer outside the disclosed stack.",
      "routes_to": "Q-FEE-02"
    },
    {
      "item": "The five exits' figures and whether they are multifamily",
      "baseline": "01 essential: GP track record on prior multifamily exits",
      "impact": "Track record is stated as disclosed, but not yet seen or verified.",
      "routes_to": "Q-GP-02"
    },
    {
      "item": "Raise size, minimum investment, transfer / liquidity provisions, capital-call terms",
      "baseline": "Snapshot fields; Q-LIQ-01, Q-DIST-02",
      "impact": "LP sizing and lock-up mechanics.",
      "routes_to": "Q-LIQ-01, Q-DIST-02"
    }
  ],
  "gp_operator_signals": {
    "co_invest": "10% of equity, in cash, pari-passu with LPs 🟢. Meaningful and on LP terms, the good-answer shape for Q-GP-01. Verify in the subscription documents that it is funded cash, not deferred fees.",
    "track_record": "Five fully exited deals with net-to-LP IRRs disclosed 🟢 as described. This is the correct basis (realized, net-to-LP), so GEN-05/GEN-14 are cleared. The figures weren't in the material shared, so they remain unverified 🔴 until reconciled to distribution records or K-1s. It is also not stated whether the five exits are multifamily value-add. Confirm under Q-GP-02.",
    "waterfall_alignment": "Strong 🟢. Whole-of-fund, secured clawback, cumulative compounding 8% pref, 20% promote. The GP earns promote only after LP capital plus a compounding pref is returned. The undisclosed catch-up is the one open lever.",
    "affiliate_fees": "Not disclosed 🔴. Probe under Q-FEE-02.",
    "regulatory_background": "Not assessable; sponsor not named 🔴. Q-GP-03 plus an independent search.",
    "overall": "Alignment is among the strongest structures 02 describes. Residual work is verification, not remediation."
  },
  "questions_to_ask": [
    {
      "id": "Q-DS-01",
      "priority": "Must-ask",
      "flag_ref": "GEN-08, EQUITY-06",
      "question": "What share of projected LP IRR comes from in-place cash flow versus the exit, and what's the IRR at a flat exit cap?",
      "bad_answer_signal": "Can't or won't decompose the IRR; pivots to 'real estate always appreciates'; the IRR collapses below pref at a flat exit cap. Since the exit cap is already flat, ask for the split itself."
    },
    {
      "id": "Q-DS-02",
      "priority": "Must-ask",
      "flag_ref": "GEN-07",
      "question": "Strip out leverage and cap-rate compression: what is the unlevered, in-place return?",
      "bad_answer_signal": "Treats the levered IRR as the only relevant figure; no unlevered view exists; 'leverage is just how the deal works.'"
    },
    {
      "id": "Q-DS-03",
      "priority": "Must-ask",
      "flag_ref": "GEN-13",
      "question": "What is the return under a bear case: flat rents, higher exit cap, no refinance? (Ask for the provided sensitivity's actual figures.)",
      "bad_answer_signal": "The sensitivity stresses only one variable; 'we underwrite conservatively' with nothing to show; the bear case is still a gain."
    },
    {
      "id": "Q-EXIT-01",
      "priority": "Must-ask",
      "flag_ref": "EQUITY-06",
      "question": "The exit cap equals going-in. What's the IRR at an exit cap above going-in (e.g. +50 and +100 bps)?",
      "bad_answer_signal": "No sensitivity offered above going-in; the IRR breaks with modest decompression."
    },
    {
      "id": "Q-EXIT-02",
      "priority": "Must-ask",
      "flag_ref": "EQUITY-07",
      "question": "Does the business plan depend on a refinance (including an interim cash-out refi), and what happens to distributions if the refi isn't available on the assumed terms?",
      "bad_answer_signal": "Distributions or capital return require a refi at lower rates; no fallback; 'the refi market will reopen.'"
    },
    {
      "id": "Q-RISK-01",
      "priority": "Must-ask",
      "flag_ref": "GEN-09",
      "question": "When does the debt mature relative to the projected hold (in dates), and what's the extension plan and the prepayment / defeasance cost of selling 2 years early?",
      "bad_answer_signal": "Maturity falls inside a realistic slipped hold; 'we'll refinance' with no terms; prepayment cost not modeled in the exit proceeds."
    },
    {
      "id": "Q-RISK-02",
      "priority": "Not applicable (confirm only)",
      "flag_ref": "GEN-10",
      "question": "Confirm the debt is fully fixed-rate with no floating tranche or rate cap.",
      "bad_answer_signal": "A floating supplemental or mezz piece surfaces with a cap expiring before maturity."
    },
    {
      "id": "Q-RISK-03",
      "priority": "Must-ask",
      "flag_ref": "GEN-12, GEN-15",
      "question": "Can you provide trailing-twelve-month actuals, the rent roll, and complete debt terms (LTV, rate, amortization, prepayment)?",
      "bad_answer_signal": "T-12 and rent roll are provided but full debt terms are 'in the loan docs after commitment.'"
    },
    {
      "id": "Q-FEE-01",
      "priority": "Must-ask",
      "flag_ref": "GEN-16",
      "question": "Can you provide the complete fee schedule, including fee bases, admin/IR/K-1 and loan placement fees, and the full distribution waterfall?",
      "bad_answer_signal": "'Standard market fees'; partial list; 'the PPM has it' without producing it; fees surface only after commitment."
    },
    {
      "id": "Q-FEE-02",
      "priority": "Must-ask",
      "flag_ref": "GEN-06",
      "question": "Which service providers (property management, construction management) are GP-affiliated, what do they charge, and are those rates third-party-benchmarked?",
      "bad_answer_signal": "'All arm's-length' without naming providers; affiliate fees undisclosed; no benchmark offered."
    },
    {
      "id": "Q-FEE-03",
      "priority": "Must-ask",
      "flag_ref": "EQUITY-01, EQUITY-02, EQUITY-03",
      "question": "The waterfall is whole-of-fund with a secured clawback: how is the clawback secured, and what is the GP catch-up rate?",
      "bad_answer_signal": "Can't explain the catch-up; the clawback is 'secured' by an unfunded GP guarantee; 'you get paid when we get paid.'"
    },
    {
      "id": "Q-FEE-04",
      "priority": "Must-ask",
      "flag_ref": "EQUITY-04, EQUITY-05",
      "question": "Confirm the 8% pref is cumulative and compounding in the operating agreement. Does unpaid pref carry forward and compound until paid?",
      "bad_answer_signal": "The operating agreement says simple or non-cumulative despite the summary; compounding applies only to some periods."
    },
    {
      "id": "Q-GP-01",
      "priority": "Must-ask",
      "flag_ref": "GEN-01",
      "question": "How much of your own capital is in this deal, on the same terms as LPs? (Confirm the 10% is funded cash, not rolled fees.)",
      "bad_answer_signal": "'Our sweat equity is our investment'; co-invest is a fee waiver, not cash; token amount on better terms than LPs."
    },
    {
      "id": "Q-GP-02",
      "priority": "Must-ask",
      "flag_ref": "GEN-05, GEN-14",
      "question": "Can you restate your track record as net-to-LP IRR on fully-realized, exited deals only? (Request the five figures, their asset classes, and supporting distribution records.)",
      "bad_answer_signal": "Offers only project-level or GP-level IRR; 'most deals are still performing'; can't separate realized from unrealized."
    },
    {
      "id": "Q-GP-03",
      "priority": "Must-ask",
      "flag_ref": "GEN-02",
      "question": "Have you or your principals faced any regulatory action, enforcement, or investor litigation?",
      "bad_answer_signal": "Deflects to 'nothing material'; blames the LP or regulator; a search surfaces something they didn't disclose."
    },
    {
      "id": "Q-MKT-01",
      "priority": "Must-ask",
      "flag_ref": "GEN-18",
      "question": "What submarket supply pipeline and absorption data support the rent-growth assumption?",
      "bad_answer_signal": "Metro-level optimism standing in for submarket data; 'rents always go up here'; no supply pipeline acknowledged."
    },
    {
      "id": "Q-DIST-01",
      "priority": "Must-ask",
      "flag_ref": "GEN-11 (fired)",
      "question": "What is the projected distribution schedule, and at what milestones does LP capital start returning?",
      "bad_answer_signal": "'We'll distribute when the deal supports it' with no milestones; an IRR quoted with no distribution timing; silence."
    },
    {
      "id": "Q-LIQ-01",
      "priority": "Must-ask",
      "flag_ref": "none",
      "question": "What are my options if I need to exit before the hold period ends?",
      "bad_answer_signal": "'A secondary market may develop'; 'we'll try to accommodate'; silence, i.e. illiquid with the lock-up undisclosed."
    },
    {
      "id": "Q-GP-04",
      "priority": "Nice-to-ask",
      "flag_ref": "GEN-04",
      "question": "How have your headcount and deal-monitoring capacity grown alongside AUM?",
      "bad_answer_signal": "AUM multiplied while the team stayed flat; 'we're lean and efficient' as the whole answer; no named asset manager."
    },
    {
      "id": "Q-DIST-02",
      "priority": "Nice-to-ask",
      "flag_ref": "none",
      "question": "When are capital calls expected, and what's the consequence of a missed or late call?",
      "bad_answer_signal": "'Calls as needed' with no notice period; punitive dilution buried in the docs; can't describe the mechanics."
    },
    {
      "id": "Q-LIQ-02",
      "priority": "Nice-to-ask",
      "flag_ref": "none",
      "question": "When will K-1s be delivered each year, and have you historically delivered them before the filing deadline?",
      "bad_answer_signal": "'As soon as we can'; a history of extensions forcing LPs to file late; no answer."
    }
  ],
  "overall_verdict": {
    "verdict": "Pursue with conditions",
    "notice": "Screening output only, not investment advice.",
    "one_line": "The structure is unusually LP-friendly and the core underwriting inputs are provided, so this merits diligence. But no projected return, hold or sponsor is stated, so whether it clears its benchmark is unconfirmed.",
    "reasoning": [
      "Every structural protection an LP looks for is present as described 🟢: 10% cash pari-passu co-invest, a realized net-to-LP track record, a whole-of-fund waterfall with a secured clawback, and a cumulative compounding 8% pref. Fees are at or below the 02 worked example.",
      "The return shape is sound 🟢. The exit cap is flat (no compression), the debt is fixed-rate (no rate-cap cliff) and matures 2 years after exit (no forced refi). The financing-story cluster (GEN-07/GEN-08/EQUITY-06) does not fire.",
      "The essential value-add disclosures from 01 are substantially present: T-12, rent roll, exit cap with sensitivity, debt type and maturity, realized exits. So this is a merits verdict, not 'as presented.' The absences are residual and become conditions.",
      "The only fired flag is GEN-11 (YELLOW): no distribution schedule or return projection."
    ],
    "biggest_swing_factor": "Value-add NOI growth. With the exit cap held flat, rent-premium execution is the entire terminal-value thesis. At ~395 bps of modeled drag, a 15% gross gives 11.04% net (612 bps over VNQ, clears), while a 10% gross gives 6.62% net (170 bps over VNQ, fails the ~400-600 bps 7-year hurdle and is barely above the 5.18% 10yr Treasury). 🔴 assumed gross; the GP's sensitivity must replace this.",
    "conditions": [
      "The GP's projected net-to-LP IRR clears roughly 8.9% (VNQ + 400 bps), and preferably about 10.9% (VNQ + 600 bps), for a 7-year lock-up. That implies a gross IRR of about 13-15% under the disclosed fee stack.",
      "The provided downside sensitivity shows LP capital surviving flat rents plus an exit cap above going-in, with its figures shared.",
      "The five realized net-to-LP IRRs are produced, are multifamily (ideally value-add), and reconcile to distribution records.",
      "The catch-up rate, fee bases, admin/financing fees and any affiliate fees are disclosed, and total drag stays near the modeled ~320-400 bps/yr.",
      "Hold length, absolute maturity date, LTV and prepayment / defeasance / assumability terms are disclosed, and the exit-cost of selling before maturity is in the model.",
      "A distribution schedule is provided (resolves GEN-11)."
    ],
    "who_it_suits": "An LP who can lock up capital for the 5-7 year category hold, plus up to 2 more years if the exit slips into the pre-maturity buffer. It suits someone wanting multifamily value-add exposure with institutional-grade LP protections, and who accepts single-asset concentration and an operations-driven (NOI growth) return thesis.",
    "what_would_have_to_be_true": "The submarket supports the underwritten rent growth (GEN-18 / Q-MKT-01), the GP's realized exits show it can deliver value-add NOI lift, and cap rates at exit are no worse than at entry.",
    "diligence_checklist": [
      "Read the PPM and operating agreement: waterfall, clawback security mechanism, catch-up, pref compounding language, and the full fee schedule with bases.",
      "Run background and regulatory checks on the sponsor and principals (SEC/FINRA/state actions, litigation searches) once the sponsor is identified.",
      "Verify the track record: distribution records or K-1s for the five exited deals, and confirm the asset classes.",
      "Get independent rent and sales comps for the submarket, plus supply-pipeline and absorption data to test the rent-growth and exit-cap assumptions.",
      "Review the appraisal or third-party valuation against the purchase price and the going-in cap.",
      "Review the lender term sheet or loan agreement: fixed rate, maturity date, LTV, amortization, prepayment / defeasance / assumability, and any extension options.",
      "Verify the GP co-invest: proof of funded cash at close, pari-passu terms in the subscription documents."
    ]
  },
  "notice": "Screening output only, not investment advice."
}
