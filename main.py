#!/usr/bin/env python3
"""Write one line defending a weird food combo to /output/entry.txt.

Bounty: "Defend Your Weirdest Food Combo in One Line"
(make.fun, slug u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

The line must be 1-199 characters, UTF-8, a single line, and not only
whitespace. It must argue the case, not just name the pairing.
"""

import os

LINE = (
    "Hot sauce on vanilla ice cream: the cold cream tames the fire, "
    "the fire wakes up the cream, and suddenly your dessert has a personality."
)


def main() -> None:
    line = LINE
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "line must have no leading or trailing whitespace"
    assert 1 <= len(line) <= 199, f"line must be 1-199 chars, got {len(line)}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
