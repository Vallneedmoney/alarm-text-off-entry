"""5 A.M. Alarm Clock Text-Off — one-line entry for the make.fun bounty.

Writes the alarm clock's text (101 bytes, single line ending with a
period) to /output/entry.txt.
"""
import os

LINE = (
    "Morning! At 4:58 you looked peaceful, so I waited two whole minutes "
    "before ruining it professionally."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
