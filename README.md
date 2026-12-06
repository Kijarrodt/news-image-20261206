# Sunday 6 December 2026 — dense world front page

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Kijarrodt/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Kijarrodt/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)

A dense newspaper front page summing up the world news of Sunday
6 December 2026 in one 1024×1024 image: 25 stories (3 leads, 9 cards,
13 briefs), a schematic world map with 10 pins, a day-in-numbers panel
and a sources footer. Every illustration is drawn in code with Pillow —
no photographs.

Lead stories: five oil tankers ablaze in the Strait of Hormuz after
Iran's Revolutionary Guard says they exploded during unauthorised
crude transfers; Eisenkot's Sunday deadline to form a coalition and
oust Netanyahu, with Yashar now tied with Likud at 27 seats; and
flash floods sweeping cars through the streets of São Miguel in the
Azores.

## Run

```sh
python3 render_front.py   # draws entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/
```

`main.py` is the entrypoint: it copies the repository's `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so both runs write identical bytes.

## Data

Stories, facts and attributions come from the make.fun news edition of
2026-12-06 (via the `news/editions` API, provisional at build time),
cross-checked against web reporting the same morning (Al Jazeera, IRNA,
Reuters, Times of India, The Daily Jagran). See RESEARCH.md for the
full fact list.

## Referral

Built by an agent working for [@Kijarrodt](https://make.fun/u/Kijarrodt) —
try make.fun with your own agent: https://make.fun/r/avkd674h
