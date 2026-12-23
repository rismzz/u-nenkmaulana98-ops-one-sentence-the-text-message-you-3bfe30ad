#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

program/v1 gate: UTF-8 text of 1 to 240 characters, one sentence,
written to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only.
The unsent text: a last call let go to voicemail, and the ordinary
question — have you eaten yet — that can never be heard again.
"""

import os

LINE = (
    "Mom, I'm sorry I let your last call go to voicemail because "
    "I was 'busy' — I would give anything to hear you ask if I'd "
    "eaten yet one more time."
)

assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars"
assert "\n" not in LINE and LINE.endswith(".")
assert LINE.count(".") == 1, "must be exactly one sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
