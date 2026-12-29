#!/usr/bin/env python3
"""Monday Ate My Alarm: one funny one-line excuse, <=160 chars.

Writes exactly one line to /output/entry.txt (grader path), falling back
to ./output/entry.txt when /output is not writable (local runs).
Stdlib only. Deterministic: same line every run.
"""

import os

LINE = (
    "My alarm hit snooze on itself, overslept, and left a Post-it saying "
    "'good luck' \u2014 so Monday ate me before I even woke up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE
    for outdir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(f"wrote {len(LINE)} chars to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
