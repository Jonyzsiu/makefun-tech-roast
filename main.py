#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt. Deterministic: no
network, no randomness, no time dependence -- the same bytes every run.
"""

import os

ROAST = "AI promised to take my job, then asked me to prove I'm not a robot."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Guard the gate: 1-160 UTF-8 chars, not only whitespace, one line."""
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Verify the written bytes round-trip exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != ROAST:
            raise RuntimeError("written entry does not match ROAST")


if __name__ == "__main__":
    main()
