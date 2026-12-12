"""Baccarat Rouge 540 inspired-by home recipe.

Writes one DIY recipe (1-1000 characters) to /output/entry.txt.
"""

from pathlib import Path

RECIPE = (
    "BR540 at home, an inspired-by extrait (10 ml). Materials, in drops of "
    "10% dilutions in perfumer's alcohol unless noted (20 drops = 1 ml): "
    "ambroxan 60, amberwood (Amber Xtreme 10%) 25, Ambrofix for the "
    "ambergris note 10, ethyl maltol 15 for the spun sugar-cane sweetness, "
    "saffron tincture 12, jasmine absolute 10, fir balsam absolute 8, "
    "cedarwood Atlas (neat) 6, oakmoss absolute 4. Build order: stir the "
    "ethyl maltol and ambroxan into 2 ml alcohol until clear, add fir "
    "balsam, oakmoss and cedar, then amberwood and Ambrofix, and saffron "
    "and jasmine last so the bright top survives. Top up to 10 ml with "
    "perfumer's alcohol: roughly 20% concentrate, extrait strength. Seal, "
    "keep dark, macerate 4-6 weeks, shaking weekly; by week 3 the "
    "saffron-jasmine sparkle melts into the amberwood. Filter through "
    "paper if cloudy, then bottle. Wear 1-2 sprays only: it projects hard "
    "and lasts days on fabric. Store cool and dark, use within a year. "
    "Patch-test first, oakmoss and balsam can irritate."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 1000

# Every public note of the scent must be accounted for in the recipe:
# saffron and jasmine on top, amberwood and ambergris in the heart,
# fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
PUBLIC_NOTES = (
    "saffron", "jasmine", "amberwood", "ambergris", "fir balsam",
    "cedar", "sugar", "ambroxan", "oakmoss",
)


def check_notes(text: str) -> None:
    """Fail loudly if a recipe edit drops one of the public notes."""
    lowered = text.lower()
    missing = [note for note in PUBLIC_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"recipe is missing notes: {', '.join(missing)}")


def check_gate(text: str) -> None:
    """Enforce the bounty gate: UTF-8 text, 1-1000 chars, not only space."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    check_gate(RECIPE)
    check_notes(RECIPE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
