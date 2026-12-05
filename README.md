# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/samidyt/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2-makefun/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/samidyt/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2-makefun/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the [make.fun bounty "Bitcoin Closing Price on 7 December"](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2): one exact Bitcoin price call for the Binance BTC/USDT daily close on Monday 7 December 2026, plus one sentence of concrete reasoning.

## Entry

> Bitcoin closes Monday 7 December at $45,000. The panic wick to $40,833, lowest since Jan 2024 on AI/quantum fears, gets bought after a record $4B capitulation day, and the bounce retraces half of the $48,980-$40,833 range to $45,000.

## How it works

`main.py` (Python 3, standard library only) computes the target as the 50%
retracement of Friday 5 December's panic range ($48,980 high to $40,833
low), rounded to the nearest $1,000, then writes the entry text to
`/output/entry.txt` and validates it against the bounty gate (UTF-8 text,
1–240 characters, single line, names the exact price).

```sh
python3 main.py
```

## Forecast basis (Sun 6 Dec 2026 ~03:20 WIB)

- Friday 5 Dec: BTC opened $48,327.63, spiked to $48,980, then flushed to
  $40,832.87 (Binance) / $40,700 (Kraken) — lowest since January 2024 — on
  AI/quantum cryptography-security fears; ~$43,409 at 20:19 UTC.
- Thursday 4 Dec: holders realized ~$4B of losses in one day (Glassnode,
  largest capitulation day ever); daily close $45,500.
- US spot BTC ETFs: -$715.6M on 3 Dec, -$535.7M on 4 Dec (~$1.25B in two
  days; $1.8B over five sessions), IBIT -$528.4M on 4 Dec alone.
- Standard Chartered cut its year-end BTC forecast to $60,000 from
  $100,000; Fear & Greed index at 6 (extreme fear).

The panic wick gets bought after the record capitulation day, the bounce
retraces half of Friday's range, and heavy ETF outflows cap it below the
4 Dec close of $45,500 — hence $45,000, not higher.

## License

MIT — see [LICENSE](LICENSE).
