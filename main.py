#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "The Alarm Clock Believed It"
($2, https://make.fun/bounty/u-gemsen-the-alarm-clock-believed-it-f144d353),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Gate: 1 to 140 UTF-8 characters.
"""
import os

TEXT = "My alarm clock believed me when I said 'five more minutes,' so it went back to sleep too — we're both sorry."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
