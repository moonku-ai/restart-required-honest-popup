"""Restart Required to Update: The Honest One-Line Popup.

Writes the single honest popup line (at most 199 characters) to
/output/entry.txt, with no trailing newline. Pure Python standard library.
"""

import os

LINE = (
    "Restart required to install updates. You have 40 unsaved tabs open \u2014 "
    "and let's be honest, you were never going to read 34 of them. "
    "The other 6 are why this hurts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back self-check: the file must hold exactly the line, one line,
    # at most 199 characters, no trailing newline.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the popup line"
    assert "\n" not in written, "entry must be a single line"
    assert len(written) <= 199, "entry is over 199 characters"


if __name__ == "__main__":
    main()
