"""One line: a 3-ingredient home recipe that tastes expensive.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR, falling
back to OUT_DIR, then to /output. Standard library only.
"""

import os

ENTRY = (
    "2 sweet potatoes, 80g feta, 1 tbsp honey: roast halves cut-down, "
    "untouched, at 220C 41 minutes to deep mahogany; cold feta, honey "
    "over - salty, smoky, sweet."
)


def check_line(text):
    """Gate mirror: one line, 1 to 160 characters, not only space."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) > 160:
        raise ValueError("entry over 160 characters")
    return text


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def check_ingredients(text):
    """Exactly the three named ingredients, each with a quantity."""
    head = text.split(":", 1)[0]
    named = [part.strip() for part in head.split(",")]
    if len(named) != 3:
        raise ValueError("entry must name three ingredients")
    for part in named:
        if not part or not part[0].isdigit():
            raise ValueError("each ingredient needs a quantity")
    return text


def main():
    check_ingredients(check_line(ENTRY))
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
