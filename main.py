#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "One Line: The Funniest Reason You
Are Running Late Today".

One line: the funniest excuse for running late today, standing alone
and landing on first read. No alarm clock, no traffic, no cat — the
culprit is a toddler who hid a shoe and then joined the search like
the detective in his own crime scene. Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my toddler hid one of my shoes, then helped "
    "me look for it, slowly, like a tiny detective who did it."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 200  # the bounty gate: UTF-8 text of 1 to 200 characters


CLICHES = ("alarm", "traffic", "cat", "dog ate", "overslept", "bus was late")
BEATS = ("toddler hid", "helped me look", "tiny detective who did it")


def check(text: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    The gate wants UTF-8 text of 1 to 200 characters, not only
    white space; the brief wants one line that lands on first read,
    so also refuse line breaks, padding, a missing final full stop,
    any stock excuse the judge has heard a thousand times, and a
    joke whose three beats (the hiding, the search, the detective)
    fell out of order.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    if not text.endswith("."):
        raise ValueError("entry must read as one finished sentence")
    lowered = text.lower()
    for cliche in CLICHES:
        if cliche in lowered:
            raise ValueError(f"entry leans on the stock excuse {cliche!r}")
    positions = [lowered.find(beat) for beat in BEATS]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("the joke's beats must run hiding, search, detective")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
