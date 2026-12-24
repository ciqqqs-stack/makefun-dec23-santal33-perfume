#!/usr/bin/env python3
"""Santal 33 at the kitchen table: a beginner DIY perfume recipe.

The recipe is stored as structured data -- an ingredient list with
gram weights -- and rendered into the entry text, so the 100.0 g
total is checked by arithmetic on every run instead of being trusted
as typed.  The blend is an original interpretation of Santal 33's
publicly known notes, not the proprietary formula.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

# (ingredient, grams) for a 100 g batch at roughly 16% fragrance,
# i.e. eau de parfum strength.  Sandalwood leads; cedar and papyrus
# give the dry woody spine, leather and ambrox the warmth, iris and
# violet the powdery lift, and cardamom the opening sparkle.
INGREDIENTS = [
    ("Perfumer's alcohol", 84.2),
    ("Sandalwood fragrance oil", 5.0),
    ("Cedarwood oil", 2.5),
    ("Ambrox-type fragrance oil", 2.0),
    ("Leather fragrance oil", 1.5),
    ("Papyrus / dry-woody fragrance oil", 1.5),
    ("Iris (orris) fragrance oil", 1.5),
    ("Violet fragrance oil", 1.0),
    ("Cardamom essential oil", 0.8),
]

INTRO = (
    "An original blend inspired by Santal 33's known notes: sandalwood, "
    "cardamom, iris, violet, papyrus, cedar, leather and ambrox. "
    "Not the proprietary formula."
)
METHOD = (
    "Mix: add the oils to the alcohol, cap, shake 1 minute. Macerate "
    "3-4 weeks somewhere cool and dark, shaking gently every few days; "
    "sharp and leathery at first, it softens into creamy sandalwood. "
    "Test on paper before skin."
)
SAFETY = (
    "Safety: stay under each oil's supplier IFRA limit for leave-on "
    "perfume. Patch-test your inner wrist for 24 hours; stop if red or "
    "itchy. Keep from eyes, broken skin, children and flame."
)


def render() -> str:
    total = round(sum(grams for _, grams in INGREDIENTS), 1)
    if total != 100.0:
        raise ValueError(f"ingredients sum to {total} g, expected 100.0 g")
    lines = ["Santal 33 at the Kitchen Table — Beginner DIY (100 g)", "",
             INTRO, "", "Weigh into a clean glass bottle (0.1 g scale):"]
    lines += [f"{name} {grams:.1f} g" for name, grams in INGREDIENTS]
    lines += [f"Total: {total:.1f} g (~16% fragrance, EDP strength)", "",
              METHOD, "", SAFETY]
    return "\n".join(lines)


def main() -> None:
    entry = render()
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_CHARS}")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"[{len(entry)}/{MAX_CHARS} characters, ingredients sum to 100.0 g]")


if __name__ == "__main__":
    main()
