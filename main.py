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


def validate_line(line: str) -> str:
    """Validate the entry line and return it unchanged.

    The line must be a single non-blank line of 1-MAX_CHARS characters.
    Raises ValueError on any violation; the returned value is always the
    exact input string, byte for byte.
    """
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, must be 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def resolve_output_path() -> str:
    """Return the path of the entry file, creating its directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(line: str) -> str:
    """Write the validated line with no trailing newline; return the path."""
    path = resolve_output_path()
    # No trailing newline: the file is exactly the line, byte-identical
    # on every run.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main() -> None:
    line = validate_line(LINE)
    write_entry(line)


if __name__ == "__main__":
    main()
