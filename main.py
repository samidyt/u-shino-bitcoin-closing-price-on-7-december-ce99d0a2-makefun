#!/usr/bin/env python3
"""Bitcoin closing price on 7 December 2026 — make.fun bounty entry.

Writes the exact entry text to /output/entry.txt.

Forecast: BTC closes Monday 7 December 2026 at $45,000 (Binance BTC/USDT
daily close). The target is the 50% retracement of Friday 5 Dec's panic
range ($48,980 high -> $40,833 low), rounded to the nearest $1,000.

Basis (checked Sun 6 Dec 2026 ~03:20 WIB, sources: Finnhub/Binance data,
Reuters, The Block, TFTC/Farside ETF tracker, Glassnode via CryptoWeek):
- Fri 5 Dec: BTC opened $48,327.63, spiked to $48,980, then flushed to
  $40,832.87 (Binance) / $40,700 (Kraken) — lowest since Jan 2024 — on
  AI/quantum cryptography-security fears; ~$43,409 at 20:19 UTC.
- Thu 4 Dec: record ~$4B of holder losses realized in one day (Glassnode,
  largest capitulation day ever); daily close $45,500.
- US spot BTC ETFs: -$715.6M on 3 Dec, -$535.7M on 4 Dec (~$1.25B in two
  days; $1.8B over five sessions), IBIT -$528.4M on 4 Dec alone.
- Standard Chartered cut its year-end BTC forecast to $60,000 from
  $100,000; Fear & Greed index at 6 (extreme fear).

The panic wick gets bought after the record capitulation day, the bounce
retraces half of Friday's range, and heavy ETF outflows cap it below the
4 Dec close of $45,500 — hence $45,000, not higher.
"""

import os

# Friday 5 Dec 2026 Binance BTC/USDT daily range (USD).
FRIDAY_HIGH = 48980
FRIDAY_LOW = 40833

# 50% retracement of the panic range, rounded to the nearest $1,000.
retrace_50 = FRIDAY_LOW + 0.5 * (FRIDAY_HIGH - FRIDAY_LOW)
TARGET = int(round(retrace_50 / 1000.0) * 1000)
# Fail loudly if the inputs ever stop implying this call.
assert TARGET == 45000, f"retracement math gives ${TARGET:,}, expected $45,000"

ENTRY = (
    "Bitcoin closes Monday 7 December at ${target:,}. "
    "The panic wick to $40,833, lowest since Jan 2024 on AI/quantum fears, "
    "gets bought after a record $4B capitulation day, and the bounce "
    "retraces half of the $48,980-$40,833 range to ${target:,}."
).format(target=TARGET)


def main() -> None:
    text = ENTRY
    encoded = text.encode("utf-8")
    price_str = f"${TARGET:,}"
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    assert text.strip(), "entry must not be only whitespace"
    assert price_str in text, f"entry must name the exact price {price_str}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    assert "\n" not in text, "entry must be a single line"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(encoded)

    # Read-back check: what was written is exactly the entry, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == encoded, "read-back mismatch"
    assert len(written) == len(text), "byte/char length mismatch"

    print(f"wrote {out_path}: {len(text)} chars, {len(written)} bytes")
    print(text)


if __name__ == "__main__":
    main()
