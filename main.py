"""Writes the single judged text for this make.fun entry: the two-hour treaty.

127 chars, 23 words (gate 180 chars). Deterministic: every run writes
the same bytes to /output/entry.txt.
"""

import pathlib

LINES = ["Sorry boss — my 6 a.m. alarm went off, I negotiated 'five more minutes,' and somehow signed a two-hour treaty. Coffee's on me."]


def entry_text() -> str:
    return chr(10).join(LINES)


def main() -> None:
    target = pathlib.Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((entry_text() + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
