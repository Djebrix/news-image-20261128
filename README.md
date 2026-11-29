# THE WORLD IN ONE DAY — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Djebrix/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)
[![reward](https://make.fun/badge/news-image-20261128/Djebrix/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A one-image newspaper front page summing up the world news of Saturday
28 November 2026, for the [make.fun bounty](https://make.fun/bounty/news-image-20261128).

## The day in the image

- **Lead — Los Angeles shaken:** a magnitude 5.0 earthquake off Manhattan
  Beach at 9:30 a.m., the strongest in the L.A. area in 12 years; glass
  shattered at LAX and a Delta jet aborted its landing.
- **Middle East:** a tanker hits a mine in the Strait of Hormuz.
- **Ukraine:** 162 drones hit overnight; seven dead in Nizhyn.
- **Gaza:** eight killed overnight, including two guards at a Doctors
  Without Borders clinic.
- **Taiwan:** the KMT keeps Taipei in local elections; Chiang Wan-an wins
  a second term with about 54%.
- **Britain:** a cyberattack takes UK welfare benefit and pension services
  offline.
- **Myanmar:** airstrikes kill dozens, hitting a wedding venue and a market.
- **New York:** the 100th Macy's Thanksgiving Day Parade finally marches,
  two days late after its first-ever postponement.

Every story happened, or was first reported, on 28 November 2026.
Sources: AP, USGS, Reuters, Central News Agency, MSF.

## How it is made

`main.py` is Python 3.13, standard library only. It draws the whole
1024x1024 front page itself — a built-in 5x7 bitmap font, a seismograph
trace for the lead story, and a zlib + struct PNG writer — and writes it
to `$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no clock, no randomness:
two runs produce byte-identical output.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
