import os
import sys

LINE = (
    "Weekly co-op quest: gift a friend a first-check-in pass, and when "
    "they mint a badge and you both check in three days running, both "
    "streaks earn a shield day."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
