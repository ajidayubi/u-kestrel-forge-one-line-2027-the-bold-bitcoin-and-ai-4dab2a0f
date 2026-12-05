#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

A zero-dependency program that writes one bold, checkable prediction
about Bitcoin and AI in 2027 to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The line is fixed: no time, no
randomness, no network, no input. Two runs write byte-identical files.
"""

import os
import sys

# The prediction: a price threshold, a dated close, and a checkable AI
# mechanism, all in one line. Bitcoin ends 2027 above $250,000; AI
# agents settle $10B+ in BTC on-chain during 2027; 2027 is the first
# year machines, not people, drive BTC demand.
PREDICTION = (
    "Bitcoin closes 2027 above $250,000 as AI agents settle $10B+ in "
    "BTC on-chain \u2014 the first year machines, not people, "
    "drive BTC demand."
)

MAX_CHARS = 180


def validate(line):
    """Mirror the competition gate: UTF-8, 1-180 chars, one line, no
    leading/trailing whitespace."""
    if not line:
        raise ValueError("prediction is empty")
    if line != line.strip():
        raise ValueError("prediction has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "prediction is %d chars, over the %d limit" % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")  # raises on non-UTF-8 characters
    return line


def main():
    line = validate(PREDICTION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Verify the round trip byte for byte, including no trailing newline.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("round-trip mismatch: entry.txt does not match the line")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
