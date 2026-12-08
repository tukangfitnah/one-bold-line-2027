#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction to /output/entry.txt.

The prediction commits to one checkable event: the first nine-figure deal
closed entirely on-chain by an AI agent, with no human on either side.
It is specific (a $100M deal, settled in stablecoins), surprising (no human
in the loop at all), and plausible inside 2027 (agent wallets, on-chain
settlement and stablecoin rails already exist; only the scale is new).

Deterministic, no network, no input files: the text below is the entry.
"""

import os

# The house gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space, and exactly one line.
# Review note (2026-12-08): the entry is written with no trailing newline so
# the file holds exactly the prediction (152 characters); the em dash is a
# single UTF-8 character and counts once toward the 200-character gate.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200

PREDICTION = (
    "In 2027, an AI agent will close the first $100M deal entirely on-chain "
    "— negotiating, signing and settling in stablecoins, "
    "with no human on either side."
)


def validate(line: str) -> str:
    """Check the prediction against the bounty gate; fail loudly if it drifts."""
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be exactly one line")
    if not line.strip():
        raise ValueError("prediction must not be only white space")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(
            f"prediction is {len(line)} characters; gate allows "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    return line


def main() -> None:
    line = validate(PREDICTION)
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
