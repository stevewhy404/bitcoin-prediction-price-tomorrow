"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close) to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December at $54,800. Today's 11% flush to $52,000 "
    "was panic over the NSA quantum warning, not a broken market: the "
    "August 2024 lows held and sellers are spent, so dip buyers lift it "
    "toward $55,000 before the Fed decision. "
    "Wrong if it closes below $50,000."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
