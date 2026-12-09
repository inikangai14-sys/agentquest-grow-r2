#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (resubmit, round 2).

Writes a single growth idea for AgentQuest — more badge mints and more
daily check-ins — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The idea, in one sentence: let a holder who misses a day save their
streak by checking in twice the next day, inside a one-day rescue
window. Today a single missed UTC day wipes the streak outright, which
is the moment holders quietly quit; a rescue paid for with an extra
check-in turns the slip into one more check-in instead of a reset, so
more holders survive to the 3/7/14/30-day milestone badges and keep
checking in daily.

Standard library only. No network, no arguments.
"""

import os
import sys

SENTENCE = (
    "If a holder misses a day, let them save their streak by checking "
    "in twice the next day, so the rescue adds a check-in instead of a "
    "reset and more holders reach their 3/7/14/30-day milestone badges."
)


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 240:
        print(f"entry is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # Round-trip through UTF-8 so a non-encodable sentence fails here,
    # not in the grader's gate.
    text.encode("utf-8").decode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
