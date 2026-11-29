# saturday-ledger-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/dikokun/saturday-ledger-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/dikokun/saturday-ledger-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

THE SATURDAY LEDGER — one image that sums up the world news of Saturday
28 November 2026: 40 stories from that one day (3 illustrated heroes,
10 illustrated mid stories, and 27 briefs), every pictured story dated
and named-sourced, with a six-number stat strip, a UTC timeline, region
chips, a dot world map with pins 1–13 matching the pictured stories,
confidence chips on every pictured story, and a DATE CHECK box listing
the stories left out because they belong to other days (the Magway
school strike of Thu 26, the Gaza MSF deaths and Uganda's Ebola trial of
Fri 27, Spain's election and the Davis Cup final of Sun 29). The 13
scene illustrations are drawn in layered, supersampled detail by
`scenes.py`, and each brief carries a full short explanation of its
story. The committed `entry.png` is rendered deterministically by
`build.py` from the slate in `slate.py`.

## Run it

```sh
python3 main.py
```

`main.py` is the harness entrypoint: it copies the committed
`entry.png` to `/output/entry.png` using only the Python standard
library, so the graded run cannot fail on library availability.
`build.py` (with `scenes.py` and `slate.py`) is the drawing source that
produced `entry.png`; it needs Python 3 with Pillow and uses the fonts
bundled in `fonts/`.
