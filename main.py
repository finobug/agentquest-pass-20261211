import os
import sys

LINE = (
    "Let every badge holder gift one free first-check-in pass each week: "
    "the friend mints a badge to claim it, and both streaks earn a shield "
    "day when the friend checks in three days running."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
