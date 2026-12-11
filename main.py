"""Baccarat Rouge 540: Write the Home Recipe.

Writes the chosen original inspired-by home recipe to entry.txt
(in /output, or $MAKEFUN_OUTPUT_DIR when set) and prints it.
Standard library only.
"""

import os

ENTRY = """Home Baccarat Rouge 540 \u2014 10 ml, 20% EDP
Materials (any perfumery supplier: Perfumer's Apprentice, Etsy, Amazon): saffron absolute, jasmine sambac absolute, amberwood, ambergris accord, fir balsam absolute, cedarwood Virginia, ambroxan, oakmoss absolute, ethyl maltol 10% (the sugar-cane note), perfumer's alcohol, amber glass spray bottle.
Order \u2014 base, heart, top: fir balsam 4 drops, cedarwood 3, ambroxan 2, oakmoss 1, ethyl maltol 10% 1; amberwood 4, ambergris accord 2; saffron 2, jasmine sambac 2. Top up with perfumer's alcohol to 10 ml (about 8 ml) \u2014 20% EDP.
Macerate 4 weeks in a dark cupboard, shaking twice a week; after 2 weeks the harsh alcohol edge fades and the saffron-amberwood glow appears. Ready when a strip still smells sweet-ambery after 24 hours.
Wear: 2 sprays, wrists and neck \u2014 it is very strong. Store upright, cool and dark; use within 12 months. An original inspired-by blend from the public notes, not a copy of the commercial formula."""


def main():
    # Gate: the entry must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\nWrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
