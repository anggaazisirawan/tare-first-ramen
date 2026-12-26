"""A ramen recipe compressed until only the cooking decisions remain.

Order is the argument here: broth first in the pot, tare first in the
bowl. Seasoning that waits at the bottom meets the hot broth last and
stays concentrated in the opening sip instead of washing out.
"""

import os

BROTH = "Boil chicken wings, ginger, shiitake 40 min"
SEASONING = "soy-miso tare and black garlic oil go in a warmed bowl"
TOPPINGS = "fresh noodles (90 seconds), chashu, jammy egg, scallions"
TRICK = "trick: broth last, tare first"
LIMIT = 200


def bowl() -> str:
    recipe = f"{BROTH}; {SEASONING}, then {TOPPINGS} — {TRICK}."
    if len(recipe) > LIMIT:
        raise ValueError(f"recipe runs {len(recipe)} chars, past {LIMIT}")
    for needed in ("40 min", "90 seconds", "tare"):
        if needed not in recipe:
            raise ValueError(f"missing cooking detail: {needed}")
    return recipe


def main() -> None:
    text = bowl()
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(text + "\n")
    print(f"served a {len(text)}-character bowl to {folder}/entry.txt")


if __name__ == "__main__":
    main()
