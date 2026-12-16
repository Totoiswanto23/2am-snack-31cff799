"""The 2 AM Three-Ingredient Snack Recipe Contest — entry (457 characters, limit 600)."""

import os
from pathlib import Path

ENTRY = '2 AM Peanut-Chili Noodles\nIngredients: 1 pack instant noodles (save the seasoning packet for another crime), 1 tbsp peanut butter, 1 tsp chili crisp.\nCook the noodles 30 seconds shy of done. Save a mug of the hot noodle water, then drain. Whisk the peanut butter and chili crisp with 3 tbsp noodle water into a glossy sauce, toss the noodles through until every strand shines, and eat straight from the pot in the fridge light like a raccoon with standards.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 600
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
