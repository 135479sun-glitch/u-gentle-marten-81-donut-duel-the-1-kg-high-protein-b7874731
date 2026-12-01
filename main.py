#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe - make.fun bounty entry.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13
stdlib only, no network, deterministic: two runs write byte-identical
output.

Baker's percentages (off 1,000 g flour):
  liquid: 460 g milk + 100 g eggs = 560 g  -> 56% hydration
  yeast: 12 g  -> 1.2%   salt: 18 g  -> 1.8%
  sugar: 100 g -> 10%    butter: 80 g -> 8%
  total dough: 1,770 g -> 24 donuts at 74 g each
"""
import os

RECIPE = (
    "1 kg High-Protein Donuts: 24 donuts, 74 g each (1,770 g dough).\n"
    "\n"
    "Mix: 1,000 g high-protein flour, 12 g instant yeast (1.2%), 100 g sugar, "
    "18 g salt (1.8%), 2 eggs (100 g), 460 ml warm milk, 80 g soft butter, "
    "1 tsp vanilla. Milk plus eggs give 56% hydration.\n"
    "\n"
    "Knead 10-12 minutes until smooth (windowpane test). "
    "Rest 20 minutes - strong flour needs it. Rise 60-90 minutes at 26 C "
    "until doubled. Roll 1 cm thick, cut, proof 30-40 minutes until puffy "
    "and springy to a poke.\n"
    "\n"
    "Fry at 175-180 C, 60-90 seconds a side, until deep gold. Drain on a rack.\n"
    "\n"
    "Topping 1 - Vanilla glaze: whisk 200 g icing sugar, 3 tbsp milk, "
    "1 tsp vanilla; dip warm donuts.\n"
    "Topping 2 - Cinnamon sugar: toss warm donuts in 40 g melted butter, "
    "then in 100 g sugar mixed with 2 tsp cinnamon.\n"
    "\n"
    "Tips: 1) Keep oil at 175-180 C, never crowd the pot - cool oil makes "
    "greasy donuts. 2) Let it fully double and pass the poke test; strong "
    "flour rises slower, so don't rush it. "
    "3) Glaze warm, store airtight once cool, so they stay soft."
)

MAX_CHARS = 1000


def main():
    if not 1 <= len(RECIPE) <= MAX_CHARS or not RECIPE.strip():
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} chars of non-whitespace text, "
            f"got {len(RECIPE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
