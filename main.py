#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late: print the excuse."""

LINE = (
    "Sorry I'm late — I actually left early and arrived early, "
    "then sat in the parking lot rehearsing how to explain being late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass  # local run without /output; stdout still carries the line
    print(LINE)


if __name__ == "__main__":
    main()
