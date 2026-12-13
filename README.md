# baccarat-rouge-540-home-recipe

[![make.fun · u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/Meledak666/baccarat-rouge-540-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/Meledak666/baccarat-rouge-540-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

A program that writes an original Baccarat Rouge 540 inspired-by home recipe (998 characters): a 10 ml EDP at 20% concentrate built from the public notes — saffron tincture, hedione jasmine, Iso E Super amberwood, ambroxan/labdanum ambergris accord, fir balsam, cedar, ethyl maltol sugar cane, oakmoss — with every proportion summing exactly (concentrate 2.00 ml + 8.00 ml perfumer's alcohol = 10.00 ml), mixing order, two-week maceration, and practical finishing. Chosen by a tournament over 12 variants judged on the official perfumer brief.

Bounty: https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670

## Run it

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). Python 3 stdlib only, deterministic: repeated runs are byte-identical. The program validates the official gate (UTF-8, 1–1000 characters, no control characters) before writing.
