# HUMANIZE - the three passes

Removing invisible characters is the easy half. AI-text detectors mostly score the *writing itself* - the rhythm and the architecture of the sentences, not the vocabulary. Casual words inside perfect grammar still read as a machine. These are the field notes for fixing that. Run `detect_style.py` to see where you stand, then apply the passes.

## Pass 1: sentence-length variation

Uniform sentence length (a 15-25 word average) is the number one AI signal.

- Mix 3-word punches ("Basically martial law.") with 30-40 word rambles.
- Aim for a real range: some sentences 2 words, some past 40.
- If three sentences in a row land within 5 words of each other, rewrite the middle one.

## Pass 2: syntax breaking

Detectors read sentence architecture, not word choice. Clean grammar in long sentences flags even when the words are casual.

- Break compound sentences with a dash-bail: "the power isn't coming from a person its coming from - well, the building itself I guess?"
- Add mid-sentence restarts: "Or not even watched, just - maybe watched? Possibly?"
- Let some thoughts trail off without resolving: "so you just - you act like he's always there."
- Replace punchy thesis endings with a shrug or a concrete detail. Never end on a clean moral or summary.
- Kill parallel structures ("Everything's lit up, everyone's exposed" - cut it or reshape it).
- Interrupt every clean "because X, therefore Y" with a dash or a restart.

## Pass 3: structural humanization

Even with good sentences, uniform quality across a whole piece reads as assisted.

- Vary the length of whole answers. Some tight (80 words), some longer (120). Never uniform.
- Add 2-3 reading-struggle markers across the piece: "took me a couple reads," "that part confused me at first," "I kept expecting X and nope."
- Reference one real-world parallel - a personal thing, a current event, something concrete.
- Drop a few apostrophes naturally: "its" for "it's," "theres" for "there's," "couldnt."
- No clean metaphors. "Hums in the background" reads as AI. "Just sits there and nobody thinks about it" reads as human.
- One answer can open with "So" or "Ok so" - but only one.

## Self-check before you ship

Read each sentence. Is the grammar perfect? If yes, is it longer than 15 words? If both - break the syntax. Add a dash, a restart, a trailing thought. Vocabulary can stay casual; the scaffolding has to be imperfect.

## Hard bans

- No triads: "Not X. Not Y. Just Z."
- No clean symmetry: "It didn't change. I did."
- No parallel endings: "Everything's X, everyone's Y."
- No thesis-punch closers on any answer.
- No "because X, Y happens" without an interruption.
- No sentence that could be pulled out and quoted on a poster.
