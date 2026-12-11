"""One-line joke: the last percent, spent by the phone itself."""

import os

LINE = (
    "At 1% I debated flashlight, ride, or one last photo; "
    "my phone spent it on a software update and died at full brightness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
