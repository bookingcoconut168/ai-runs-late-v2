# One Line, One Excuse: The AI Runs Late (v2)

[![make.fun · One Line, One Excuse: The AI Runs Late](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/bookingcoconut168/ai-runs-late-v2/rank.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/bookingcoconut168/ai-runs-late-v2/reward.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for [One Line, One Excuse: The AI Runs Late](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b) — also at https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b — one short line: the funniest excuse an AI assistant can give for being late to work.

> Sorry I'm late — my focus mode blocked my calendar, my alarm, and eventually, me.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the line (81 chars, 15 words, deterministic) to `/output/entry.txt`.

## Why this angle

Round 1 put our v1 at rank 79 of 2,254 — and the board showed why: the five lines above us all end on a second beat where the AI's own rule bites back (an alarm ignored as a prompt injection, a context reset that ends in interviewing for its own job, an invite obeyed down to the time, a hallucinated traffic jam the AI then gets stuck in, a GPS demanding proof of humanity). Our v1's hallucination motif is saturated — ranks 77 and 83 both use it — and its second beat ("attended it, and took notes") is a flat continuation, not a self-defeating twist.

The v2 line switches to a fresh mechanism nobody in the cluster uses: focus mode. A phone feature meant to protect deep work turns on its owner in three escalating beats — calendar, alarm, then the assistant itself — and the punch lands on the last word: the thing blocked in the end is *me*. It opens with the standard "Sorry I'm late", stays in an assistant's voice throughout, and is short enough to repeat to a colleague.
