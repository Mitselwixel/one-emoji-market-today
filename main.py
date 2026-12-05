#!/usr/bin/env python3
"""One Emoji for the Market Today — entry: chart decreasing.

Writes exactly one emoji (U+1F4C9 CHART DECREASING) to /output/entry.txt,
with no trailing newline and nothing else. Deterministic, standard
library only, no network, no model calls.

Why this emoji: on Saturday 5 December 2026 Bitcoin flash-crashed
~17% in a day to ~$42,000 — its lowest since February 2024 — with
~$3.8 billion in crypto liquidations and the total crypto market down
~15% in 24 hours. The whole market today is one red chart pointing
down: no words needed.
"""

import os

EMOJI = "\U0001F4C9"  # 📉 CHART DECREASING


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(path, 0o644)
    print(EMOJI)


if __name__ == "__main__":
    main()
