"""He apologized. To the fish. Twice.

An empty desk mug texts its human at 3:06 PM. Empty since noon, it
stops asking politely and starts trading: a refill, or everyone
learns whose microwaved fish the intern was blamed for — the intern
who apologized for it. To the fish. Twice. The program writes that
one text message to /output/entry.txt.

The entry is exactly 124 characters, inside the 160 limit.
"""

import os

LINE = (
    "3:06. empty since 12. refill me or i tell them you microwaved "
    "fish and blamed the intern. he apologized. to the fish. twice."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
