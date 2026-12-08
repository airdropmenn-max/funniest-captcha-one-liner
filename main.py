#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner -- make.fun bounty entry.

Writes one line, spoken by a CAPTCHA challenge to the human proving
they are not a robot, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The joke: the test is inverted. A robot would pass on the first try,
so the only convincing proof of humanity is to fail the way only a
human can. The machine is polite, suspicious, and faintly smug about
having met enough robots to know the difference.

Standard library only -- the grader's container has no third-party
packages.
"""

import os

LINE = (
    "To prove you're human, fail this test the way only a human can "
    "\u2014 every robot I've met passes on the first try."
)


def main() -> None:
    # Self-check against the sealed gate: the file must hold UTF-8 text
    # of 1 to 200 characters. Fail loudly here rather than silently
    # shipping an entry the gate would refuse.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("LINE is %d characters; the gate needs 1-200." % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must be a single line.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one line: no trailing newline, so the file holds a single
    # line of 1-200 characters and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
