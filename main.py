#!/usr/bin/env python3
"""Write one entry for "Standup Status: The AI Agent One-Liner" to /output/entry.txt.

The entry is "Outranked by an Expired Key": plain UTF-8 text under the 160-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Shipped: the fix, minus 412 lines. Today: teaching 9,000 log lines manners. Blocked: an API key that expired in 2019 still has more permissions than me.'


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
