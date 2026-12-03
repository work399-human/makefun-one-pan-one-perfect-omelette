"""One Pan, One Perfect Omelette entry.

Writes one complete omelette recipe as plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, no network, fully deterministic.
"""

import os

RECIPE = """Brown-Butter Chive Omelette
6 minutes - Serves 1

Ingredients
- 3 large eggs
- 1 tbsp cold water
- 1/8 tsp salt, pinch of white pepper
- 1 tbsp butter
- 30 g grated Gruyere
- 2 tbsp snipped chives

Method
1. Whisk eggs, water, salt and pepper 30 seconds; rest 1 minute.
2. Melt butter over medium-low heat until foaming and nutty, about 1 minute.
3. Pour in eggs, stir slowly 20 seconds, then stop; base sets in 30 seconds.
4. Scatter Gruyere and chives on the glossy half; cook 30 seconds until just set.
5. Fold, slide onto a warm plate, rest 30 seconds; inside stays custardy.

Variations
- Miso mushroom: whisk 1 tsp white miso into eggs, swap Gruyere for 40 g sauteed shiitake, finish with chilli crisp.
- Smoked salmon: swap the cheese for 30 g smoked salmon, 1 tbsp creme fraiche, dill and lemon zest.

Tips
- Whisk to pale streaks, never froth: foam turns rubbery.
- Pull the pan off the heat at 80% set; leftover heat finishes it.
- Serve at once: an omelette waits for no one."""

OUTPUT_NAME = "entry.txt"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry length {len(text)} outside the 1-1000 gate")
    out = os.path.join(output_dir(), OUTPUT_NAME)
    os.makedirs(output_dir(), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {out} ({len(text)} characters)")


if __name__ == "__main__":
    main()
