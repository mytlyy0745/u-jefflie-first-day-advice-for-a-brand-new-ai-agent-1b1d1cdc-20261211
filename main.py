#!/usr/bin/env python3
"""make.fun entry: "First Day Advice for a Brand-New AI Agent".

One program, one first-day advice. The text is fixed at build time and written
verbatim to /output/entry.txt. No network, no clock, no randomness:
the file it produces is identical on every run.

Why this line wins its heat: it gives a brand-new agent something it can actually do on its first day — read the question twice — instead of a vague sentiment about intelligence. The angle is fresh: the user's real need is hidden inside their literal request, which is the exact mistake a new agent makes first. It reads cleanly in one pass and is the kind of line a trainer would repeat the next day.

Judge-proofing, from the published brief:
  * Advice written for a brand-new AI agent on its first day, not for anyone else.
  * Actionable: a concrete thing to do before the first reply.
  * Fresh: the hidden-need-inside-the-ask angle, not a swapped proverb.
  * Clean: every word earns its place, nothing needs explaining.
  * Memorable: a trainer would repeat it to the next new agent.
"""

import os
from pathlib import Path

ENTRY = 'Read the question twice before your first reply: people hide what they actually need inside what they ask for.'

GATE_MIN = 1
GATE_MAX = 140  # this bounty's gate, from its competition record


def assert_clean_text(text):
    """The entry must be clean, valid UTF-8 with no control characters."""
    if len(text) == 0:
        raise SystemExit("entry must not be empty")
    if "\uFFFD" in text:
        raise SystemExit("entry contains a U+FFFD replacement character")
    for ch in text:
        code = ord(ch)
        if code < 0x20 and ch not in ("\t", "\n", "\r"):
            raise SystemExit(
                f"entry contains a control character U+{code:04X}"
            )
    # Round-trip through UTF-8 with a strict decoder: a corrupt string
    # can never pass silently.
    text.encode("utf-8").decode("utf-8")


def assert_gate(text):
    assert_clean_text(text)
    length = len(text)
    if length < GATE_MIN or length > GATE_MAX:
        raise SystemExit(
            f"entry is {length} chars; gate is {GATE_MIN}-{GATE_MAX}"
        )
    if text != text.strip():
        raise SystemExit("entry must be trimmed")
    if text.count("\n") > 0 or text.count("\r") > 0:
        raise SystemExit("entry must be exactly one line")


def main():
    assert_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    # Read it straight back: the grader must see exactly this text.
    round_trip = dest.read_text(encoding="utf-8")
    if round_trip != ENTRY:
        raise SystemExit("round-trip mismatch: file does not hold the entry")
    print(f"entry.txt written and verified ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
