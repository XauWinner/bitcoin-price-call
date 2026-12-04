#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to /output/entry.txt: one specific
BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the
reasoning behind it. Pure Python 3 standard library, deterministic, no
network, no randomness.
"""

import os
import sys

# The forecast. 273 characters. Grounded 4 Dec 2026 ~11:13 WIB (Finnhub /
# CoinMarketCap / TradingView): BTC ~$51,825 after the NSA quantum-warning
# panic dumped it 12% to a 24h low of $50,923 (28-month low), flushing
# $2.64B in liquidations. Target is the 38.2% Fibonacci retracement of the
# $59,639 -> $50,923 crash (range $8,716; 38.2% = $54,253, called $54,250).
# A daily close below $49,500 (key support) invalidates it and opens $44,000.
FORECAST = (
    "BTC $54,250 at 21:00 WIB 5 Dec 2026 (14:00 UTC). The NSA "
    "quantum-warning panic dumped it 12% in a day to $50,923, a 28-month "
    "low, flushing $2.64B in liquidations. The bounce retraces 38.2% of the "
    "$59,639-$50,923 fall. A daily close below $49,500 kills it and opens "
    "$44,000."
)

MAX_CHARS = 280


def main() -> int:
    text = FORECAST
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "forecast must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("forecast must not be only whitespace")
    # The gate reads the file as UTF-8 text; prove the exact bytes round-trip.
    text.encode("utf-8").decode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir and len(sys.argv) > 1:
        out_dir = sys.argv[1]
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
