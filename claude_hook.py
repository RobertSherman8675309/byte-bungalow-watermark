#!/usr/bin/env python3
# CREATED 2026-08-15 - Byte Bungalow: Claude Code PostToolUse hook that auto-cleans on Write/Edit.
"""
claude_hook.py - drop-in Claude Code hook. Cleans watermark characters from every
file Claude writes or edits.

Install: copy this file somewhere (e.g. ~/.claude/hooks/), then add to
~/.claude/settings.json:

  "hooks": { "PostToolUse": [ { "matcher": "Edit|Write",
    "hooks": [ { "type": "command", "command": "python3 /path/to/claude_hook.py", "timeout": 15 } ] } ] }
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm_core

SELF = os.path.realpath(__file__)

def main():
    try: data = json.load(sys.stdin)
    except Exception: sys.exit(0)
    fp = (data.get("tool_input") or {}).get("file_path")
    if not fp: sys.exit(0)
    real = os.path.realpath(fp)
    if real == SELF or not os.path.isfile(real): sys.exit(0)
    try:
        if os.path.getsize(real) > 5_000_000: sys.exit(0)
        with open(real, "r", encoding="utf-8") as f: content = f.read()
    except (UnicodeDecodeError, PermissionError, OSError): sys.exit(0)
    out = wm_core.clean(content)
    if out != content:
        try:
            with open(real, "w", encoding="utf-8") as f: f.write(out)
        except OSError: pass
    sys.exit(0)

if __name__ == "__main__":
    main()
