#!/usr/bin/env python3
"""Write an original inspired-by-Libre kitchen perfume recipe."""
import os

TEXT = """Free Lavender (10.00 g): original blend inspired by Libre's public notes, not the formula.
Top: lavender oil 0.50 g, mandarin oil 0.25 g, blackcurrant bud absolute 0.05 g, petitgrain oil 0.10 g.
Heart: orange blossom absolute 0.30 g, jasmine absolute 0.20 g (lavender carries through).
Base: synthetic musk 0.25 g, vanilla absolute 0.20 g, cedarwood oil 0.10 g, ambergris accord 0.05 g.
Perfumer's alcohol: 8.00 g (20% fragrance).

Weigh alcohol into a 10 ml spray bottle on a 0.01 g scale, taring between additions: base first, then heart, then top. Cap, swirl 30 seconds. Macerate 14 days in a dark cupboard, swirling every other day. Bright-herbal, then white-floral, drying to warm vanilla-musk.

Patch test: dab on your inner elbow, wait 24 hours; do not wear it if itching or redness appears.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
