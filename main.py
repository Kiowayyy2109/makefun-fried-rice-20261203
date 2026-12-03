"""The Seriously Upgraded Fried Rice Recipe — entry for make.fun.

Writes one complete nasi goreng recipe (smoky terasi upgrade) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
The gate requires UTF-8 text of 1..1000 characters.
"""

import os

ENTRY = """SMOKY TERASI NASI GORENG (serves 2)
Rice: 400g day-old jasmine rice.
Sauce: 2 Tbsp kecap manis, 1 Tbsp soy, 1 tsp fish sauce, 1/2 tsp pepper, 1 tsp sugar.
Paste: 5 shallots, 3 garlic, 4 red chilies, 1 tsp terasi (pounded).
Protein: 150g chicken thigh chunks, pinch salt. Eggs: 2. Veg: 100g long beans, 2cm cuts; 2 spring onions.
Steps: 1) Wok smoking-hot; 2 Tbsp oil, fry chicken 3 min till edges char; set aside. 2) Medium-high: fry paste 2 min till dark; scramble eggs at the side 30 sec, still soft. 3) Rice in on high; drizzle sauce round the wok wall to caramelise; toss 3 min till grains char. 4) Chicken and beans back, toss 1 min. 5) Off heat: spring onions, juice of 1/2 lime, shallots.
Variations: (a) Seafood: 150g prawns instead. (b) Veggie: tempeh + mushrooms; mushroom soy for fish sauce.
Tips: 1) Day-old cold dry rice only; fresh rice steams soggy. 2) Ripping-hot uncrowded wok; leave rice still 30 sec to char and smoke. 3) Sauce on wok wall, never rice: caramel, not wet grains."""

MAX_CHARS = 1000


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
