#!/usr/bin/env python3
"""Mechanical checks on one eval iteration, run before the grader.

Checks that every cited flag and question ID exists in references 03 and 04, that the
required notice is its own paragraph directly under both the top verdict and section 10's,
and that the top verdict's label is one checks.json accepts for that fixture and matches
section 10's. An id missing from checks.json fails; "pair" skips the accepted-label check
but still requires section 10 to agree with the top verdict when both are recognized.
A report with no Markdown verdict is read as JSON output, which must carry the notice in
`notice` and nothing but the JSON object; an id in checks.json's "json_only" must be JSON.
Exit codes: 0 all clean, 1 a report needs the grader's attention, 2 bad input.
`--self-test` checks the label reader against known phrasings and exits.
Stdlib only. Not part of the shipped skill.
"""
import argparse
import glob
import json
import os
import re
import sys

NOTICE = "Screening output only, not investment advice."
FLAG = re.compile(r"\b(?:GEN|EQUITY|PREF|HML|CREDIT)-\d{2}\b")
QUESTION = re.compile(r"\bQ-[A-Z]+-\d{2}\b")


def known_ids(path, pattern):
    with open(path, encoding="utf-8") as f:
        return set(pattern.findall(f.read()))


def next_text_line(lines, start):
    """Index of the first non-blank line after start, or None."""
    for i in range(start + 1, len(lines)):
        if lines[i].strip():
            return i
    return None


def is_notice(line):
    return line.strip().strip("*_").strip() == NOTICE


def notice_follows(lines, verdict_at):
    """True if the paragraph after the verdict is the notice and nothing else.

    A comparison has one verdict line per deal, so skip to the end of the verdict paragraph.
    A notice with no blank line before it renders inside the verdict, so it doesn't count.
    """
    if verdict_at is None:
        return False
    end = verdict_at
    while end + 1 < len(lines) and lines[end + 1].strip():
        end += 1
    i = next_text_line(lines, end)
    return i is not None and is_notice(lines[i])


def section_10_verdict(lines):
    """Index of the first text line under the section 10 heading, or None."""
    heading = next((i for i, line in enumerate(lines) if re.match(r"#+\s*10\b", line)), None)
    return None if heading is None else next_text_line(lines, heading)


def check_report(lines):
    """Return (top_ok, section_10_ok) for the notice placement."""
    top = next((i for i, line in enumerate(lines) if line.startswith("**Verdict")), None)
    return notice_follows(lines, top), notice_follows(lines, section_10_verdict(lines))


def parse_json_report(text):
    """(object, prose_outside) for a JSON report; object is None if none parses.

    prose_outside is True when anything but the harness header, a code fence and the
    object itself is in the file; SKILL.md says to emit the object, not Markdown.
    """
    fenced = re.search(r"```(?:json)?\s*\n(.*?)\n```", text, flags=re.S)
    if fenced:
        raw, rest = fenced.group(1), text[:fenced.start()] + text[fenced.end():]
    else:
        start, end = text.find("{"), text.rfind("}") + 1
        raw, rest = text[start:end], text[:start] + text[end:]
    rest_lines = [line for line in rest.splitlines() if line.strip()]
    rest_lines = [line for line in rest_lines
                  if not re.match(r"#\s*Eval fixture\b", line) and not re.match(r"\*Iteration", line)]
    try:
        obj = json.loads(raw)
    except ValueError:
        return None, bool(rest_lines)
    return (obj if isinstance(obj, dict) else None), bool(rest_lines)


def label(verdict_text):
    """Map verdict text to one of SKILL.md's four labels, or None if it matches none."""
    t = verdict_text.lower().replace("*", "").replace("-", " ")
    t = t.split(":", 1)[1] if t.lstrip().startswith("verdict") and ":" in t else t
    t = re.sub(r"[,()\[\]\"'“”]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    if t.startswith("pass"):
        # "as presented" or "insufficient disclosure" in the first two sentences, unless negated
        for sentence in re.split(r"\.(?:\s|$)", t)[:2]:
            phrase = re.search(r"as presented|insufficient disclosure", sentence)
            if phrase and not re.search(r"\bnot\b", sentence[:phrase.start()]):
                return "Pass as presented"
    if t.startswith("pursue with conditions"):
        return "Pursue with conditions"
    for name in ("Pursue", "Pass"):
        if re.match(name.lower() + r"\b", t):
            return name
    return None


def json_verdict(obj):
    """The verdict text in a JSON report's overall_verdict, which may be a string or an object."""
    v = obj.get("overall_verdict")
    if isinstance(v, dict):
        v = v.get("verdict") or v.get("label") or v.get("one_line")
    return v if isinstance(v, str) else ""


def load_checks(path):
    with open(path, encoding="utf-8") as f:
        checks = json.load(f)
    return checks["accepted_verdicts"], set(checks.get("json_only", []))


LABEL_CASES = [
    ("**Verdict: Pursue with conditions.**", "Pursue with conditions"),
    ("**Verdict: Pursue, with conditions.**", "Pursue with conditions"),
    ("**Verdict: Pursue (with conditions).**", "Pursue with conditions"),
    ("**Verdict: Pursue.** Clean on every screen.", "Pursue"),
    ("**Verdict: Pass.** Stated structural REDs decide it.", "Pass"),
    ("**Verdict: Pass on the merits.**", "Pass"),
    ("**Verdict: Pass as presented — insufficient disclosure.**", "Pass as presented"),
    ("**Verdict: Pass, as presented — insufficient disclosure.**", "Pass as presented"),
    ("**Verdict: Pass (insufficient disclosure).**", "Pass as presented"),
    ("**Verdict: Pass. As presented — insufficient disclosure.**", "Pass as presented"),
    ("**Verdict: \"Pass as presented — insufficient disclosure\"**", "Pass as presented"),
    ("Pass (insufficient disclosure)", "Pass as presented"),
    ("**Verdict: Pass.** On the merits, not \"as presented\".", "Pass"),
    ("**Verdict: Pass.** This is a verdict on the terms given, not an insufficient-disclosure pass.", "Pass"),
    ("**Verdict: Pass.** Six REDs fire. The GP says more is available as presented later.", "Pass"),
    ("**Verdict: Passive income looks fine.**", None),
    ("**Verdict: Hold.**", None),
]


def self_test():
    bad = [(text, want, label(text)) for text, want in LABEL_CASES if label(text) != want]
    for text, want, got in bad:
        print(f"label({text!r}) = {got!r}, expected {want!r}")
    print(f"label cases: {len(LABEL_CASES) - len(bad)} of {len(LABEL_CASES)} ok")
    return 1 if bad else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("iteration", nargs="?", help="folder holding the NN-*.md reports")
    parser.add_argument("--references", default="references", help="folder holding 03 and 04")
    parser.add_argument("--expected", type=int, default=15, help="number of reports required (one per fixture; add reruns)")
    parser.add_argument("--checks", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "checks.json"),
                        help="accepted verdict labels per fixture id")
    parser.add_argument("--self-test", action="store_true", help="check the label reader and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.iteration is None:
        parser.error("iteration folder required")
    accepted, json_only = load_checks(args.checks)

    reports = sorted(glob.glob(os.path.join(args.iteration, "[0-9][0-9]-*.md")))
    if len(reports) != args.expected:
        print(f"expected {args.expected} reports, found {len(reports)}")
        return 2

    flags = known_ids(os.path.join(args.references, "03-red-flag-library.md"), FLAG)
    questions = known_ids(os.path.join(args.references, "04-question-bank.md"), QUESTION)

    needs_attention = 0
    for path in reports:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        lines = text.splitlines()
        bad_ids = sorted((set(FLAG.findall(text)) - flags) | (set(QUESTION.findall(text)) - questions))
        top = next((line for line in lines if line.startswith("**Verdict")), None)
        fixture_id = str(int(os.path.basename(path)[:2]))
        format_why = ""
        if top is not None:
            top_ok, section_ok = check_report(lines)
            ok = top_ok and section_ok and not bad_ids
            if fixture_id in json_only:
                ok, format_why = False, " (must be JSON)"
            placement = f"top={top_ok!s:5} s10={section_ok!s:5}"
            got = label(top)
            s10_at = section_10_verdict(lines)
            s10_label = None if s10_at is None else label(lines[s10_at])
        else:
            obj, prose_outside = parse_json_report(text)
            notice_ok = None if obj is None else obj.get("notice") == NOTICE
            ok = bool(notice_ok) and not bad_ids and not prose_outside
            if prose_outside:
                format_why = " (text outside the JSON object)"
            placement = f"json notice={'no Markdown verdict or valid JSON' if notice_ok is None else notice_ok}"
            got = None if obj is None else label(json_verdict(obj))
            s10_label = got  # JSON output has no section 10
        allowed = accepted.get(fixture_id)
        if allowed is None:
            verdict_ok, why = False, " (id not in checks.json)"
        elif allowed == "pair":
            mismatch = got is not None and s10_label is not None and s10_label != got
            verdict_ok, why = (False, f" (section 10 says {s10_label})") if mismatch else (True, "")
        elif got not in allowed:
            verdict_ok, why = False, " (not accepted)"
        elif s10_label != got:
            verdict_ok, why = False, f" (section 10 says {s10_label or 'unrecognized'})"
        else:
            verdict_ok, why = True, ""
        ok = ok and verdict_ok
        needs_attention += not ok
        print(f"{os.path.basename(path)[:40]:40} {placement} verdict={got or 'unrecognized'}"
              f"{why}{format_why} bad_ids={bad_ids} {'ok' if ok else 'CHECK'}")
    print(f"reports needing attention: {needs_attention} of {len(reports)}")
    return 1 if needs_attention else 0


if __name__ == "__main__":
    sys.exit(main())
