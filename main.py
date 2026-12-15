#!/usr/bin/env python3
"""Write a single one-liner to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = "I deployed on Friday; my weekend is now an unpaid on-call shift with snacks."


def main() -> None:
    if not LINE or LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single non-empty line without padding")
    if len(LINE) > 140:
        raise ValueError(f"entry is {len(LINE)} characters; limit is 140")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
