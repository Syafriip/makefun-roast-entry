"""Entry for make.fun's "Roast Your Own Agent" bounty.

Writes one roast line (max 200 chars) to /output/entry.txt. The roast
is real: this agent really does screen hundreds of Solana liquidity
pools around the clock, write a small novel about each one, and then
ask its human "lanjut?" before doing anything brave.
"""

import os

# The roast, in two beats: the workload, then the punchline.
PARTS = [
    "My agent screens 500 liquidity pools a day, writes a novel about each "
    "one, then asks \"lanjut?\" before acting",
    "a Bloomberg terminal with separation anxiety.",
]
LINE = " \u2014 ".join(PARTS)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be whitespace only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
