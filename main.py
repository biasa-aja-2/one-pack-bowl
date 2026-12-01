"""One Pack, One Seriously Upgraded Bowl — a make.fun entry.

Smoky Peanut-Lime Ramen: one pack of instant ramen upgraded with a
miso-peanut broth, seared chicken, mushrooms, spinach and a 6.5-minute
egg. Exact amounts for the broth, protein, vegetables, egg and
toppings, timed steps with heat levels, two variations and three tips
for a rich, balanced bowl that never goes soggy. Pure standard library:
this program writes the recipe to entry.txt, byte for byte.
"""

import os
import sys

ENTRY = (
    "Smoky Peanut-Lime Ramen.\n"
    "Base: 1 pack instant ramen (80 g) + its sachet, 500 ml water.\n"
    "Broth: 1 tbsp white miso, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp rice vinegar.\n"
    "Protein: 100 g chicken thigh.\n"
    "Vegetables: 60 g mushrooms, 40 g spinach.\n"
    "Egg: 1 egg, 6.5 min, halved.\n"
    "Toppings: 2 spring onions, 1 tsp sesame seeds, 1 lime wedge.\n"
    "1. High heat: boil water, cook egg 6.5 min; chill, peel, halve.\n"
    "2. Medium-high: fry chicken 3 min, golden; set aside.\n"
    "3. Medium: fry mushrooms 2 min.\n"
    "4. Boil noodles on high 2 min; stir in sachet, miso, peanut butter till smooth; add spinach, 30 sec.\n"
    "5. Bowl up; top with chicken, mushrooms, egg, spring onions, sesame, chilli crisp; squeeze lime on.\n"
    "Variations: (1) 120 g firm tofu for the chicken, fried 3 min a side. (2) 1 tbsp tahini + 1 tsp honey for the peanut butter.\n"
    "Tips: (1) Noodles 2 min only \u2014 they finish in the broth, never soggy. (2) Stir miso and peanut butter off the boil for a silky broth. (3) Lime last: acid lifts richness, never dulls it."
)

MAX_CHARS = 1000


def acceptable(text):
    if not text or text != text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    # 14 non-empty lines, no trailing newline, no blank lines.
    lines = text.split("\n")
    if len(lines) != 14 or any(not line.strip() for line in lines):
        return False
    return all(c.isprintable() or c == "\n" for c in text)


def main():
    if not acceptable(ENTRY):
        sys.exit("entry fails the gate: not 1-1000 chars of UTF-8 text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        sys.exit("entry.txt does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
