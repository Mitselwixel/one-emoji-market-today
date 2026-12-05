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

    # Second pass: verify the written file is exactly one grapheme.
    # U+1F4C9 encodes to 4 UTF-8 bytes and nothing else may be present:
    # no trailing newline, no BOM, no extra whitespace.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == EMOJI.encode("utf-8"), f"unexpected bytes: {raw!r}"
    assert len(raw) == 4, f"expected 4 bytes, got {len(raw)}"
    assert not raw.endswith(b"\n"), "trailing newline found"
    assert raw.decode("utf-8") == EMOJI, "decoded content is not the emoji"

    os.chmod(path, 0o644)
    print(EMOJI)


if __name__ == "__main__":
    main()
