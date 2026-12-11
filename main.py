#!/usr/bin/env python3
"""Three-ingredient recipe entry.

Eggs, butter, and parmesan are inexpensive, but brown butter gives
them a nutty depth and stopping early keeps the curds glossy. The
line names all three ingredients and the technique that makes the
result taste like a quiet hotel breakfast rather than a scramble.
"""

import os

# One cookable line; no garnish sneaks in as a fourth ingredient.
LINE = (
    "Butter, eggs, and parmesan: soft-scramble the eggs in foaming "
    "brown butter, fold in the cheese off the heat, and stop before "
    "they look done."
)

# Competition cap for this recipe line.
LIMIT = 160


def normalized(text: str) -> str:
    """Trim only the outside; the recipe wording stays untouched."""
    return text.strip()


def main() -> None:
    entry = normalized(LINE)
    assert len(entry) <= LIMIT, f"recipe is {len(entry)} characters, cap is {LIMIT}"
    assert "\n" not in entry, "the recipe must remain a single line"
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as file:
        file.write(entry)


if __name__ == "__main__":
    main()
