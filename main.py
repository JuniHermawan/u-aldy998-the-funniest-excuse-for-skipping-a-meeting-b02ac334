"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic, stdlib only, no network / random / clock.
"""

import os

LINE = "I joined, saw 47 people on the call, and quietly decided the meeting had enough witnesses."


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
