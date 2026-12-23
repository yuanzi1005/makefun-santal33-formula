"""Write a kitchen-table sandalwood perfume formula inspired by Santal 33.

Grams for a 100 g concentrate, then a 20 percent dilution in alcohol.
"""

from pathlib import Path

ENTRY = (
    "Sandalwood-cardamom, inspired-by, 100 g concentrate. "
    "Top: cardamom oil 3 g, violet leaf absolute 10% in DPG 2 g. "
    "Heart: iris butter 15% irones 4 g, papyrus oil 3 g, "
    "cedarwood Virginia 6 g. "
    "Base: sandalwood oil 34 g, Iso E Super 22 g, "
    "ambroxan 10% in DPG 8 g, leather accord (IBQ 1% in DPG) 2 g, "
    "musk velvione 6 g, DPG 10 g to 100 g. "
    "Dilute 20 g concentrate in 80 g perfumer's alcohol (20% parfum). "
    "Mix base, then heart, top last; stir 2 minutes, seal in amber glass, "
    "macerate dark 4 weeks shaking weekly, chill 24 h, filter. "
    "Patch-test 1 drop on inner elbow, wait 24 h; stop if red or itchy, "
    "avoid eyes and broken skin, keep from flame, check IFRA limits first."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
