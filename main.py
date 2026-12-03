"""Golden Salted-Egg Fried Rice: writes one complete recipe to entry.txt."""
import os

ENTRY = (
    "Golden Salted-Egg Fried Rice \u2014 the 2 a.m. upgrade\n"
    "You have one bowl of cold rice, ten minutes. This turns it gold.\n"
    "Sauce: 2 salted egg yolks mashed into 1 Tbsp butter, 1 tsp soy, "
    "1 tsp Shaoxing wine, 1/2 tsp sugar, 1 tsp chilli crisp. "
    "Protein: 80g lap cheong, diced. Veg: 60g peas, 2 spring onions. "
    "Egg: 2 yolks for coating, 1 whole egg. "
    "Aromatics: 4 garlic cloves, 1 tsp ginger.\n"
    "1. Toss 300g cold rice with the 2 yolks until every grain is gold.\n"
    "2. Wok on high, 1 Tbsp oil: fry lap cheong 2 min; remove.\n"
    "3. Medium-high: garlic and ginger 30 sec; peas 1 min.\n"
    "4. High heat: rice in, flat, untouched 60 sec, toss 2 min until it crackles.\n"
    "5. Push aside, scramble the egg 1 min; fold in yolk butter, toss 1 min. "
    "Spring onions, off heat.\n"
    "Variations: 1) Prawn: 120g prawns for lap cheong, lime. "
    "2) Veggie: 150g mushrooms, double the yolk butter.\n"
    "Tips: 1) Cold dry rice; yolk coats dry grains only. "
    "2) Wok smoking hot, rice in one thin layer. "
    "3) Sauce last, never on raw rice, or it steams soggy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
