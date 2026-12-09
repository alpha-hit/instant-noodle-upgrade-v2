#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — round 2 entry.

The upgrade: the empty seasoning sachet becomes a poaching pouch. One egg
goes into the spent foil, twists shut, simmers inside the noodle pot for
three minutes, and is slit open above the bowl so the yolk turns the broth
to silk. No extra pan, no extra tool — the pack upgrades itself.

Prints the entry line (one sentence, one line) and writes the exact same
line to entry.txt in $MAKEFUN_OUTPUT_DIR (or beside main.py when run by
hand), with read-back verification. Python 3.13, standard library only.
"""

import os
import sys

# The four beats of the upgrade, kept separate so each can be checked.
# Step 1 turns the trash into the tool; step 4 is the payoff.
STEPS = [
    "Crack one egg into the empty seasoning sachet, twist it shut",
    "drop it into the boiling noodles for three minutes",
    "then slit the foil open above the bowl",
    "so a poached egg slides out and its runny yolk turns the broth to silk",
]

MIN_WORDS, MAX_WORDS = 20, 45
MIN_CHARS, MAX_CHARS = 100, 300
BEAT_JOINER = ", "


def build_entry(steps: list[str]) -> str:
    """Join the steps into a single sentence ending in one full stop."""
    return BEAT_JOINER.join(steps) + "."


ENTRY = build_entry(STEPS)


def validate_entry(line: str) -> str | None:
    """Return an error message, or None when the line meets every rule."""
    words = line.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        return f"word count {len(words)} outside {MIN_WORDS}-{MAX_WORDS}"
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return f"char count {len(line)} outside {MIN_CHARS}-{MAX_CHARS}"
    if line.count(".") != 1 or not line.endswith("."):
        return "entry must be exactly one sentence"
    if any(mark in line for mark in ("!", "?", ";", ":")):
        return "entry must hold no other sentence-ending mark"
    if "\n" in line or "  " in line:
        return "entry must be a single line"
    # The twist is the sachet-as-pouch: the finished line must name it.
    for keyword in ("sachet", "egg", "yolk"):
        if keyword not in line:
            return f"entry lost its twist: missing {keyword!r}"
    return None


def entry_path() -> str:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else beside main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
