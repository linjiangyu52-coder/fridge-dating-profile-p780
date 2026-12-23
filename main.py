"""Your Fridge Writes Your Dating Profile -- one funny line.

The fridge writes the profile like a character reference: it keeps
the evidence cold, states the feeding schedule, and lets the
comparison with every girlfriend since 2021 land as the punchline.
"""

import os

LINE = (
    "Long-term material: I keep Greg, his sourdough starter, cold "
    "between weekly feedings, and Greg has outlasted every "
    "girlfriend since 2021."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-200")
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
