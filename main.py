#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun
u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.

Writes one line, at most 160 characters: a single-sentence roast of
overhyped AI agents, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: the "fully autonomous" agent that cannot do anything without
# asking permission first — fourteen times, spelled out so the count reads
# aloud like a complaint rather than a statistic — and then charges the
# human for the privilege of babysitting it. The joke turns the hype
# inside out: the agent is not replacing the human, it is employing one,
# at the human's own expense. One sentence, no setup, no second line to
# pay off, and no named company or person in the firing line.
LINE = (
    "The 'fully autonomous' agent asked me for permission fourteen times, "
    "then billed me for the privilege of supervising it."
)


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"error: line is {len(LINE)} characters, must be 1-160",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    # The brief demands one sentence: exactly one terminal period, at the
    # end, and no other sentence terminator that would split the roast.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("error: line must be exactly one sentence", file=sys.stderr)
        return 1
    if any(c in LINE for c in "?!;"):
        print("error: line must not carry a second sentence's punctuation",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
