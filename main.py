#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun bounty entry.

Writes one panicked text message to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``).

The joke: it is not the stock "my alarm didn't go off" line. The alarms
*did* go off — all of them — but the sender's toddler had hidden the
phone in the rice cooker the night before, so every alarm steamed
silently inside a sealed pot. It is ridiculous, oddly specific, and
exactly the kind of detail a genuinely flustered parent would blurt
out to their boss two hours late, ending with a breathless "OTW now!".
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry boss, just woke up — my toddler hid my phone in the rice "
    "cooker, so all my alarms steamed silently. OTW now!"
)


def self_check(text: str) -> None:
    """Enforce the bounty gate: UTF-8, 1-180 chars, <=25 words, one line."""
    text.encode("utf-8")  # raises if not encodable as UTF-8
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be <=25 words, got {len(text.split())}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    self_check(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
