"""Print one original funny line about deploying code on a Friday.

Also writes the line to /output/entry.txt when that directory is available,
as the competition harness expects.
"""

import os

LINE = (
    "I deployed Friday at 5pm, then PagerDuty buzzed through Saturday's "
    "family arisan until Auntie asked if my second wife was calling again."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
