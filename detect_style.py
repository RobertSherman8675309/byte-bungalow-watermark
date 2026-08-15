#!/usr/bin/env python3
# CREATED 2026-08-15 - Byte Bungalow: read-only prose-signal flagger (AI writing tells).
"""
detect_style.py - flags the PROSE signals that AI-text detectors (ZeroGPT,
GPTZero, and similar) actually measure. Read-only: it reports numbers and flags,
it never rewrites. A human judges and edits.

    python3 detect_style.py <file>
    python3 detect_style.py <file> --quiet     # summary line only

This is a heuristic, not a verdict. It measures what is measurable (sentence
rhythm and a few giveaway patterns) and hands you the numbers. It does NOT prove
text was or was not AI-written, and it does NOT touch any statistical/token-level
watermark - only that model's own detector can read those.

Signals (from the field notes in HUMANIZE.md):
  * Sentence-length uniformity - the #1 detector signal. Low variance = robotic.
  * Share of sentences in the 15-25 word "AI band."
  * Triads ("x, y, and z" rhythm) and "Not X. Not Y." symmetry.
"""
import argparse, re, statistics, sys

SENT = re.compile(r"(?<=[.!?])\s+")
WORD = re.compile(r"[A-Za-z0-9']+")
TRIAD = re.compile(r"\b\w+,\s+\w+,?\s+and\s+\w+\b")
NOTNOT = re.compile(r"\bNot\b[^.?!]*[.?!]\s+Not\b[^.?!]*[.?!]", re.IGNORECASE)


def sentences(text):
    return [s for s in SENT.split(text.strip()) if s.strip()]


def analyze(text):
    sents = sentences(text)
    lens = [len(WORD.findall(s)) for s in sents]
    flags = []
    stats = {}
    if len(lens) >= 5:
        mean = statistics.mean(lens)
        sd = statistics.pstdev(lens)
        band = sum(1 for x in lens if 15 <= x <= 25) / len(lens)
        stats = {"sentences": len(lens), "mean_len": round(mean, 1),
                 "stdev_len": round(sd, 1), "pct_15_25": round(band * 100)}
        if sd < 5.0:
            flags.append("Uniform sentence length (stdev %.1f < 5) - the top AI tell. Mix 3-word punches with 30-40 word rambles." % sd)
        if band > 0.6:
            flags.append("%d%% of sentences sit in the 15-25 word AI band. Break the rhythm." % round(band * 100))
    else:
        stats = {"sentences": len(lens), "note": "too short to judge rhythm (need 5+ sentences)"}

    t = len(TRIAD.findall(text))
    if t:
        flags.append("%d triad(s) ('x, y, and z' rhythm). Kill the parallel structure." % t)
    nn = len(NOTNOT.findall(text))
    if nn:
        flags.append("%d 'Not X. Not Y.' symmetry pattern(s). Rewrite one side." % nn)
    return stats, flags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    try:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    except (UnicodeDecodeError, PermissionError, OSError) as e:
        print("cannot read %s: %s" % (args.file, e)); sys.exit(2)

    stats, flags = analyze(text)
    if not args.quiet:
        print("stats:", ", ".join("%s=%s" % (k, v) for k, v in stats.items()))
        for fl in flags:
            print("  FLAG:", fl)
    print("\n%s: %d style flag(s)." % ("CLEAN" if not flags else "AI-STYLE TELLS", len(flags)))
    sys.exit(0 if not flags else 1)


if __name__ == "__main__":
    main()
