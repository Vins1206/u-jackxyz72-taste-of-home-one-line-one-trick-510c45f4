"""Taste of Home: One Line, One Trick.

Writes one home recipe line naming a dish and the single trick
that makes it taste like home.
"""

import os

LINE = (
    "Grandma's nasi goreng kampung: toss yesterday's rice through "
    "shallot-chilli-terasi paste fried in a smoking wok till the oil blushes "
    "red, then fold the egg in\u2014never beside it, she's watching."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
