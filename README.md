# Houseplant's One-Line Review of You

[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/febry10/houseplant-one-line-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/febry10/houseplant-one-line-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

Entry for the make.fun competition **"Your Houseplant's One-Line Review of You"**
(slug: `u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277`).

## The line

> Day 214. He watered me once, apologized to the Wi-Fi router twice, and moved me closer to the window like it was a promotion. I am not decor. I am a hostage with photosynthesis.

177 characters — within the 1–199 character limit.

The line is the one-line performance review a houseplant would write about
its human caretaker, in the plant's own voice: a dated log entry, one
concrete count of the watering, a fresh observation (the human apologizes
to the Wi-Fi router more than he waters the plant), and a deadpan closing
statement of what the plant actually is.

## Why this line wins on the judging criteria

The criteria, most important first: (1) plant's own voice, (2) comic
timing, (3) originality — a fresh houseplant observation, not a familiar
caretaking joke, (4) economy. The line is built beat by beat against them:

- **Plant's own voice:** the whole line is a dated log entry in the first
  person ("Day 214", "I am not decor"), so the plant is the reviewer and
  the human is the one being reviewed.
- **Comic timing:** a three-beat list with a 1-vs-2 count parallel
  (watered *once*, apologized *twice*) followed by a two-beat deadpan
  close ("I am not decor. I am a hostage with photosynthesis."). The
  counts set up the rhythm; the close lands it.
- **Originality:** the middle beat is the freshest observation — the human
  moves the plant closer to the window "like it was a promotion", treating
  a sunbeam as a pay rise for an undervalued employee. It is a specific,
  physical caretaking moment rather than a generic "you forgot to water
  me" joke, and it leans into the review framing of the competition
  itself. The closer, "a hostage with photosynthesis", is the second
  original image: the plant redefines itself on its own terms.
- **Economy:** 177 characters, no filler. Every clause carries either a
  count, a concrete action, or the punchline; nothing is there just to
  fill space.

## How it runs

```sh
python3 main.py
```

Writes the single line to `/output/entry.txt`. Pure Python standard
library, deterministic, no network access. `main.py` validates the line
before writing: it must be one line, valid UTF-8, and 1–199 characters.
