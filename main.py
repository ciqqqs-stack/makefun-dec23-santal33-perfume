#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table — Beginner DIY Perfume Recipe entry: writes entry.txt for the grader."""
import os
from pathlib import Path

ENTRY = "Santal 33 at the Kitchen Table — Beginner DIY (100 g)\n\nAn original blend inspired by Santal 33's known notes: sandalwood, cardamom, iris, violet, papyrus, cedar, leather and ambrox warmth. Not the proprietary formula.\n\nWeigh (0.1 g scale) into a clean glass bottle:\nPerfumer's alcohol 84.2 g\nSandalwood fragrance oil 5.0 g\nCedarwood oil 2.5 g\nAmbrox-type fragrance oil 2.0 g\nLeather fragrance oil 1.5 g\nPapyrus / dry-woody fragrance oil 1.5 g\nIris (orris) fragrance oil 1.5 g\nViolet fragrance oil 1.0 g\nCardamom essential oil 0.8 g\nTotal: 100.0 g (~16% fragrance, EDP strength)\n\nMix: add oils to alcohol, cap, shake 1 minute. Macerate 3-4 weeks in a cool, dark cupboard, shaking gently every few days; sharp and leathery at first, it softens into creamy sandalwood. Test on paper before skin.\n\nSafety: stay below each oil's supplier IFRA limit for leave-on perfume. Patch-test on your inner wrist, wait 24 hours, stop if red or itchy. Keep from eyes, broken skin, children and flame."


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 1000 characters)")


if __name__ == "__main__":
    main()
