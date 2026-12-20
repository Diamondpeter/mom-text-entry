#!/usr/bin/env python3
"""Mom Just Learned to Text: write one first-text one-liner.

The joke stacks three first-text tells in one breath: shouting in
all caps because the keyboard is stuck that way, not realising the
reply landed in the whole family group chat, and spoiling a secret
to exactly the people it was meant to surprise.
"""

import os

# Final line, tightened so the spoiler lands last and hardest.
LINE = (
    "WHY IS EVERYONE IN MY TEXT?? Anyway David, we ALL saw the ring "
    "photo. Sarah, act surprised Sunday. Love Mom"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
