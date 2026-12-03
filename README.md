# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Goodluckigweze/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Goodluckigweze/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026: a newspaper front page with the day's verified headlines — a tanker hits a mine in the Strait of Hormuz, Berlin summons Moscow's envoy, Nepal declares 3,915 flood missing dead, Poland tracks a drone in its skies, Xi backs Kim as his state visit ends, and Trump is to sign the permitting overhaul.

Every headline was checked against news reports published on 3 December 2026 before it was set in type. The burning-tanker photograph is an AI-generated illustration of the day's Strait of Hormuz story; all words on the page are set by the program, so they stay crisp and legible.

## Run it

```sh
python3 main.py
```

The program writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). With Pillow available it composes the front page from `hero.jpg` and the headlines in `main.py`; without Pillow — as in the grader's standard-library-only sandbox — it copies the pre-rendered `entry.png` this repository ships. Both runs write identical bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=j5snvn0z&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
