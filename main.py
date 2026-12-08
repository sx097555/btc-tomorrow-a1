#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes a one-to-two-sentence Bitcoin call for tomorrow (9 December 2026)
to /output/entry.txt.

Call (written 2026-12-08 ~00:18 UTC, BTC ~$47,470 — Coinbase spot
$47,470.26, Kraken last $47,426.80, Binance US $47,467.05, CoinGecko
$47,495; Kraken 24h range $45,846-$48,736, so the $49,000 target sits just
above the 24h high and the $46,000 invalidation sits just above the 24h low):
  Bitcoin climbs toward $49,000 on 9 December as US spot ETF flows flip to
  net inflows after the recent sell-off, with buyers defending $47,000.
  This call is wrong if BTC trades below $46,000.
"""

import os
import re

ENTRY = (
    "Bitcoin climbs toward $49,000 on 9 December as US spot ETF flows flip "
    "to net inflows after the recent sell-off, with buyers defending "
    "$47,000. This call is wrong if BTC trades below $46,000."
)

# The invalidation level must be a concrete, verifiable price.
INVALIDATION_PRICE = "$46,000"


def sentence_count(text: str) -> int:
    """Count sentences by terminal punctuation, ignoring decimals/commas."""
    return len(re.findall(r"[.!?](?:\s|$)", text))


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of 1-400 range"
    assert 1 <= sentence_count(text) <= 2, "entry must be one or two sentences"
    assert INVALIDATION_PRICE in text, "entry must state the invalidation price"
    assert "$49,000" in text, "entry must state the expected direction/target"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars, "
          f"{sentence_count(text)} sentences)")


if __name__ == "__main__":
    main()
