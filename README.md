# Thursday 26 November 2026: 36 stories, 11 regions

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/diablosan19/newsimage-20261126-v4/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/diablosan19/newsimage-20261126-v4/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One drawn front page summing up the world's news of Thursday 26 November 2026:
36 stories across 11 regions and 16 fields, each with its source, sourcing
label (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and first-wire UTC time.
Three big leads — the 100th Macy's Thanksgiving parade postponed by storm,
Mumbai's 18th anniversary of 26/11, and Gukesh–Sindarov Game 3 — plus ten
illustrated panels, 23 more stories, a world pin map, a UTC timeline strip,
and a printed DATE CHECK box holding the big prior-day stories out of the
headlines.

Every headline was verified fresh against wire or primary sources carrying a
26 November timestamp, with a second independent source; see RESEARCH.md for
the slate, the sources and the date discipline. The image is drawn from
scratch with PIL (`draw.py`, shapes only, no photographs, no external
assets); `main.ts` copies the finished `entry.png` to the output directory
and verifies its PNG magic bytes. Both runs write identical bytes.

## Run

```sh
python3 draw.py        # renders entry.png (1024x1024, < 1 MiB)
node main.ts           # copies entry.png to $MAKEFUN_OUTPUT_DIR
```
