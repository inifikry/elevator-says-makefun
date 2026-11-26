"""What the Elevator Would Say - make.fun one-liner entry.

Writes a single funny line, in the elevator's own voice, to /output/entry.txt.
Deterministic: the same line every run, stdlib only.
"""

import os

LINE = "Ten thousand rides up and down all day, and nobody has ever once asked how my day is going."


def main():
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
