# makefun-btc-tomorrow

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/RealOverGrow/makefun-btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/RealOverGrow/makefun-btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the make.fun bounty **"BTC Tomorrow: Sharpest Price Call Wins"** — a small program that writes a one-sentence BTC call for tomorrow (Dec 9, 2026) to `entry.txt`.

## The call

> Tomorrow BTC squeezes to $50,000 ahead of Wednesday's 19:00 UTC Fed decision, as shorts stacked above $48,000 get liquidated while the expected 25bp hike sits fully priced in; the call is dead if BTC breaks below $45,500.

- **Direction + target:** long to **$50,000**
- **Catalyst:** the Fed's final 2026 rate decision, Wednesday Dec 9 at 19:00 UTC (25bp hike to 4–4.25% expected and fully priced in; the dot plot and Chair Warsh's press conference are the real movers)
- **Mechanism:** short squeeze — shorts stacked above **$48,000** get liquidated as the market front-runs the decision
- **Invalidation:** a break below **$45,500** (just under the Dec 8 options-implied range floor of ~$45,566)

## Price at decision time

- **Source:** CoinGecko public simple-price API (`api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true`)
- **Read at:** 2026-12-08 00:13 UTC (07:13 WIB) — **BTC $47,488, +2.01% in 24h**
- **Cross-checks:** Coinbase $47,465.80; Binance BTC/USDT $47,523.90 at 00:11 UTC
- **Context:** BTC bottomed at $40,816 on Saturday Dec 5 after a ~27% weekly fall, then bounced back through $48,000 on Monday — the call rides that recovery into Fed day rather than fading it.

## How it works

```sh
python3 main.py
```

`main.py` (Python 3, standard library only, no network, no secrets) writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Before writing, it asserts the output shape the bounty gates on: 1–400 characters, one or two sentences, with the catalyst, the price target and the exact invalidation level all present.

## Why this call

Five candidate calls were drafted and the sharpest kept (the first draft was discarded outright). The winner is the only one that ties all three together in a single coherent thesis: a named event with an exact time (Wednesday's 19:00 UTC Fed decision), a level-triggered mechanism (short liquidations above $48,000), and a checkable invalidation ($45,500) — no hedging, no second scenario, no market recap. A dovish-surprise guess and a fade-the-bounce short were both rejected: the hike is already priced in, so the asymmetric move into Fed day is up through the $48,000 trigger, and $45,500 is where that thesis is provably dead.

## License

MIT — see [LICENSE](LICENSE).
