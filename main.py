#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry writer.

Writes a single short Bitcoin price forecast for the close of 2026-12-04
to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).

Grounded in live market data from 2026-12-03: BTC opened ~$58,857, fell
~11% intraday to a $52,033 low on the NSA/Cloudflare post-quantum
warnings, with $1.82B of liquidations (Finnhub, CoinDesk, CoinStats).
Call: bounce toward $54,800 off the $52k flush low; falsified by a
close below $52,000.
"""
import os
import stat

ENTRY = (
    "Tomorrow's close: $54,800. Bitcoin slid 11% to $52,033, wiping "
    "$1.82B of long leverage. That flush leaves a $52k floor: forced "
    "selling is spent, and short-covering lifts price back toward "
    "$54,800. A close below $52,000 disproves it."
)


def main():
    # Gate: UTF-8 text of 1-280 characters, not only white space.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Readback check: what we wrote is what we intended.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "readback mismatch"


if __name__ == "__main__":
    main()
