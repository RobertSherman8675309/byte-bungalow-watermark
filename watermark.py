#!/usr/bin/env python3
# CREATED 2026-08-15 - Byte Bungalow watermark CLI: detect or clean invisible AI watermark characters.
"""
watermark.py - find or remove the invisible characters that mark AI-generated text.

    python3 watermark.py detect <path> [<path> ...]      # report, exit 1 if any found
    python3 watermark.py clean  <path> [--apply]          # dry run unless --apply
    options: --ext .md,.txt   limit to these extensions

Detect exits non-zero when watermarks are present, so it can gate a build/ship step.
Clean writes NOTHING until you pass --apply.
"""
import argparse, os, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm_core

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".astro", "dist", ".cache"}
MAX_BYTES = 5_000_000

def _name(ch):
    try: return unicodedata.name(ch)
    except ValueError: return "U+%04X" % ord(ch)

def iter_files(root, exts):
    if os.path.isfile(root):
        yield root; return
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for n in fns:
            if exts and os.path.splitext(n)[1].lower() not in exts: continue
            yield os.path.join(dp, n)

def read(fp):
    try:
        if os.path.getsize(fp) > MAX_BYTES: return None
        with open(fp, "r", encoding="utf-8") as f: return f.read()
    except (UnicodeDecodeError, PermissionError, OSError): return None

def cmd_detect(args, exts):
    dirty = hits = 0
    for path in args.paths:
        for fp in iter_files(path, exts):
            c = read(fp)
            if c is None: continue
            found = list(wm_core.find(c))
            if not found: continue
            dirty += 1; hits += sum(n for _,_,n in found)
            if not args.quiet:
                print(fp)
                for ln, ch, n in found:
                    print("    line %d: %s (U+%04X) x%d" % (ln, _name(ch), ord(ch), n))
    print("\n%s: %d char(s) across %d file(s)." % ("CLEAN" if not dirty else "WATERMARKS FOUND", hits, dirty))
    return 0 if not dirty else 1

def cmd_clean(args, exts):
    changed = scanned = 0
    for path in args.paths:
        for fp in iter_files(path, exts):
            c = read(fp)
            if c is None: continue
            scanned += 1
            out = wm_core.clean(c)
            if out != c:
                changed += 1
                print(("APPLIED " if args.apply else "WOULD FIX ") + "%s (%+d chars)" % (fp, len(c)-len(out)))
                if args.apply:
                    with open(fp, "w", encoding="utf-8") as f: f.write(out)
    mode = "APPLIED" if args.apply else "DRY RUN (no files written)"
    print("\n%s: %d file(s) with watermarks, %d scanned." % (mode, changed, scanned))
    if changed and not args.apply: print("Re-run with --apply to write the changes.")
    return 0

def main():
    ap = argparse.ArgumentParser(description="Detect or clean invisible AI watermark characters.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("detect"); d.add_argument("paths", nargs="+"); d.add_argument("--ext", default=""); d.add_argument("--quiet", action="store_true")
    c = sub.add_parser("clean");  c.add_argument("paths", nargs="+"); c.add_argument("--ext", default=""); c.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    exts = {e if e.startswith(".") else "."+e for e in (x.strip().lower() for x in args.ext.split(",")) if e}
    sys.exit(cmd_detect(args, exts) if args.cmd == "detect" else cmd_clean(args, exts))

if __name__ == "__main__":
    main()
