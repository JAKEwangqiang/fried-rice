"""The Seriously Upgraded Fried Rice Recipe — plain rice, properly upgraded."""

import os


def recipe():
    """Return the entry recipe."""
    # Day-old rice, a screaming-hot wok, and everything in its place.
    return ("Seriously Upgraded Fried Rice: 2 bowls cold cooked rice, 2 tbsp soy "
            "sauce, 1 tbsp oyster sauce, 1 tsp sesame oil, 150g diced chicken, "
            "1 cup mixed veg, 2 eggs, 3 garlic cloves, 2 spring onions. Whisk the "
            "sauces together. Fry the chicken on high heat 3 min, set aside. "
            "Scramble the eggs 1 min, set aside. Fry garlic 30 sec, add veg 2 min, "
            "add rice and sauces, toss on high heat 3 min until smoky. Fold in "
            "chicken and egg, top with spring onions. Variations: swap chicken for "
            "prawns, or add chilli crisp. Tips: use day-old rice; keep the wok "
            "screaming hot; never crowd the pan, or the grains steam instead of frying.")


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = recipe()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
