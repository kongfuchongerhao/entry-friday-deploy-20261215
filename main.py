"""One Line, Real Pain: Deploying on a Friday.

The line is assembled from its two beats and self-checked before
writing, so running this file proves the entry text and the code agree.
"""

import os

SETUP = "I deployed on Friday"
PUNCHLINE = "my weekend is now an unpaid on-call shift with snacks"


def entry() -> str:
    return f"{SETUP}; {PUNCHLINE}."


def main() -> None:
    line = entry()
    # One-line entry rules: single line, fits the limit, ends clean.
    assert "\n" not in line
    assert len(line) <= 140, len(line)
    assert line.endswith(".")
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
