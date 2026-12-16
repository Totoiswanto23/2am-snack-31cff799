"""2 AM three-ingredient snack: the recipe, one entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "2 AM Peanut-Chili Noodles / Ingredients: 1 pack instant noodles "
    "(save the seasoning packet for another crime), 1 tbsp peanut butter, "
    "1 tsp chili crisp. / Cook the noodles 30 seconds shy of done. Save a "
    "mug of the hot noodle water, then drain. Whisk the peanut butter and "
    "chili crisp with 3 tbsp noodle water into a glossy sauce, toss the "
    "noodles through until every strand shines, and eat straight from the "
    "pot in the fridge light like a raccoon with standards."
)


def emit() -> None:
    # Raccoon standards; the gate is 600 characters, one entry.
    assert "\n" not in LINE and len(LINE) <= 600
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
