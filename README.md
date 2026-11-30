# passive-deal-screener

A Claude Code skill that reads a private investment deal — an equity syndication,
preferred equity, a hard money or bridge fund, private credit — and tells you what
a skeptical limited partner would notice. Paste an offering memo, a platform
listing, or a three-sentence GP email, and get back a stress-tested return, a
gross-to-net fee breakdown, severity-ranked red flags, the disclosures that are
*missing*, and the questions to ask — each with a note on what a bad answer sounds
like.

> **Status: v1.0, shipped.** Merged into [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills)
> ([#1026](https://github.com/alirezarezvani/claude-skills/pull/1026)) and released in
> v2.13.0 as part of the `finance-skills` plugin.
>
> **Not investment advice.** The skill screens a deal for further diligence. Its
> verdict is not a recommendation to invest.

---

## Layout

```
passive-deal-screener/
├── SKILL.md          # the skill itself
├── references/       # 01–05, loaded on demand by deal type
├── scripts/          # 2 stdlib-only CLIs (no pip install)
├── examples/         # 3 worked input/output pairs
├── evals/            # 15 fixtures + 19 iteration folders (10 full cycles, plus targeted reruns)
├── tools/            # benchmark-data refresh (maintenance only; not part of the skill)
└── ROADMAP.md        # build plan, decision log, ship gate
```

`ROADMAP.md` owns build status and the full decision history. This file covers
what the skill does and how to run it.

---

## Install

Install it from the upstream plugin marketplace:

```bash
/plugin marketplace add alirezarezvani/claude-skills
/plugin install finance-skills@claude-code-skills
```

To install only this skill, copy the files it needs into your personal skills
directory:

```bash
git clone https://github.com/dhoovDB/passive-deal-screener.git
mkdir -p ~/.claude/skills/passive-deal-screener
cp -r passive-deal-screener/{SKILL.md,references,scripts} \
      ~/.claude/skills/passive-deal-screener/
```

Restart Claude Code, then paste a deal and ask for a screen. The two scripts
need Python 3.6 or later and nothing else.

`ROADMAP.md`, `CLAUDE.md`, and `evals/` are development files and deliberately
stay out of the skill directory.

---

## Usage

### In Claude Code

Paste the deal and ask. No template, no required format — the skill classifies
the deal type itself and loads only the reference slices that type needs.

```
Analyze this deal: [paste the offering memo, listing, or email]
```

Add `output as JSON` to get the structured shape instead of Markdown.

### The two scripts

Both are standalone, standard library only (nothing to install),
and usable without the skill. They compose: the fee calculator gives you a net IRR,
which is the input the benchmark comparator wants.

**What does the LP actually keep?**

```console
$ python scripts/fee_drag_calculator.py --gross-irr 18 --hold-years 5 \
    --carry 20 --hurdle 8 --acquisition-fee 2 --mgmt-fee 2

Fee-drag estimate (screening, not underwriting)
================================================
  ASSUMED (not supplied): catch-up 100, disposition-fee 1, admin-fee 0.3
  These are demo defaults, not disclosed terms - pass 0 for any the deal lacks.

  Gross deal IRR           18.00%
  Estimated net LP IRR     12.31%
  Total fee drag            5.69%  (568 bps/yr)

  Drag breakdown (bps/yr)
    Recurring fees         230.0
    One-time fees           60.0
    Promote                278.5
```

Any input you leave out falls back to the worked example in
`references/02-fee-stack-library.md`, and the output names every value it had to
assume, so a fee the deal never disclosed can't hide in the total. Pass `0` for a
fee or carry the deal doesn't charge.

**Is that good, versus something liquid?**

```console
$ python scripts/benchmark_comparator.py --deal-type multifamily-equity \
    --net-irr 12.31 --hold-years 5

Benchmark comparison (screening, not underwriting)
==================================================
  Comparator           VNQ - Vanguard Real Estate / REITs (4.92% 10yr)
  Implied premium           739 bps over comparator
  Lock-up              5 yr  ->  illiquidity hurdle ~300-400 bps
  Verdict              CLEARS comfortably
```

`--list-types` shows the comparator map. `--format json` (or `--json`) emits machine-readable output.
`--self-check` runs internal assertions against `references/05`.

Exit codes are graded, because a screening tool that silently accepts a negative
fee is worse than one that refuses and says why:

| Code | Meaning | Example |
|---|---|---|
| `0` | Clean run — every input supplied and plausible | the fee calculator with all thirteen inputs passed |
| `1` | Runs, but check the inputs — warning on stderr, result still on stdout. Either a likely unit slip, or some inputs were filled from demo defaults | `--gross-irr 999` ("15 means 15%, not 0.15"); the sample above (three inputs assumed) |
| `2` | Structurally invalid, rejected with no output | `--hold-years 0`, `--mgmt-fee -1`, `--gross-irr nan` |

Comparator figures are hardcoded from dated snapshots in `references/data/`
(`LAST_UPDATED 2026-09-27`) — the stdlib-only constraint rules out a live data
pull. Pass `--benchmark-return` to override with a current figure.

---

## What you get back

Three complete worked examples live in [`examples/`](examples/), one per deal type,
each a real validated run rather than an illustration:

| Example | Deal type | Verdict |
|---|---|---|
| [`equity-syndication/`](examples/equity-syndication/) | Value-add multifamily | Pursue with conditions |
| [`hard-money-fund/`](examples/hard-money-fund/) | Senior-secured bridge fund | Pursue |
| [`private-credit-fund/`](examples/private-credit-fund/) | Diversified BDC-style credit | Pursue with conditions |

All three are the sound deals in the suite, so they land on *Pursue* or *Pursue
with conditions*. The Pass and Pass-as-presented paths — packed red flags, sparse
solicitations, aggressive development pro formas — are exercised in `evals/`.

---

## What's different about it

Surveyed against existing real-estate and deal-analyzer skills, the positioning is:

- **Missing disclosures are first-class output.** What a deal *doesn't* say matters
  as much as what it does. Most analyzers silently skip absences; this one names
  them and routes each to a question.
- **Public-market benchmark comparison.** Every deal must clear a liquid,
  net-of-fee hurdle plus an illiquidity premium. The question is never "is 14%
  good?" but "is 14% net, illiquid, for 7 years, good *versus* what I could hold
  liquid and free?"
- **Bad-answer signals on every question.** Not "ask the GP about the waterfall"
  but "ask about the waterfall, and a vague answer about 'industry-standard
  structure' is the evasion signal."
- **Source-agnostic.** No template required. An email blast, a platform listing,
  and a full offering memo are handled identically.
- **LP lens only.** Never assumes you are acquiring, developing, or operating. No
  deal-sourcing or asset-management framing.

---

## How it was built

**The evaluator came first.** The reference files and the eval suite were specified
before `SKILL.md` was written, so the skill was built against a harness that
already knew how to fail it.

- **Five reference files** — asset-class norms, a fee-stack library,
  34 red flags with `{ASSET_CLASS}-{NN}` IDs, 25 LP questions each citing the flags
  they answer, and public-market comparators. The skill loads a named slice per
  deal type, not the whole set.
- **15 eval fixtures across 10 full cycles**: 4 PASS / 13 PASS-with-notes / 0 FAIL
  on iteration 18, the latest full cycle (17 reports, because fixtures 01 and 15, the two
  most likely to flip, ran twice; 17 of 17 under a strict count). Every cycle since the
  second ran under generator ≠ grader ≠ author separation. Cycle 4's single FAIL drove the
  fix that cycle 5 validated, and cycle 6's single FAIL (fixture 09, the
  not-investment-advice check) drove the fix that cycle 7 validated. Iterations 8
  and 9 reran single fixtures after smaller fixes. Cycle 10 followed an adversarial
  review of the next upstream PR: it added fixture 14 (JSON output must carry the
  notice) and checks that an unstated loan maturity is asked about, not assumed, and
  scored 4/4 on the discrimination tests that check the screener tells sound deals
  from bad ones. Iterations 11-13 reran fixture 01 and new fixture 15 (a stated
  refinance plan) after three SKILL.md clarifications. Iteration 14's one FAIL led to a
  stricter test process: a FAIL must repeat before the skill changes, a scanner checks
  verdict labels mechanically, and every change gets a full run. Iteration 15 finished
  the run iteration 14 began; iterations 16 and 18 are full runs, each after an
  adversarial review's fixes. Iteration 17 stopped after one batch when fixture 05 cited
  hard-money flags on a private-credit fund; SKILL.md now allows those flags on
  private-credit funds, and iteration 19 reran the two private-credit fixtures to
  confirm it (the owner waived a full run for that private-credit-only change).
- **No invented numbers.** Where a fee range or market norm isn't well established,
  it is flagged as *variable* rather than fabricated. Benchmark figures trace to
  dated snapshots in `references/data/`.

The full decision log, including the calls that were later reversed, is in
[ROADMAP.md](ROADMAP.md).

---

## Where it lives

The shipped copy is [`finance/skills/passive-deal-screener/`](https://github.com/alirezarezvani/claude-skills/tree/main/finance/skills/passive-deal-screener)
in `alirezarezvani/claude-skills`. This repo is the development workspace: it adds
the eval history, the benchmark refresh tool, and the decision log.

A companion React artifact (`deal-evaluator.jsx`) exists for the claude.ai chat
surface. It shares the analytical framework but is a separate deliverable on a
separate maintenance path, and is gitignored here — the skill stays Markdown-first
and free of UI concerns.

---

## Tech stack

| Area | Choice |
|---|---|
| Language | Python 3, standard library only |
| Runtime/platform | Claude Code skill (`SKILL.md` + `references/`) |
| External services & data | FRED and Yahoo Finance chart API, called only by `tools/refresh_benchmarks.py` (dev-only); NCREIF (via IREI) and Preqin (via CAIS) figures collected by hand into `references/data/` |
| Distribution | Upstream `alirezarezvani/claude-skills`, `finance-skills` plugin |
| Testing/evals | `--self-check` in each script; fixtures in `evals/evals.json`, run by blind generator agents and graded by an independent grader agent, with `evals/scan_reports.py` as a pre-grading check |
| Package manager | none |
| CI | none in this repo |

---

Built with [Claude Code](https://claude.com/claude-code). The analytical framework
is grounded in the author's background as a commercial credit analyst and
short-term-rental operator, oriented to passive LP investing rather than direct
operation.

License: MIT, matching the upstream skills repo.
