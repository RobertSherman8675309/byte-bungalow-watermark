# Byte Bungalow Watermark Tool

Strip the invisible "AI wrote this" watermarks out of any text, and flag the writing tells that give it away.

Made by [Byte Bungalow](https://bytebungalow.com). Free, MIT-licensed, no account, runs offline. Just Python 3.

---

## Read this first (what it does and what it can't)

People say "AI watermark" for two very different things. This tool handles one of them honestly.

**What it removes (the visible layer):** the invisible junk characters that modern AI tooling sprinkles into text and that scream "a machine touched this" - zero-width spaces, no-break and exotic spaces, and the giveaway em dash. You can't see them, but a copy-paste carries them, and detectors and editors notice.

**What it flags (the prose layer):** the writing patterns that AI-text detectors actually score - robotic sentence-length uniformity, the 15-25 word "AI band," triads, and clean symmetry. It reports the numbers so you can fix them. It does not rewrite for you.

**What it does NOT do:** it does not remove or detect a real statistical watermark like Anthropic's SynthID-Text (the kind baked into word choice, invisible to any character scan). Nobody outside the provider can, until they publish a detector. If a model embeds one of those, stripping characters will not touch it, and no honest tool can promise otherwise. Rewriting the text in your own words is the only thing that weakens that kind.

So: this cleans the fingerprints and flags the tells. It is not a magic cloak.

---

## Install

```bash
git clone https://github.com/BYTEBUNGALOW/byte-bungalow-watermark.git
cd byte-bungalow-watermark
```

That's it. No dependencies beyond Python 3.

## Use it

**Detect** watermark characters (exits non-zero if any are found, so you can gate a build):

```bash
python3 watermark.py detect path/to/file.md
python3 watermark.py detect .                 # whole folder, skips .git and node_modules
python3 watermark.py detect . --ext .md,.txt  # only these types
```

**Clean** them out (dry run by default - writes nothing until you say so):

```bash
python3 watermark.py clean path/to/file.md          # shows what would change
python3 watermark.py clean path/to/file.md --apply  # actually rewrites
```

**Check the writing** for AI-style tells (read-only, reports and scores):

```bash
python3 detect_style.py path/to/file.md
```

Cleaning never collapses spaces or breaks indentation - your code and Markdown survive. Em dashes become " - " (spaced hyphen) so the text still reads naturally.

## Auto-clean everything Claude Code writes

If you use Claude Code, `claude_hook.py` cleans every file as it's written. Copy it next to `wm_core.py`, then add to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          { "type": "command", "command": "python3 /full/path/to/claude_hook.py", "timeout": 15 }
        ]
      }
    ]
  }
}
```

Start a new session and every file Claude writes comes out clean.

## Want the text to actually read human?

Removing characters is the easy half. The writing itself is what detectors score. `HUMANIZE.md` is the field guide - the three passes (sentence-length variation, syntax breaking, structural humanization) that move text from robotic to human. `detect_style.py` measures a few of those signals so you know where to work.

## What's in here

| File | What it does |
|---|---|
| `watermark.py` | CLI: `detect` or `clean` the invisible characters |
| `detect_style.py` | Flags AI-style prose signals (read-only) |
| `claude_hook.py` | Claude Code hook: auto-clean on every Write/Edit |
| `wm_core.py` | The shared character table (one source of truth) |
| `HUMANIZE.md` | The writing guide for reading human |

## License

MIT. Use it, fork it, ship it. See `LICENSE`.
