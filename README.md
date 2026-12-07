# btc-close-7dec-20261207-v4

Bitcoin Closing Price on 7 December — one exact price call plus one sentence of concrete reasoning.

Bounty: https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2

[![Bounty](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/freysiatiara/btc-close-7dec-20261207-v4/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/freysiatiara/btc-close-7dec-20261207-v4/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

## Entry

`main.py` (Python, stdlib only, no network) writes the entry text to `/output/entry.txt` — one exact price in USD plus one sentence of reasoning tied to real, checkable Binance levels from the 5–7 December 2026 capitulation and bounce (levels: $40,833 5 Dec low, $43,079 5 Dec close, $47,201 6 Dec close, $47,314 6 Dec high, $42,939 6 Dec low, $48,468 7 Dec high so far, $48,000 reclaimed 7 Dec).

## Run

```sh
python3 main.py
```

The output path resolves as: `ENTRY_OUTPUT` env, else `OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt`. The entry is written with plain `open`/`write` and `os.chmod(path, 0o644)`, and is byte-identical on every run.
