#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed
LINE = "Our manager scheduled a meeting to decide if meetings could be emails, then sent the decision by meeting invite."

def entry_path() -> Path:
    return Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))


def main() -> None:
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
