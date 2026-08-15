#!/usr/bin/env python3
# CREATED 2026-08-15 - Byte Bungalow watermark tool: shared char table + core logic.
"""
wm_core.py - the character table and core routines shared by every tool in this
repo (the CLI, the style checker import, and the Claude Code hook). One source of
truth so detector and cleaner can never disagree about what a watermark is.

Every special character is stored as an escape sequence, never a literal glyph,
so THIS FILE contains none of the characters it targets and can be cleaned by its
own tool without corrupting the table.
"""
import re

# Zero-width / invisible joiners -> removed outright.
REMOVE = [
    "\u200b",  # ZERO WIDTH SPACE
    "\u200c",  # ZERO WIDTH NON-JOINER
    "\u200d",  # ZERO WIDTH JOINER
    "\u2060",  # WORD JOINER
    "\ufeff",  # ZERO WIDTH NO-BREAK SPACE / BOM
]

# Exotic / non-standard spaces -> a plain ASCII space.
TO_SPACE = [
    "\u00a0",  # NO-BREAK SPACE
    "\u202f",  # NARROW NO-BREAK SPACE
    "\u2002",  # EN SPACE
    "\u2003",  # EM SPACE
    "\u2004",  # THREE-PER-EM SPACE
    "\u2005",  # FOUR-PER-EM SPACE
    "\u2006",  # SIX-PER-EM SPACE
    "\u2007",  # FIGURE SPACE
    "\u2008",  # PUNCTUATION SPACE
    "\u2009",  # THIN SPACE
    "\u200a",  # HAIR SPACE
    "\u205f",  # MEDIUM MATHEMATICAL SPACE
    "\u3000",  # IDEOGRAPHIC SPACE
]

EM_DASH = "\u2014"
_EM_DASH_RE = re.compile(r"[ \t]*" + EM_DASH + r"[ \t]*")

# The full set the detector flags = everything the cleaner acts on.
FLAG = set(REMOVE) | set(TO_SPACE) | {EM_DASH}


def clean(text):
    """Return text with watermark characters removed/normalized. Never collapses
    arbitrary space runs, so code indentation and Markdown alignment survive."""
    for ch in REMOVE:
        text = text.replace(ch, "")
    for ch in TO_SPACE:
        text = text.replace(ch, " ")
    text = _EM_DASH_RE.sub(" - ", text)
    return text


def find(text):
    """Yield (lineno, char, count) for every watermark character present."""
    for lineno, line in enumerate(text.splitlines(), 1):
        counts = {}
        for ch in line:
            if ch in FLAG:
                counts[ch] = counts.get(ch, 0) + 1
        for ch, n in counts.items():
            yield (lineno, ch, n)
