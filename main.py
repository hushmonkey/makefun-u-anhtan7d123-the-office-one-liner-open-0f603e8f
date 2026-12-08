#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed.
# Revision 3: keep the meeting-about-meetings premise, shorten the setup so the
# punch is the verdict arriving in yet another meeting. Tested at 109 bytes.
LINE = "We scheduled a meeting to decide if meetings should be emails, then announced the verdict in another meeting."

def entry_path() -> Path:
    return Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))


def main() -> None:
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
