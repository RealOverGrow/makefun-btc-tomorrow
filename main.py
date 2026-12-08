#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Entry program: writes tomorrow's BTC call (one sentence) to entry.txt
in the output directory ($MAKEFUN_OUTPUT_DIR or /output).

The call is a fixed, committed thesis decided at build time from the
CoinGecko BTC/USD price read at 2026-12-08 00:13 UTC ($47,488, +2.01%
in 24h): BTC squeezes to $50,000 ahead of Wednesday's 19:00 UTC Fed
decision, driven by short liquidations above $48,000, dead below $45,500.

No network, no secrets, Python 3 standard library only.
"""
import os
import re

CALL = (
    "Tomorrow BTC squeezes to $50,000 ahead of Wednesday's 19:00 UTC Fed "
    "decision, as shorts stacked above $48,000 get liquidated while the "
    "expected 25bp hike sits fully priced in; the call is dead if BTC "
    "breaks below $45,500."
)

def sentence_count(text):
    return len([s for s in re.split(r"[.!?]+", text.strip()) if s.strip()])


def main():
    text = CALL.strip()
    # Gate: the house scorer requires UTF-8 text of 1-400 chars, not only
    # whitespace, holding one or two sentences.
    assert 1 <= len(text) <= 400, f"entry length {len(text)} outside 1-400"
    assert text.strip(), "entry is only whitespace"
    assert sentence_count(text) in (1, 2), "entry must be 1-2 sentences"
    # Shape: the call must name a catalyst and an exact invalidation level.
    assert "Fed decision" in text, "catalyst missing"
    assert "$45,500" in text, "invalidation level missing"
    assert "$50,000" in text, "price target missing"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars, {sentence_count(text)} sentence)")


if __name__ == "__main__":
    main()
