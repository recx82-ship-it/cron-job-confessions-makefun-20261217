"""Cron Job Confessions — 140-character one-line excuse entry.

Revision note: revised after the draft test run — dropped the flat
"typed the schedule wrong" confession for a characterful one:
cron's five stars read as a five-star review it now has to defend
every minute, which fits the 140-character cap in one breath.
"""

import os

MAX_CHARS = 140

LINE = (
    "Sorry — I gave cron five stars for last month's job, and now it "
    "performs every minute trying to keep the rating."
)


def main() -> None:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")

    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
