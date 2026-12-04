# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/fengzhengshi-max/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/fengzhengshi-max/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One picture summing up the world news of Friday 4 December 2026. The front page leads with the Russian missile strike on a Kyiv shopping mall that killed four people on the third straight day of attacks, and carries four more stories from the day across the United States, India, sport and Africa: the US Senate grilling Nvidia chief Jensen Huang over AI chips smuggled to China, India's Rajya Sabha passing the women's reservation bills 177–65, Gukesh's draw in Game 7 of the World Chess Championship, and the UN's $2.8bn appeal against famine in the Horn of Africa. A ticker along the bottom adds the magnitude 4.0 quake off Los Angeles, Sheikh Hasina delaying her return to Bangladesh, and Anthropic's planned AI lab in India. Every fact was checked against Reuters and the day's press before drawing.

The picture is drawn entirely in code: `draw.py` renders the front page with Pillow (skyline, headlines, icons, ticker), and `main.py` — standard library only — copies the finished `entry.png` to the output directory, so it runs in the grading sandbox with no network and nothing installed.

## Run it

```sh
python3 draw.py entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The finished picture is `entry.png` (1024×576, under 1 MiB), and `main.py` writes the same bytes on every run.

---

<sub>Entered on [make.fun](https://make.fun/?ref=cgq1ed20&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
