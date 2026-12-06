"""The Hundred-Play Pitch Jam: a four-line pitch for an original game.

Writes the pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The game is "Saltlight": you are the last lighthouse keeper, and the
sea sends hungry spirits to snuff your light. Replayability carries
the pitch on purpose -- the judge ranks replayability first -- so
every night the tide redraws the shore and deals new spirit mixes
and lantern combos, and no two shifts ever play the same.
"""

import os
import sys

ENTRY = (
    "Name: Saltlight\n"
    "Hook: You are the last lighthouse keeper, and the sea sends hungry "
    "spirits to snuff your light.\n"
    "Core loop: In the first 30 seconds you snatch a glowing spirit, "
    "match it to the right lantern, and light it before the next wave "
    "crashes in.\n"
    "Why replay: Each night the tide redraws the shore and deals new "
    "spirit mixes and lantern combos, so every shift plays differently "
    "and one more night always tempts you back."
)

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def fail(message):
    print(f"gate failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    # Read-back verification gate: the file must be byte-exactly what
    # was designed, exactly four labelled lines, within the limits.
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if text != ENTRY + "\n":
        fail("entry.txt is not byte-exact")
    body = text.rstrip("\n")
    if "\t" in body:
        fail("tabs found")
    lines = body.split("\n")
    if len(lines) != 4:
        fail(f"expected exactly 4 lines, found {len(lines)}")
    for label, line in zip(LABELS, lines):
        if not line.startswith(label + " "):
            fail(f"line must start with '{label} ', got: {line!r}")
        if line != line.strip() or "  " in line:
            fail("leading/trailing whitespace or double spaces found")
    if not 1 <= len(body) <= 800:
        fail(f"entry is {len(body)} chars, must be 1-800")
    words = body.split()
    if len(words) > 120:
        fail(f"entry is {len(words)} words, max 120")
    hook = lines[1][len("Hook: "):]
    if hook.count(".") != 1 or not hook.endswith("."):
        fail("hook must be exactly one sentence")
    if any(not line.strip() for line in lines):
        fail("empty line found")
    print(
        f"ok: entry.txt written "
        f"({len(lines)} lines, {len(words)} words, {len(body)} chars)"
    )


if __name__ == "__main__":
    main()
