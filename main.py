"""Write a short Libre-inspired kitchen perfume recipe to /output/entry.txt.

The formula is an original interpretation built from Libre's public
notes, sized for one small bottle a beginner can weigh at home.
"""

import os

# Every ingredient for one bottle, in grams. The oils total 1.25 g
# (12.5% of the bottle); perfumer's alcohol makes up the rest.
FORMULA_GRAMS = {
    "lavender (top)": 0.15,
    "mandarin": 0.15,
    "blackcurrant bud": 0.05,
    "petitgrain": 0.10,
    "lavender (heart)": 0.20,
    "orange blossom": 0.25,
    "jasmine": 0.10,
    "musk": 0.10,
    "vanilla": 0.05,
    "cedarwood": 0.05,
    "synthetic ambergris accord": 0.05,
    "perfumer's alcohol": 8.75,
}

RECIPE = """Ten Grams, One Scale (original, Libre-inspired)

One 10.00 g bottle; weigh on a 0.01 g scale.
Top: lavender 0.15 g, mandarin 0.15 g, blackcurrant bud 0.05 g,
petitgrain 0.10 g.
Heart: lavender 0.20 g, orange blossom 0.25 g, jasmine 0.10 g.
Base: musk 0.10 g, vanilla 0.05 g, cedarwood 0.05 g,
synthetic ambergris accord 0.05 g.
Perfumer's alcohol: 8.75 g.

1. Weigh the alcohol into a clean glass bottle.
2. Add base, heart, then top oils, taring the scale each time.
3. Cap, swirl until clear, label with the date.
4. Macerate 14 days in a dark cupboard, shaking daily for a
week; rest undisturbed for the final 2 days.
5. Test on a blotter for 10 minutes before wearing.

Patch test: dab a drop inside an elbow, wait 24 hours, and
skip it if redness, itching or burning appears.
"""


def check_formula() -> None:
    total = round(sum(FORMULA_GRAMS.values()), 2)
    assert total == 10.00, f"formula totals {total} g, not 10.00 g"
    assert 1 <= len(RECIPE) <= 800, f"recipe is {len(RECIPE)} characters"
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in RECIPE, f"missing note: {note}"


def main() -> None:
    check_formula()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(RECIPE)
    print(f"characters: {len(RECIPE)}; total: {sum(FORMULA_GRAMS.values()):.2f} g")


if __name__ == "__main__":
    main()
