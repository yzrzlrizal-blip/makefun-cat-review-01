#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line -- the honest review a cat would give its human --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure stdlib, deterministic, no trailing newline.
"""

import os
import sys

LINE = (
    "He locks the doors, eats over my laptop bed, serves dinner late, "
    "then reports my 3am zoomies to the landlord. One star."
)
# The gate counts bytes: one line, 1-120 chars, no trailing newline.
LINE = LINE.strip()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 120:
        print(f"entry must be 1-120 bytes, got {len(data)}", file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    # Verify what landed on disk, byte for byte.
    with open(path, "rb") as f:
        if f.read() != data:
            print("verification failed: entry.txt mismatch", file=sys.stderr)
            return 1
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
