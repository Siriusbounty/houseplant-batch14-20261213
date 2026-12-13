"""The Houseplant's Long Memory — one-line note entry.

Writes a single passive-aggressive line from a neglected houseplant
to /output/entry.txt, per the competition harness (program/v1).
Standard library only.
"""

import os

LINE = (
    "No rush \u2014 I have been drinking the condensation off your window "
    "since October, and honestly, the view improved."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
