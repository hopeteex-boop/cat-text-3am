"""The Funniest One-Line Text From Your Cat at 3 A.M. entry.

Writes exactly one line (97 characters) to /output/entry.txt.
"""

import os

LINE = (
    "i unlocked your phone with your sleeping face. "
    "my vet appointment is cancelled. go back to sleep."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
