"""Smoky Spanish Fried Rice: writes one complete recipe to entry.txt."""
import os

ENTRY = (
    "Smoky Spanish Fried Rice\n"
    "Sauce: 1 tsp smoked paprika, pinch saffron in 2 tbsp warm water, "
    "1 tsp sherry vinegar, 1/2 tsp salt.\n"
    "Protein: 120g chorizo, sliced. Veg: 1 red pepper diced, 100g peas, "
    "60g green beans. Egg: 2 eggs, beaten. "
    "Aromatics: 4 garlic cloves, 1 onion, 1 tsp cumin.\n"
    "1. Fry chorizo in a wok on high 2 min until oils run; lift out.\n"
    "2. Medium-high: soften onion 2 min, add garlic and paprika 30 sec.\n"
    "3. Add pepper and beans 2 min, pour in saffron water.\n"
    "4. Push aside, scramble eggs 1 min on medium.\n"
    "5. Add 3 cups cold rice; press flat on high 2 min for a socarrat crust, "
    "then toss 1 min. Fold in chorizo and peas, rest 1 min.\n"
    "Variations: 1) Seafood: swap chorizo for 120g prawns, add lemon. "
    "2) Veggie: swap chorizo for 150g mushrooms, add artichoke hearts.\n"
    "Tips: 1) Cold dry rice, grains loose before they hit the pan. "
    "2) Let the rice sit untouched on high heat so it chars and smokes. "
    "3) Never add water after the rice goes in, or it steams soggy.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
