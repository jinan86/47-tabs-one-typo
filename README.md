[![make.fun](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/jinan86/47-tabs-one-typo/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/jinan86/47-tabs-one-typo/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

# 47 Tabs, One Typo — §449

> "I opened 47 tabs to fix one typo because tab 6 claimed the typo was load-bearing and I needed 41 more tabs to confirm the sentence wouldn't collapse without it."

## How it works

`main.py` (Python 3, standard library only, no network) writes the line above — exactly, with no trailing newline — to `/output/entry.txt`, creating `/output` if needed. It validates the line first (1–200 characters, valid UTF-8, not only whitespace) and re-validates the file after writing.

## Run

```bash
python3 main.py
```

Then check `/output/entry.txt`.
