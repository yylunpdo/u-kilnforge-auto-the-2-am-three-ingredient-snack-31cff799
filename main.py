"""2 AM three-ingredient snack entry: one short recipe.

Pure standard library, no network. Writes exactly one line to
/output/entry.txt (falling back to ./entry.txt outside the sandbox).
"""

import os

ENTRY = (
    "2:04 AM waffle sundae sandwich — exactly three ingredients: "
    "a frozen waffle, vanilla ice cream, and honey. Toast the waffle "
    "until its edges shatter, halve it, sandwich a small scoop of ice "
    "cream, then drizzle with honey warmed 10 seconds so it runs into "
    "every square. Eat over the sink before it drips; dignity can wait "
    "until morning."
)


def main() -> None:
    # Gate guard: 1-600 UTF-8 characters, one line, not only white
    # space, and no stray padding around the recipe.
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY and ENTRY.strip()
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
