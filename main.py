"""One Pound, One Perfect Banana Cake.

Writes the complete classic recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), 1-1000 characters, stdlib only.
"""

import os

RECIPE = """ONE POUND BANANA CAKE
Moist, golden, tender crumb.

YOU NEED (1 lb = 454 g each): self-raising flour 1 lb (454 g); soft butter 1 lb (454 g); caster sugar 1 lb (454 g); eggs 1 lb (454 g, about 9, beaten); very ripe bananas 1 lb (454 g, mashed); 1 tsp vanilla.

METHOD: Heat oven to 170C (325F). Butter and line a 9-inch round tin. Cream butter and sugar 4 minutes until pale and fluffy. Beat in eggs a little at a time, then vanilla. Fold in flour, then mashed banana; stop when no flour shows. Bake 55-65 minutes until gold and a skewer comes out clean. Cool 15 minutes in the tin, then turn out.

VARIATIONS: (1) Banana-walnut: add 100 g chopped toasted walnuts. (2) Banana-chocolate: swap 30 g flour for cocoa and add 100 g dark chocolate chips.

TIPS: Use black-skinned bananas - starch turned to sugar, so banana flavour sings. Cream butter and sugar well: trapped air lifts the cake evenly. Never overmix after flour goes in, or the crumb turns tough; bake low and slow for a moist centre.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
