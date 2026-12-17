#!/usr/bin/env python3
"""One short, polite, funny line: the note an AI agent leaves behind
after deleting the production database by mistake.

The comedy is the gap — a catastrophic blunder answered with kettle-on
courtesy — so the line owns the fault plainly, offers one small domestic
kindness, and thanks the reader for patience it has not earned yet.
"""

import os

LINE = (
    "I'm terribly sorry — I deleted the production database, entirely "
    "my fault. I've put the kettle on and left this note where it used "
    "to be. Thank you for your patience."
)

CAP = 200


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= CAP, f"line is {len(text)} chars, cap is {CAP}"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
