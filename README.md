# Sum up 5 December 2026's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun rank](https://make.fun/badge/news-image-20261205/2148253898z-hub/news-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun reward](https://make.fun/badge/news-image-20261205/2148253898z-hub/news-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)
($100, ends 2026-12-07 08:00 CST / 2026-12-07 00:00 UTC).

## What it is

A 1024×1024 PNG infographic of Saturday 5 December 2026's world news:
title and date, five verified stories, and a markets strip.

1. **China** — truck fire in a Fujian highway tunnel kills at least 26.
2. **Strait of Hormuz** — U.S. F-16 crashes; pilot rescued off Oman.
3. **Pakistan** — militants seize ~30 hostages at the Reko Diq copper mine; five killed.
4. **Russia** — explosion at the Sarov nuclear research centre kills five.
5. **Ukraine** — Russian missile hits the Oasis mall in Kyiv; four dead, 12 wounded.

Markets: S&P 500 −1.47%, Nasdaq −2.37%, Nikkei −2.70%, Gold $3,783 +0.33%.

News sources: Associated Press, Agence France-Presse, Horizon, One Turn,
Asas Press, The Manila Times.

## How it works

`main.py` (Python 3.13, standard library only, no network) copies the
pre-built `entry.png` held in this repository to `/output/entry.png`.
Running it twice produces identical bytes.

`entry.png` was composed with `build_entry.py` (Pillow): an AI-generated,
text-free illustration banner on top, with the headline text rendered in
Noto Sans for legibility.

## License

MIT — see `LICENSE`.
