"""Write the BTC Friday price call (exact number, one reason) to entry.txt."""

import os
import sys

ENTRY_TEXT = (
    "BTC $42,850 on Friday, Dec 18: today's break under $45,055 leaves "
    "thin bids, so forced sellers keep chasing price lower into the weekend."
)


def main():
    assert 1 <= len(ENTRY_TEXT) <= 160
    assert "\n" not in ENTRY_TEXT
    assert ENTRY_TEXT.strip()
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
