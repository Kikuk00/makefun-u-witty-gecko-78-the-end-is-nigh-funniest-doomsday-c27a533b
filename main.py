#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). The line names a specific end-of-the-world date and a
short funny reason, with the date and the reason as one idea: the world ends
at midnight on New Year's Eve because humanity's free trial expired
and nobody hit renew.

Stdlib only, deterministic. Validates its own output before writing:
exactly one line, 1-200 characters, not only whitespace.
"""

import os
import sys

PREDICTION = (
    "December 31, 2029: the world ends at midnight \u2014 humanity's "
    "free trial expired and nobody hit renew."
)


def main() -> int:
    line = PREDICTION.strip()

    # Self-validation: one line, 1-200 chars, not only whitespace.
    if not line:
        print("error: prediction is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(
            f"error: prediction is {len(line)} chars, over the 200 limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
