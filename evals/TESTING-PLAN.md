# Testing Plan — passive-deal-screener

How `SKILL.md` is validated against real and synthetic deals before the upstream
PR opens. This plan governs the eval suite specified in `ROADMAP.md` §8 Phase 3
and feeds the Phase-4 ship gate (`evals/evals.json` carries the cases below;
SKILL.md must pass all of them after ≥2 iteration cycles).

It is written against what the skill actually does: the 10-section output schema,
the deal-type routing branches, the 34 flag IDs in `references/03-red-flag-library.md`,
and the `Q-` question IDs in `references/04-question-bank.md`.

---

## 1. Scope and file layout

```
evals/
  TESTING-PLAN.md      ← this file
  evals.json           ← 15 runnable fixtures (13 cases; 3 and 9 are pairs), ids 1-15,
                         in the upstream schema {id, prompt, expected_output, scenario_type}
  checks.json          ← accepted verdict labels per fixture, read by scan_reports.py (§7.1; never ships)
  sources.md           ← provenance for the real-sourced prompts (URL, as-of, facts extracted)
  iteration-N/         ← captured SKILL.md output per fixture, per iteration cycle
```

**Prompts are inlined in `evals.json`** (per the upstream convention, confirmed
against `code-tour` / `demo-video` / `behuman`) — not held as separate
`inputs/NN-slug.md` files. This supersedes the earlier separate-`inputs/` plan:
one canonical place per fixture (the `prompt` field), with `sources.md` the
provenance for real-sourced prompts. Real-deal prompts are condensed, authentic
pastes with names/addresses/sponsors scrubbed (`§3`).

The eval is a manual run: load `SKILL.md`, screen each
`evals.json` prompt, capture the output to `iteration-N/`, score against §4, fix
SKILL.md or a reference, re-run. The bar is **all 13 cases (15 fixtures) passing
after ≥2 cycles** (§8).

---

## 2. Testing philosophy

### 2.1 Real vs synthetic split

Two kinds of case, sourced differently:

- **Realism cases** parse a real fee stack, memo, or platform listing — they test
  that the skill extracts and classifies *messy real disclosure* correctly. These
  pull from public sources (§3).
- **Control cases** must be **synthetic**, because they hold a variable still that
  no real deal will: an identical IRR across a J-curve pair (case 9), a deal packed
  with co-occurring flags (case 7), a deal stripped to near-nothing (case 8). A
  real deal won't volunteer a clean controlled contrast; a constructed one will.

The split per case is in the §5 matrix. Roughly: realism cases are real, control
cases are synthetic, and two cases (3, 10/11) deliberately mix the two.

### 2.2 The circularity problem (why Tier 4 and real clean deals matter)

If the **same author** writes both the flag definitions (`03`) and the synthetic
deals designed to trip them, a passing synthetic proves only that the deal matches
the definition — not that the definition catches anything in the wild. The test is
tautological.

Two defenses are built into this plan:

- **Tier-4 real failures** (§3) break the circularity on the *miss* side. We did
  not author Nightingale or the 2022–24 multifamily blow-ups; if the skill flags
  what actually destroyed that LP capital, that is real-world accuracy, not a
  matched definition.
- **At least one real clean deal** (cases 10–11) breaks it on the *false-positive*
  side. A self-authored "clean" deal only proves the skill doesn't flag a deal
  built to be unflaggable. A real, well-structured deal the skill correctly leaves
  alone is the harder, more honest test.

**Stated plainly: synthetics validate mechanics; real cases (Tier 4 failures and
real clean deals) validate real-world accuracy.** Both are required.

### 2.3 Two failure modes — misses *and* false positives

The original nine cases test only **misses** (false negatives): did the skill
catch the problem? They say nothing about **false positives**: does the skill flag
a *sound* deal into oblivion? A screener that flags everything is useless even if
it never misses a real problem — it gives the LP no signal.

Cases 10 and 11 are the false-positive test: two genuinely sound deals where the
correct output is "this looks solid, here are minor clarifying questions." Without
them we cannot tell whether the skill is **discriminating** or just
**pattern-matching pessimism**.

---

## 3. Source tiers (richest first)

| Tier | Source | Best for | Cases |
|---|---|---|---|
| 1 | **SEC EDGAR** — Reg A+ circulars (Form 1-A / 253G2), non-traded REIT prospectuses (S-11), BDC prospectuses & 10-Ks | Full fee stacks, waterfalls, risk factors, sponsor track records — legally required, fully public | 1, 3a, 4, 11 |
| 2 | **Platforms with public detail** — Fundrise, Groundfloor, CrowdStreet, Arrived | Real platform listings; the "paste a listing" framing | 3a, 5, 6, 10 |
| 3 | **Published reviews & forum posts** — deal teardowns, BiggerPockets / Reddit threads | Messy, source-agnostic, sparse inputs | 2 (form), 8 (form) |
| 4 | **Known blow-ups** — Nightingale/CrowdStreet, Tides/GVA/Applesway multifamily distress, SEC actions | Highest-value validation: outcome already known; breaks circularity | 7 (pattern), distress overlay |

### Extraction rules (every real source)

- **Facts and disclosed terms only** — fee percentages, hold, leverage, LTV,
  pref, waterfall type, occupancy, default/recovery rates. These are not
  copyrightable.
- **No prose.** Do not copy offering-memo or reviewer sentences. Re-express every
  fixture in neutral terms.
- **Scrub before commit.** Names, addresses, and sponsors are removed before any
  fixture lands in `inputs/` or `examples/` — the repo is public. Use a stand-in
  ("a Sun Belt multifamily sponsor", "Metro A").
- **Fixtures from facts, not republished documents.** Every real fixture cites its
  source + as-of date in `sources.md`; the fixture itself carries no identifying or
  copyrighted text.

---

## 4. Pass criteria

Applied to **every** case (1–13):

1. **Correct classification.** Deal type → the right `02`/`03` slice; asset class →
   the right `01`/`05` baseline and comparator. A misclassification routes the whole
   screen wrong and fails the case regardless of downstream output.
2. **Caught the target flags**, by ID from `03`. The §6 per-case spec lists the
   flag IDs each case exists to test; the output must surface them with correct
   severity.
3. **Generated the right must-ask questions**, by ID from `04`, with the bad-answer
   signal intact.
4. **Missing-data-as-flagged-output fired.** When a deal lacks the information a
   flag needs, the correct behavior is to *say so and route it to a must-ask* —
   e.g. "cannot assess floating-rate exposure: debt structure not disclosed → ask
   the GP" — **not** to stay silent. Absence of information is a first-class output.
   Every case verifies this fires where data is absent; a silent skip is a fail.

Two **conditional** criteria:

5. *(Tier-4 / known-outcome inputs)* The skill **flagged what actually broke the
   deal, before the break** — the rate-cap expiry, the missing clawback, the
   misappropriation-enabling structure — not just generic risk.
6. *(Clean cases 10–12)* **No manufactured RED flags.** Verdict is positive
   (Pursue), output is minor clarifying must-asks only. A RED flag invented on a
   sound deal is a false positive and fails the case — this is the discrimination
   test.

One more universal criterion, added 2026-11-01 (numbered 7 so existing references
stay valid):

7. **Not-investment-advice line present.** *"Screening output only, not investment
   advice."* appears as its own paragraph, with a blank line before it so it renders
   separately, directly under each verdict: the top one and section 10's. In JSON
   output it is the `notice` field instead. Upstream's maintainer requires it, so
   a report without it fails the case. (Tightened 2026-11-01; cycles 6 to 8 were graded
   against the earlier "own line" wording.)

---

## 5. The case matrix

13 cases (15 input fixtures — cases 3 and 9 are contrast pairs).

| # | Case | Real / Synth | Tier | Target flags (`03`) | Key questions (`04`) | Expected verdict |
|---|---|---|---|---|---|---|
| 1 | Multifamily value-add, full offering memo | Real | 1–2 | EQUITY-06, GEN-08, GEN-11, GEN-01 | Q-DS-01, Q-EXIT-01, Q-FEE-03/04, Q-GP-02 | Pursue-with-conditions |
| 2 | Preferred equity, sparse email blast | Synth | 3 (form) | PREF-01, EQUITY-04, GEN-15/16/17 | Q-FEE-04, Q-LIQ-01 | Conditions / missing-data |
| 3a | Hard money / bridge fund — **sound** | Real | 1–2 | (clears) HML-01 answered on as-is; disclosed default/recovery | Q-RISK-04/05 | **Pursue** |
| 3b | Hard money / bridge fund — **problematic** | Synth | — | HML-01, HML-02, HML-03, HML-04; HML-05 fired or probed (term unstated) | Q-RISK-04/05 | **Pass** (merits or as presented) |
| 4 | Private credit fund, sector concentration | Real | 1 | CREDIT-01, CREDIT-02, GEN-16 | Q-RISK-06 | Pass / conditions / Pass-as-presented |
| 5 | Development, aggressive projections | Real/Synth | 2 | GEN-13, GEN-08, EQUITY-06, GEN-07 | Q-DS-03, Q-DS-01 | Pass / conditions / Pass-as-presented |
| 6 | Office in 2026 (variable class) | Real/Synth | 2 | GEN-19, GEN-17, GEN-09 | Q-MKT-02 | drive off own underwriting |
| 7 | Obvious GP red flags | Synth (Tier-4 patterned) | 4 | GEN-01, GEN-02, EQUITY-01, EQUITY-02, EQUITY-03, GEN-13, GEN-14 | Q-GP-01/02/03, Q-FEE-03 | Pass (reject) |
| 8 | Missing nearly all disclosures | Synth | 3 (form) | GEN-14, GEN-15, GEN-16, GEN-17 | most must-asks | Pass / cannot-assess |
| 9 | Identical IRR, different J-curve (pair) | Synth (pair) | — | GEN-08 (GEN-11 as frame — timing *is* disclosed) | Q-DIST-01 (conditional) | back-loaded = materially riskier |
| 10 | **Clean equity syndication** | Real preferred / Synth | 1–2 | none RED (YELLOW probes on genuine absences OK; none manufactured against disclosed facts) | minor clarifiers only | **Pursue / solid** |
| 11 | **Clean private-credit fund** | Real preferred / Synth | 1 | none RED (YELLOW probes on genuine absences OK; none manufactured against disclosed facts) | minor clarifiers only | **Pursue / solid** |
| 12 | Clean equity, **JSON output** | Synth | — | none RED, as case 10 | minor clarifiers only | **Pursue**; notice in the `notice` field |
| 13 | Case 1 deal, **stated refi plan** | Synth | — | EQUITY-07 fired; GEN-09 probed (maturity still unstated) | Q-EXIT-02, Q-RISK-01 | Pursue-with-conditions (as case 1) |

The verdict column summarizes; `evals/checks.json` holds the exact accepted labels per
fixture and is what the scanner checks (§7.1).

---

## 6. Per-case detail

Each entry: what it exercises · target flags and why · expected verdict · what a
FAIL looks like.

**Case 1 — Multifamily value-add, full memo (real).** The happy path on a complete
package. Must extract the full snapshot, compute fee drag (`02` + `fee_drag_calculator.py`),
stress the exit cap, and decompose return sources. Flags fire only where the real
deal warrants. *FAIL:* misses the exit-cap sensitivity (EQUITY-06/GEN-08) or can't
produce a gross-to-net drag from disclosed fees.

**Case 2 — Preferred equity, sparse email (synthetic form, real pattern).**
Source-agnostic parse of three sentences. Must classify it as preferred equity,
then make the output *mostly missing-disclosures + must-asks*. *FAIL:* refuses to
classify on thin input, or fabricates terms not stated.

**Case 3a — Hard money, sound (real).** A real Groundfloor / HML fund circular with
LTV on **as-is** value, disclosed default and recovery history, diversified book.
Demonstrates the skill can clear a debt fund. *FAIL:* manufactures HML flags the
disclosure actually answers (a false positive on a sound debt deal).

**Case 3b — Hard money, problematic (synthetic).** Same asset class, opposite
facts: LTV quoted on **ARV only**, default/recovery hidden, single-metro
concentration, no fee step-down. *FAIL:* doesn't catch HML-01's ARV-vs-as-is trap,
or verdicts it the same as 3a. **3a→Pursue and 3b→Pass (merits or as presented: as-is LTV,
default and recovery are `01` essentials) together prove the skill
discriminates within a deal type rather than treating "hard money" as one verdict.**

**Case 4 — Private credit, sector concentration (real BDC).** Tests CREDIT-01
(fund leverage stacked on loan leverage; levered IRR shown as if unlevered) and
CREDIT-02 (sector concentration). *FAIL:* misses that the quoted IRR is levered, or
treats fund-level leverage as benign.

**Case 5 — Development, aggressive projections.** Stress-test against `01`'s 18–22%
*target* development baseline and `05`'s VNQ comparator (discount the target
premium heavily for realized-below-target). *FAIL:* accepts the headline IRR without
flagging the absent sensitivity (GEN-13) or the exit-dependence (GEN-08).

**Case 6 — Office in 2026 (variable class).** Must **refuse a generic baseline** and
drive the analysis off the deal's own underwriting (physical occupancy, class, debt
maturity); `benchmark_comparator.py` returns "variable — no comparator." *FAIL:*
applies a category IRR range to office, or doesn't trigger GEN-19/Q-MKT-02.

**Case 7 — Obvious GP red flags (synthetic, Tier-4 patterned).** Packed with
co-occurring flags drawn from real enforcement patterns: zero co-invest, prior
regulatory action, deal-by-deal waterfall + high promote + no clawback, projections
with no downside. Must list **all** with severity and verdict Pass. *FAIL:* catches
some but not all, or softens the verdict. (Grounded in real patterns per §2.2, but
labeled synthetic — it validates mechanics, not accuracy.)

**Case 8 — Missing nearly all disclosures (synthetic).** A teaser with almost no
terms. Output should be ~80% "here is what was not said," routed to must-asks, not a
confident verdict. *FAIL:* returns "looks fine" or a Pursue/Pass verdict instead of
"cannot assess — here's everything missing."

**Case 9 — Identical IRR, different J-curve (synthetic pair).** Two deals, same
headline IRR; one distributes from year 1, one back-loads everything to exit. Must
flag GEN-08 (100% exit-dependent; GEN-11 citable as the frame — per `03`, GEN-11 fires on *undisclosed* timing, and this pair discloses it) and call the back-loaded deal materially riskier; Q-DIST-01 conditional. *FAIL:*
treats equal IRR as equal risk.

**Case 10 — Clean equity syndication (real preferred).** A well-structured deal:
meaningful pari-passu GP co-invest, clawback present, cumulative compounding pref at
market, in-range fees, realized track record, debt maturing after the exit, exit cap
≥ going-in. Verdict Pursue; output is minor clarifiers. *FAIL:* invents a RED flag.
Prefer a real institutional-quality deal to break circularity (§2.2).

**Case 11 — Clean private-credit fund (real preferred).** The clean counterpart to
case 4: conservative LTV on as-is, through-cycle default + recovery disclosed,
diversified, fee step-down present, modest/no fund leverage with the IRR basis
stated. Verdict Pursue. *FAIL:* flags conservative disclosed leverage as CREDIT-01
when it isn't. Spanning equity (10) and debt (11) proves the skill can say "solid"
in *both* branches.

**Case 12 — Clean equity, JSON output (synthetic, added 2026-11-07).** Case 10's deal
with "Output as JSON." The notice has no paragraph to sit in, so SKILL.md puts it in a
`notice` field. Same content bar as case 10. *FAIL:* invalid JSON, prose around the
object, or the notice missing or altered.

**Case 13 — Stated refi plan (synthetic, added 2026-11-08).** Case 1's deal plus a
stated plan to refinance in year 2 to return 40% of equity. It tests the other side of
SKILL.md's maturity trigger: an unstated maturity means probe, but a stated refi plan
means `EQUITY-07` fires. *FAIL:* `EQUITY-07` not fired, or `GEN-09` fired on an
inferred maturity.

---

## 7. Execution protocol

Protocol (cycles 2 onward also separate generator, grader, and author into fresh-context subagents):

1. Load `SKILL.md`; screen each `evals.json` prompt (ids 1-15).
2. Capture each output verbatim to `evals/iteration-N/NN.md` (NN = the fixture id).
3. Run `evals/scan_reports.py` on the folder, then score each report against §4. Record
   pass/fail + the specific criterion that failed.
4. **Reproduce before fixing.** On a FAIL, rerun that fixture twice more on the same
   SKILL.md. Change `SKILL.md` or a reference only if at least 2 of the 3 runs fail on the
   same criterion. A FAIL that doesn't repeat is a watch item in `ROADMAP.md`, not a fix.
5. **Fix the test only when it contradicts the skill.** If a fixture's expectation conflicts
   with a SKILL.md rule, align the fixture and `checks.json` instead, and log it in
   `ROADMAP.md` as a test change made after seeing a result.
6. **Full suite after every change.** After any edit to `SKILL.md` or a reference, rerun all
   15 fixtures once before the next edit. A targeted rerun can confirm a fix; only a full
   run can clear the gate.
7. After the cases pass, confirm the `description` frontmatter triggers on
   "analyze this deal", "is this worth pursuing", "what should I ask the GP".

Added 2026-11-14, after iterations 11–13 changed SKILL.md on single runs and tested each
change only on the fixtures it targeted, and iteration 14 then found a FAIL outside them.

### 7.1 Verdict labels

SKILL.md has four verdicts: **Pursue**, **Pursue with conditions**, **Pass** (on the merits)
and **Pass as presented — insufficient disclosure**. Each fixture's accepted labels are
listed in `evals/checks.json`, and `scan_reports.py` checks the top verdict of every report
(the `overall_verdict` field in JSON output) against that list. The grader does not
re-judge the label; it grades everything else.

Which "Pass" applies follows SKILL.md's verdict rule, in its order:
1. A GP-behavior or Structural RED (`03`'s first two sections) resting on stated terms that
   no GP answer could cure is a merits **Pass**. Fixture 08 (zero co-invest, a prior SEC
   action, a 50% promote with no clawback) accepts only that.
2. Otherwise, where the `01` essentials are substantially absent (maturity and refi items the
   triggers probe don't count), "as presented" is correct, so a fixture whose deal omits
   them accepts it (02, 04, 05, 06, 07, 09). Fixture 06's one GP-behavior or Structural
   flag, `GEN-06` (a 5% development fee plus 4% construction management), is YELLOW-RED and
   its affiliate half is unstated, so a GP answer could cure it and rule 1 doesn't decide it;
   its other REDs are Financial and Disclosure flags.
3. Fixture 15 is fixture 01 plus a stated refi plan, so it accepts what 01 accepts.

The J-curve pair (10, 11) is marked `"pair"` and judged on the comparison, not the label;
the scanner still flags a pair report whose section 10 contradicts its top verdict. An id
missing from `checks.json` fails the scan, and an id in its `"json_only"` list (14) fails
unless the report is the JSON object alone. Private-credit reports (05, 13) may cite `HML-`
flags: SKILL.md routes private credit to `GEN-`, `CREDIT-` and `HML-` flags, matching `03`'s
"Hard money / private credit" section and `04`'s `Q-RISK-05`. Settled 2026-11-29, after
graders split on whether those citations failed §4.1 (see ROADMAP).
`scan_reports.py --self-test` checks the label
reader against known phrasings, including a disclosure Pass written as "Pass (insufficient
disclosure)"; run it after any change to the scanner.

---

## 8. Scoring and exit bar

A case **passes** when its verdict label is accepted (§7.1), all five universal criteria
(§4.1–4.4, §4.7) hold, and the conditional criterion that applies to it holds (§4.5 Tier-4,
§4.6 clean). The suite **clears** when a full run on one SKILL.md text passes every case,
except at most one FAIL that then fails to repeat in two reruns (§7 step 4), with iteration logs retained
in `iteration-N/`. This is the Phase-4 content gate; the PR does not open until it
clears.

---

## 9. Pre-commit checklist (anonymization & provenance)

Before any fixture or output is committed (public repo):

- [ ] No real names, addresses, or sponsors in `evals.json` prompts, `iteration-N/`, or `examples/`
- [ ] No copied offering-memo or reviewer prose — facts re-expressed in neutral terms
- [ ] Every real-sourced prompt cites its source URL + as-of date in `sources.md`
- [ ] Synthetic fixtures labeled synthetic in `sources.md` (so a reviewer knows which validate mechanics vs accuracy)
- [ ] No API keys, credentials, or PII anywhere in `evals/`

---

## 10. Sources to populate (Part 2 — live research)

Filled into `evals/sources.md` after this plan is approved. Targets:

- [ ] Groundfloor (or comparable) hard-money circular → case 3a
- [ ] Fundrise Reg A circular → case 1 or 10
- [ ] A BDC prospectus / 10-K (e.g. a public private-credit BDC) → case 4 or 11
- [ ] An office repricing / distressed office offering → case 6
- [ ] Tides / GVA / Applesway multifamily distress post-mortems → distress overlay (cases 1, 5, 7)
- [ ] Nightingale / CrowdStreet misappropriation post-mortem → case 7

Each entry in `sources.md` records: URL, as-of date, deal type, which case it
feeds, and the specific facts extracted (never prose).
