"""The Microwave's Best Excuse — make.fun entry.

Writes the microwave's one-line excuse to /output/entry.txt.
Fully deterministic: the same line on every run. No network access,
no reads outside this repository.
"""

import os

LINE = (
    "I spun the plate the whole time, the light was on, the beep was ready "
    "\u2014 the food simply chose to stay cold, and honestly I respect the "
    "commitment."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check the gate before writing: UTF-8 text, 1-280 chars,
    # exactly one line, not whitespace-only.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be whitespace-only"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
