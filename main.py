"""Write the Libre-inspired kitchen perfumery recipe entry."""

import os
from pathlib import Path

RECIPE = """Free Hour — original Libre-inspired recipe, one 10.00 g bottle
Top: lavender oil 0.28 g, mandarin oil 0.20 g, blackcurrant bud absolute 0.06 g, petitgrain oil 0.14 g.
Heart: lavender absolute 0.16 g, orange blossom absolute 0.16 g, jasmine absolute 0.10 g.
Base: white musk accord 0.22 g, vanilla absolute 0.12 g, cedarwood oil 0.10 g, synthetic ambergris accord 0.04 g.
Carrier: perfumer's alcohol 8.42 g.
1. On a 0.01 g scale, weigh base and heart into a glass vial; add the top notes.
2. Add alcohol, cap, shake 30 seconds until clear.
3. Macerate 14 days dark and cool, shaking daily; rest 48 hours, decant to a spray bottle, label the date.
Patch test: dab a pea-sized amount inside one elbow, wait 24 hours; skip it if itching or redness appears."""

assert len(RECIPE) + 1 <= 800


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
