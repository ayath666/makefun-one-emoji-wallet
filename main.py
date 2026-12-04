#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.

The entry: a single drop of blood. In trader slang a wallet that is
"bleeding" needs no explanation — every trader has watched one bleed,
and the bleaker the emoji, the harder it hits.
"""

import os

ENTRY = "\U0001fa78"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, and the brief requires exactly one emoji and nothing else.
# Fail loudly instead of shipping an entry the gate would refuse.
assert 1 <= len(ENTRY) <= 280, "entry outside the 1-280 character gate"
assert len(ENTRY) == 1, "entry must be exactly one emoji"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} character(s) to {path}: {ENTRY}")


if __name__ == "__main__":
    main()
