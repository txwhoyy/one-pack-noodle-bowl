#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl - make.fun entry.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt.
The text is the whole entry: exact amounts, timed steps, two variations,
three tips. Gate: 1-1000 UTF-8 characters.
"""

import os

RECIPE = """Brown-Butter Miso Bowl - one pack, upgraded.

BROTH: 1 tsp miso, 1 tsp soy, 1 tsp rice vinegar, 15 g butter, 1 tsp chilli crisp, into the sachet. PROTEIN: 80 g chicken, sliced thin. VEG: 60 g spinach, 2 spring onions. EGG: 1 egg. TOP: 1 tsp sesame, 1 lime wedge.

1. Boil 500 ml water on high. Add egg; boil 6.5 min, then cold water.
2. Brown butter on medium, 2 min, until golden and nutty. Off heat, stir in miso, soy, chilli crisp.
3. Boil noodles 2.5 min on high, sachet in. Add spinach, chicken for the final 60 sec.
4. Stir in butter-miso mix, vinegar, 20 sec. Serve in a bowl.
5. Halve egg, yolk up. Top with onions, sesame, lime.

VARIATIONS: (1) Peanut: swap butter for 1 tbsp peanut butter + 1 tsp lime juice. (2) Veggie: 100 g tofu instead of chicken, fried 3 min a side.

TIPS: (1) Undercook noodles 30 sec - they finish in the broth, stay springy. (2) Brown the butter - nutty flavour makes the bowl rich, not salty. (3) Lime at the table - acid lifts the bowl, broth stays bright."""

def main():
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
