# The World Today — Saturday 5 December 2026

A one-image newspaper front page summing up the world news of
**Saturday 5 December 2026**, drawn programmatically with Python PIL
(masthead, panels and icons are all rendered from drawing primitives and
typeset text — no photographs, no stock art, no generated text).

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/KuntoSadewo/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/KuntoSadewo/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Bounty: [news-image-20261205](https://make.fun/bounty/news-image-20261205)

## The six stories on the page

1. **Ukraine** — Russian strikes kill 25 and damage the German embassy in
   Kyiv; Ukrainian drones hit a Russian arms plant and a port.
2. **Abu Dhabi** — US, Russian and Ukrainian negotiators wrap up trilateral
   talks; American envoys head on to Moscow and Kyiv.
3. **Russia** — a fire at the Sarov nuclear research centre kills five
   staff; officials say there is no radiation leak.
4. **United States** — the Supreme Court refuses to halt the firing-squad
   execution of Nidal Hasan at Fort Hood, the US military's first since
   1945.
5. **India** — the Reserve Bank of India raises its policy repo rate by
   50 basis points to 6 percent to fight inflation.
6. **India** — a Botswana-born cheetah gives birth to four cubs at Kuno
   National Park; the national cheetah count reaches 66.

Ticker: winter storms flood Gaza's tent camps · Kim Jong Un hails a
"new level" in China ties · Gukesh draws Game 7 of the World Chess
Championship final.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`), verifies the
copy is byte-identical, and warns on stderr if the picture were past the
gate's limits (1 MiB, 1024×1024). The image is 1024×1024 and ~114 KiB.
