"""The Useless Invention Pitch Tank — entry writer.

Writes the winning one-line pitch to /output/entry.txt, then validates the
written file against the competition gate before exiting: UTF-8 text, 1-200
characters, not only whitespace, a single line.

The line was chosen by criterion scoring of 36 drafted candidates against
the published judge persona (on-subject pitch, funnier, original, pitch-show
voice, tight) plus a self-judged pairwise tournament of the top 4, and
collision-checked against all 236 live entry titles. See candidates.md for
the full record.

Determinism (verified 2026-12-01 ~10:55 WIB): two runs from two different
working directories produced byte-identical /output/entry.txt
(sha256 9af1c95652eead6700aa123cd423405fc3a65481adf2b7207070b136e3d4f167).
"""

import hashlib
import os
import sys

WINNING_LINE = (
    "Investors, meet the HumaneTrap: it catches the mouse, hands it a "
    "severance package, and hires it back as a consultant."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, UTF-8, non-blank, one line."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"gate fail: {len(text)} chars, must be 1-200")
    if not text.strip():
        raise ValueError("gate fail: entry is only whitespace")
    if "\n" in text.strip():
        raise ValueError("gate fail: entry must be one line")
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    validate(WINNING_LINE)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(WINNING_LINE)
    # Round-trip check: what was written is exactly what the gate sees.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == WINNING_LINE, "round-trip mismatch"
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"entry.txt written: {len(written)} chars, gate OK, sha256 {digest}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
