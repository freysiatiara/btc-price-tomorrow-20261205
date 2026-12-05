"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact Bitcoin price call (USD) for the Binance BTC/USDT daily
close at 00:00 UTC on 7 Dec 2026, plus one sentence of reasoning, to
/output/entry.txt. Standard library only.
"""

import os

# Final entry text: panel pick C4 ($44,200) — 2 votes (crowllm nemotron +
# hcnsec kimi-k3.1-pro), matches the builder's pairwise winner.
ENTRY_TEXT = "Bitcoin closes at $44,200. The dead-cat bounce after the $3.8 billion liquidation flush reclaims the $44,000 round level, but stalls below the $45,500 December 4 close as ETF outflows keep pressure on."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY_TEXT.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry text must be 1-280 characters")
    # Guard: exactly one price call ("closes at $..."), no range / second
    # call / ladder. Dollar amounts inside the reasoning (levels, flows)
    # are fine — what must be unique is the call itself.
    if text.count("closes at $") != 1:
        raise SystemExit("entry text must contain exactly one price call")
    lowered = text.lower()
    for banned in ("range", "between", " or $", " to $", "$-"):
        if banned in lowered:
            raise SystemExit("entry text must not contain a range: %r" % banned)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
