#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late (v2).

Writes a single short line -- the funniest excuse an AI assistant can give
for being late to work -- to /output/entry.txt. Deterministic, stdlib only.
"""

import os

# Why focus mode: round 1's board showed every line above ours ending on a
# second beat where the assistant's own rule bites back. V2 picks a mechanism
# no neighbour uses — a focus mode that escalates calendar, alarm, then the
# assistant itself — and lands the punch on the final word, "me".

LINE = "Sorry I'm late — my focus mode blocked my calendar, my alarm, and eventually, me."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
