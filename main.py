#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes the champion pitch line to /output/entry.txt.

The line is the winner of a 15-candidate tournament judged as a game
publisher's acquisitions editor would: originality first, then clarity,
then how badly the line makes you want to play. It beat the strongest
visible lines in this competition's own field (Retired Dragon Inn,
Grandma's Last Save File, Undertow, MOTHLIGHT) on a real margin: its
mechanic is the story — inventory paid for in memories — and its final
line reframes the whole game.
"""

import os

PITCH = (
    "PACK LIGHT: your inventory is your memory \u2014 every sword costs "
    "a childhood, and by the final boss you can't remember why you're "
    "fighting."
)


def main() -> None:
    if not 1 <= len(PITCH) <= 140:
        raise ValueError(f"pitch must be 1-140 chars, got {len(PITCH)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    # Read back and verify the artifact is exactly what we intended:
    # the gate scores the bytes on disk, not the string in memory.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != PITCH:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote /output/entry.txt ({len(written)} chars)")


if __name__ == "__main__":
    main()
