"""Baccarat Rouge 540: Write the Home Recipe.

Writes a DIY inspired-by Baccarat Rouge 540 home perfume recipe to
/output/entry.txt. The recipe is built from the public notes of the
original scent (saffron, jasmine, amberwood, ambergris, fir balsam,
cedarwood, sugar-cane, ambroxan, oakmoss) as an original 10 ml blend
at 20% concentration, with measured drop proportions, dilution,
maceration, wear and storage steps a first-time blender can follow.
"""

from pathlib import Path

RECIPE = (
    "Inspired-by Baccarat Rouge 540, 10ml at 20%. "
    "You need perfumer's alcohol plus saffron, jasmine, amberwood, "
    "ambergris accord, fir balsam, cedarwood, sugar-cane accord, "
    "ambroxan and oakmoss \u2014 all from a DIY perfumery supplier. "
    "Blend: 12 drops amberwood, 6 drops ambroxan 10%, 3 drops saffron, "
    "4 drops jasmine, 4 drops fir balsam, 3 drops cedarwood, "
    "2 drops oakmoss, 2 drops ambergris accord, "
    "2 drops sugar-cane accord. "
    "Top up with perfumer's alcohol to 10ml (about 8ml). "
    "Shake, then macerate 4 weeks in a cool dark place, shaking weekly. "
    "Spray 1-2 sprays on pulse points. "
    "Store upright, away from light and heat; "
    "it keeps 12 months and smells rounder after 6 weeks."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
