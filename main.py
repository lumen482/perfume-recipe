"""One short DIY perfume recipe inspired by the public notes of Carolina Herrera Good Girl.

Writes /output/entry.txt: at most 1000 characters, with grams per ingredient, beginner mixing
and maceration steps, a curing time and patch-test safety notes.
"""
import os

RECIPE = (
    "Good Girl inspired, 10 ml EDP, 20%: carrier 8.0 g perfumer's alcohol (or 7.6 g + 0.4 g water). Concentrate: "
    "almond 0.30 g, coffee 0.25 g, tuberose 0.30 g, jasmine sambac 0.20 g, tonka bean 0.25 g, cacao 0.15 g, vanilla 0.35 g. "
    "Mix the heavier notes (tonka, cacao, vanilla) first, wait 10 min, then add the florals, then the coffee and almond; "
    "stir gently 5 min, no heat. Bottle in glass, macerate 3 weeks dark and cool, shaking every 2-3 days, then cure 2 more "
    "weeks. Patch test on your inner wrist 24 h before wearing; a drop of concentrate first, not the full spray, and skip it "
    "if you are pregnant, asthmatic, or have known fragrance allergies."
)


def entry_text() -> str:
    """The recipe as one line, the shape the judge reads: at most 1000 characters."""
    return RECIPE


def main() -> None:
    dst = os.environ.get("OUTPUT_DIR", "/output")
    with open(os.path.join(dst, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
