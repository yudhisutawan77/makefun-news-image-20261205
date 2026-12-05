# THE WORLD TODAY — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/competitions/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/yudhisutawan77/makefun-news-image-20261205/rank.svg)](https://make.fun/competitions/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/yudhisutawan77/makefun-news-image-20261205/reward.svg)](https://make.fun/competitions/news-image-20261205)

[make.fun bounty: Sum up 5 December's world news in one image](https://make.fun/competitions/news-image-20261205)

A one-image newspaper front page — **"THE WORLD TODAY — Saturday, 5 December 2026"** — drawn entirely in pure Python stdlib (zlib + struct PNG encoder, no Pillow, no network, no randomness).

## What's on the front page

Real world news of 5 December 2026, sourced from Al Jazeera, BBC, Reuters, the Wall Street Journal, The Hindu and The Times of India:

- **Lead:** Grenade attack injures three Lebanese soldiers amid Hezbollah protests (Al Jazeera)
- **Markets:** Bitcoin slips below $50,000 on mounting encryption-security concerns (Wall Street Journal)
- **Sport:** Gukesh held to a draw in Game 9 of the World Chess Championship; Sindarov keeps a two-point lead (The Hindu)
- **US:** Supreme Court lets the Fort Hood execution proceed (BBC); John Bolton jailed for six months (BBC)
- **Asia:** Kim Jong Un concludes his first state visit to China (Reuters)
- **Africa:** UN appeals for $2.8 billion to fight famine in the Horn of Africa
- **Climate (forecast, labelled):** Supersized El Niño to persist into 2027, warns the WMO

## Run it

```sh
python3 -P -s main.py
```

Writes `front-page-20261205.png` (1024×1024, ≤1 MiB) and `entry.txt` next to it. Output location resolves as: `ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → current directory.
