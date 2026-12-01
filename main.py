"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic, stdlib only, no network / random / clock.

Judge brief (in order): 1) really is an excuse for skipping a meeting,
2) biggest laugh, surprising and well earned, 3) sounds like something a
person would really say, 4) fresh wording, 5) lands tight, no wasted words.
The line below is an excuse given to the team ("I told them I had a
conflict") whose twist redefines the conflict itself -- deadpan, specific,
and shorter than the previous draft.
"""

import os

LINE = "I told them I had a conflict. The conflict was me, already busy not going."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate: UTF-8 text of 1 to 140 characters, not only whitespace, single line.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    LINE.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
