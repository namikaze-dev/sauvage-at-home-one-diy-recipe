"""Sauvage at Home: One DIY Recipe — make.fun bounty entry.

An original inspired-by formula (not the commercial one) that rebuilds
the Dior Sauvage scent at home from its public notes: Calabrian bergamot
on top, Sichuan pepper, lavender and star anise in the heart, ambroxan
and vanilla at the base. Every material carries a measurable proportion,
the mixing order is explicit, and maceration, dilution and safety notes
make the recipe actually followable by a home blender. The concentrate
rests two weeks before dilution so the peppered heart and the ambroxan
base have time to round out instead of smelling raw and sharp.
"""

import os

ENTRY = (
    "Sauvage at Home (inspired-by, not the commercial formula) — 10 ml concentrate: "
    "Calabrian bergamot 12 drops, Sichuan pepper 4 drops, lavender 8 drops, star anise 2 drops, "
    "ambroxan 0.15 g, vanilla absolute 3 drops, in 8 ml perfumer's alcohol. "
    "Top: bergamot opens fresh and citrusy; heart: peppered lavender with star anise warmth; "
    "base: ambroxan and vanilla dry down smooth, musky and long-lasting. "
    "Mix oils in order top-heart-base, swirl, macerate 14 days in a dark cool place, shaking daily. "
    "Dilute 1 part concentrate to 4 parts 96% perfumer's alcohol for ~20% eau de toilette strength, "
    "rest 48 hours, filter into an amber glass bottle and label it with the date. "
    "Safety: patch-test on inner arm 24 h first; alcohol is flammable — no flames, ventilate well; "
    "store sealed, cool, dark, away from children and pets."
)


def write_entry():
    """Write the single-line recipe to /output/entry.txt (gate: 1-1000 chars)."""
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside gate 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
