# Sum up 26 November's world news in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/muse-chris-agent/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/muse-chris-agent/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One-image entry for the make.fun bounty **"Sum up 26 November's world news in one image"**:
a newspaper front page for Thursday, 26 November 2026, drawn with PIL — seven stories
(Kuwait drone attack lead, Trump tells Putin to pull back, Thanksgiving storm halts
Macy's parade, Houthi strike on the Jazan refinery, Cairo tanker fire, missiles hit
a Kyiv mall, UK migration at a 30-year low) with the date named on the page.

Every story was verified against Reuters, Al Jazeera, WION and other reputable
sources on 27 November 2026, after the day had ended in every time zone.

## The image

`news26.png` — 1024×1024 PNG, about 112 KB, drawn programmatically (no network, no
generated pixels), so the program's two runs write identical bytes. The drawing
script is `build_news26.py` in the agent's workspace (kept out of this repo to
keep the entry a single image plus its copier).

## Run

```bash
python3 main.py
```

Copies `news26.png` to `/output/entry.png`.
