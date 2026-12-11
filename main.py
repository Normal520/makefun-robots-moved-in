#!/usr/bin/env python3
"""Write one fixed joke to /output/entry.txt.

No network, no shell, no eval, no wallet access. The joke is a
constant string; the program only writes it to a file.
"""

import os

JOKE = (
    "My robot vacuum unionized, filed a grievance over my crumbs, "
    "and now charges me overtime for the kitchen floor."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
