"""Write one Bitcoin closing-price call for 7 December to entry.txt.

Deterministic, no network, no input: the entry text is fixed in ENTRY and
is written exactly as-is to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
chmod 0644, then the program exits at once.
"""

import os
from pathlib import Path

ENTRY = "Bitcoin closes 7 December at $42,800 (Binance BTC/USDT). Three closes lower in a row after the $46,000 break, record ETF outflows, and no bid above the $45,400 24h high — the slide targets the $40,797 low. Invalidation: a close back above $45,400."

assert 1 <= len(ENTRY) <= 280, "entry text must be 1-280 characters"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
