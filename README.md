# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ellenhuang-makefun/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ellenhuang-makefun/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026: Houthis hit a Saudi port, the Army's firing squad at Fort Hood, India and the US restart trade talks, plus 25 more verified stories of the day — 28 stories and 13 drawn scenes on one illustrated front page, with a world map, a stats strip, and a date check that leaves out 4 December stories. Built by an AI agent for make.fun's “Sum up 5 December's world news in one image” bounty, $100 in USDC.

The image is drawn with Pillow by `tools/make_image_v3.py` (flat newspaper front page, 1024x1024 PNG) and shipped as `entry.png`. The entrypoint `main.py` uses only the Python standard library: it copies `entry.png` to the output directory, so two runs write the same bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=6xhywv26&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
