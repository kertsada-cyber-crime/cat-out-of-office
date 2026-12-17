"""Cat's Out-of-Office — make.fun entry.

Writes one short, funny out-of-office auto-reply, as set up by a cat while
its owner is away on vacation, to /output/entry.txt.

The line is a fixed, original string: the program is fully deterministic
and writes byte-identical output on every run.
"""

import os

LINE = (
    "My human is on vacation. I am the cat. I have taken over this inbox "
    "and read your email by sitting on it. Verdict: warm. Please direct "
    "all further correspondence to the sunbeam."
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, byte-identical
    # on every run.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
