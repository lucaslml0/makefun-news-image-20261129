# makefun-news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/lucaslml0/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/lucaslml0/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page drawn entirely with code that sums up the world's news of Sunday 29 November 2026 in one image: Spain votes in a snap general election, Taiwan's local elections and nuclear referendum, Iran's claim of two more tankers hit by mines near Hormuz, airstrikes in Myanmar, a school blast in Afghanistan, a deadly drone attack in Kuwait, and funerals for MSF staff in Gaza — plus a ticker of the day's other stories. Every headline and figure was checked against the reporting of the day (Reuters, AP, BBC, AFP, Taiwan's Central Election Commission, Adobe Analytics). `draw_entry.py` (Python + Pillow) generates `entry.png`; `main.ts` copies it to the output directory.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png` (1024×1024 PNG).

<sub>Entered on [make.fun](https://make.fun/?ref=w8dfntsk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
