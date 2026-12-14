"""Write one tiny invented holiday to the entry file.

The holiday is deliberately small enough to celebrate with things
already at hand: a pocket, a wrapped sweet, and a few hours of
well-planned forgetfulness.
"""

import os

HOLIDAY_NAME = "Left-Pocket Treasure Day"
CELEBRATION = (
    "hide a wrapped sweet in your left pocket, forget it on purpose, "
    "and let evening-you find morning-you's gift"
)


def build_entry() -> str:
    """Assemble the holiday as a single line: name, then the ritual."""
    return f"{HOLIDAY_NAME}: {CELEBRATION}."


def check_entry(text: str) -> None:
    """Fail loudly if the line ever drifts outside the entry gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters, over the 140 limit")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if ": " not in text:
        raise ValueError("entry needs a holiday name and a way to celebrate it")


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
