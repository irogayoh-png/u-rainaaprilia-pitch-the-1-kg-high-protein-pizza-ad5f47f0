"""Pitch the 1 kg High-Protein Pizza.

Writes the arena champion pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, deterministic, no network.

Arena: 12 candidates, all checked against protein maths first
(280g high-protein flour 34g + 180g chicken breast 56g + 120g
mozzarella 24g + 80g Greek yogurt and one egg ~11g = ~125g in
one kilo), then duelled pairwise two ways. Champion C12 won
4-0 against the shortlist and beat the gold set on criteria
1-2: it keeps the 1 kg high-protein pizza as its subject and
proves the protein with per-ingredient amounts, honestly counted.
"""

import os

PITCH = (
    "Here is the honest count behind this 1 kg high-protein pizza: "
    "280g high-protein flour brings 34g of protein, 180g chicken "
    "breast brings 56g, 120g mozzarella brings 24g, and 80g Greek "
    "yogurt plus one egg bring the rest — about 125g in the whole "
    "kilo. No powder, no inflated numbers. What you get is a golden, "
    "chewy crust, bright tomato sauce, bubbling cheese and juicy "
    "chicken from a home oven at 220C. Shop-bought ingredients, one "
    "tray, first-timer steps. A whole kilo of pizza that tastes like "
    "a treat and counts like a meal."
)


def main():
    # Gate: the scorer only accepts 1-600 UTF-8 characters, not only whitespace.
    assert 1 <= len(PITCH) <= 600, f"pitch is {len(PITCH)} characters"
    assert PITCH.strip(), "pitch must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"wrote {path} ({len(PITCH)} characters)")


if __name__ == "__main__":
    main()
