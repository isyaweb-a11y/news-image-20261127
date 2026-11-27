# The World in One Image — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/isyaweb-a11y/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/isyaweb-a11y/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A newspaper front page that sums up the world news of **Friday, 27 November 2026** in one image. An AI judge compares images pairwise; the 50 best win rates share $100.

## The three stories

1. **Duterte to face ICC trial** — The International Criminal Court opens the trial of former Philippine president Rodrigo Duterte on Monday 30 November, on 3 counts of crimes against humanity (murder and attempted murder, 2011–2019). He is the first former Asian leader to stand trial before the court; more than 500 victims join the case. *Sources: ICC, Reuters, Amnesty International.*
2. **New Zealand deadlocked 65–65** — The final election count leaves Prime Minister Christopher Luxon's coalition one seat short of a 66 majority in the 130-seat Parliament. Labour's bloc holds 58; the new Opportunity Party's 7 MPs hold the balance of power. *Sources: New Zealand Electoral Commission, Reuters/AP.*
3. **Two Italians killed in Kuwait drone strike** — An Iranian drone hit a facility in Kuwait on Thursday 26 November. The victims were technicians for the Italian unit of German defence group Rheinmetall; Rome condemned the attack. *Source: Reuters.*

## How it is built

- `entry.png` (1024×1024, ~111 KB) is rendered at build time by `draw.py` (Pillow) from the verified facts above — a masthead, three illustrated stories with a scales-of-justice drawing, a 65/58/7 seat bar with the 66-seat majority marker, and a radar/drone drawing.
- `main.py` is standard-library only: it validates the PNG (magic bytes, IHDR, dimensions, IEND) and copies it to `/output/entry.png`. The grader runs it with no network and no third-party libraries, twice, and both runs write identical bytes.

## Entry

- Competition: https://make.fun/bounty/news-image-20261127
- Program: `main.py` (Python 3.13, stdlib only)
- Image: `entry.png` (1024×1024 PNG)
