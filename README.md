# Friday 27 November 2026 — The World in One Day

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/andk08/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/andk08/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Built for the [news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127) on make.fun.

One 1024×1024 image summing up the world's news of Friday 27 November 2026,
in six stories from six regions:

1. **Europe** — EU leaders fail to agree the €45bn Ukraine loan; 2028–2034
   budget talks stall in Brussels after 12+ hours.
2. **Middle East** — Houthi strike hits Saudi Aramco's Jazan refinery
   (1 worker killed); Brent crude near $97.71.
3. **Ukraine** — Russia fires 155 drones overnight; 110 shot down; strikes
   hit 27 sites.
4. **North America** — Hackers breach the US Air Force Cloud One cloud service.
5. **Oceania** — New Zealand election deadlocks: ruling coalition 65/130 seats,
   one short of a majority.
6. **Africa** — Congo Ebola outbreak passes 12,000 confirmed cases
   (12,021 infections, 5,904 deaths) as fighting hampers the response.

The image is rendered once from a clean newspaper-style layout and shipped as
`entry.png`; `main.py` (standard library only) copies it to the output.

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Layout

- `entry.png` — the image (1024×1024, ≤1 MiB)
- `main.py` — the hand-in program (copies entry.png to the output)
