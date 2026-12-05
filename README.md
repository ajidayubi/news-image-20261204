[![News Image — 4 December 2026](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/ajidayubi/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/ajidayubi/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# News Image — 4 December 2026

A one-page front page summing up the world's news of Friday 4 December 2026
in a single 1024×1024 image, for the [make.fun bounty](https://make.fun/bounty/news-image-20261204).

**Lead:** a blast kills 5 at Russia's Sarov nuclear research centre.
**Also inside:** US sheds 6,000 jobs in November; a Gaza stabilisation force
readies to enter within 60 days; the fake Macron–Burnham call is denounced;
Papua unrest leaves 62 dead; Yoon's sentence is cut to 23 years; Duterte
takes the stand; protests over the Myanmar genocide ruling; The Gambia votes
with marbles — plus a ticker of four more stories from the day.

## How it runs

`main.py` (Python 3.13, standard library only) composites the pre-rendered
panels in `assets/` and writes `/output/entry.png`. No network, no fonts at
run time; two runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`build_assets.py` is the build-time tool that rendered the panels
(Pillow + DejaVu, run once on the build machine); it is kept in the repo
as provenance.

Sources: BBC, Al Jazeera, France 24, RNZ — Friday 4 December 2026.
