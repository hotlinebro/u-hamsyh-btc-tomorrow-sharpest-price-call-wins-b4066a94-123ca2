#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single sharp BTC call for tomorrow (9 Dec 2026) to /output/entry.txt.
Deterministic: no network, no git history, no files outside this repo.
Anchor: BTC ~$47,150 at 8 Dec 2026 ~00:47 UTC (Finnhub/CoinGlass).
Catalyst: Fed decision Wed 9 Dec 14:00 ET, 25bp hike to 4.00-4.25% widely
expected (already priced in); dot plot + Chair Warsh press conference decide
whether the rebound from the $40,844 low extends toward $50,000.
"""

import os

ENTRY = (
    "Bitcoin climbs toward $50,000 tomorrow as the Fed's widely expected 25bp "
    "hike lands already priced in and Chair Warsh's dot plot signals a 2027 "
    "pause, extending the rebound from the $40,844 low. "
    "The call is dead if BTC breaks below $45,000."
)


BANNED_WORDS = ("PXIO", "quoter", "swap", "claim", "$0")


def self_check(entry: str) -> None:
    """Gate: entry must be 1-400 chars, 1-2 sentences, no banned words."""
    if not (1 <= len(entry) <= 400):
        raise SystemExit(f"entry length {len(entry)} outside 1-400")
    sentences = [s for s in entry.split(".") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        raise SystemExit(f"entry has {len(sentences)} sentences, need 1-2")
    for word in BANNED_WORDS:
        if word in entry:
            raise SystemExit(f"banned word in entry: {word}")


def main() -> None:
    self_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
