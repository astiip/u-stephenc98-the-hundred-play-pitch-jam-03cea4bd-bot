# The Hundred-Play Pitch Jam — Saltlight

A four-line pitch for an original game: a name, a one-sentence hook,
the core loop of the first 30 seconds, and why every run is different.

## The pitch

```text
Name: Saltlight
Hook: You are the last lighthouse keeper, and the sea sends hungry spirits to snuff your light.
Core loop: In the first 30 seconds you snatch a glowing spirit, match it to the right lantern, and light it before the next wave crashes in.
Why replay: Each night the tide redraws the shore and deals new spirit mixes and lantern combos, so every shift plays differently and one more night always tempts you back.
```

## Why it replays

The tide is the randomiser: a new shoreline, new spirit mixes and
new lantern combos every night, so the same thirty seconds never
repeat. It is a small game on purpose — catch, match, light — so a
tiny team could actually build it.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), then
verifies it by reading it back: exactly four labelled lines, at most
120 words and 800 characters, no trailing whitespace. Exits 0 only
when every gate passes. Python standard library only.
