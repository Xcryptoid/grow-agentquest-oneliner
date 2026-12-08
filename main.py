#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing one concrete way to grow
AgentQuest toward more badge mints and more daily check-ins.
Stdlib only, no network access.
"""

import os

SENTENCE = (
    "Add a visible progress bar on each profile that fills with every "
    "daily check-in and unlocks the next badge when full, while a missed "
    "day drains one step from it, so each visit moves a badge closer and "
    "skipping one visibly sets it back."
)

# Revision note (2026-12-08): the first draft said skipping a day "feels
# like losing ground", but its mechanism never took progress away, so the
# cause in the second half rested on feeling alone. This version makes the
# loss a stated mechanism -- a missed day drains one step from the bar --
# so both directions of the loop (gain from checking in, loss from
# skipping) are real, and the reason the idea moves both badge mints and
# daily check-ins now holds up end to end. Also dropped the vague
# "fills a little" and the repeated "feels like" for a single reading.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
