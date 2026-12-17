"""Kitchen Perfumery: an original inspired-by Libre recipe.

Writes one short beginner recipe to /output/entry.txt. The blend is an
original interpretation of Libre's public notes, not the proprietary
formula. Every ingredient is weighed in grams for one 10.00 g bottle.
"""

import os
import re

# (layer, ingredient, grams) -- fragrance concentrate totals 2.00 g,
# topped up with 8.00 g of perfumer's alcohol for a 20% strength.
FORMULA = [
    ("Top", "lavender oil", 0.35),
    ("Top", "mandarin oil", 0.25),
    ("Top", "blackcurrant bud absolute", 0.05),
    ("Top", "petitgrain oil", 0.15),
    ("Heart", "orange blossom absolute", 0.30),
    ("Heart", "jasmine absolute", 0.20),
    ("Heart", "lavender absolute", 0.10),
    ("Base", "vanilla absolute", 0.25),
    ("Base", "cedarwood oil", 0.15),
    ("Base", "ambergris accord", 0.05),
    ("Base", "musk accord", 0.15),
]
ALCOHOL_GRAMS = 8.00

REQUIRED_NOTES = [
    "lavender",
    "mandarin",
    "blackcurrant",
    "petitgrain",
    "orange blossom",
    "jasmine",
    "musk",
    "vanilla",
    "cedar",
    "ambergris",
]


def layer_line(layer):
    parts = [
        f"{name} {grams:.2f} g"
        for item_layer, name, grams in FORMULA
        if item_layer == layer
    ]
    return f"{layer}: " + ", ".join(parts) + "."


def entry_text():
    lines = [
        "Libre at the Kitchen Table - an original inspired-by blend, "
        "not the proprietary formula. One 10.00 g bottle; "
        "weigh on a 0.01 g scale.",
        layer_line("Top"),
        layer_line("Heart"),
        layer_line("Base"),
        f"Add perfumer's alcohol {ALCOHOL_GRAMS:.2f} g.",
        "Mix: weigh base, then heart, then top into a clean glass vial; "
        "add the alcohol, cap and swirl until clear. Macerate 14 days in "
        "a dark cupboard, swirling daily for the first week, then rest.",
        "Patch test: dab a drop inside your elbow, wait 24 hours; do not "
        "use if it itches or reddens. Keep away from eyes and broken skin.",
    ]
    return "\n".join(lines) + "\n"


def check_gate(text):
    """Local gate mirroring the competition rules; returns problem list."""
    problems = []
    if not 1 <= len(text) <= 800:
        problems.append(f"length {len(text)} outside 1..800 characters")
    if not text.strip():
        problems.append("entry is only white space")
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            problems.append(f"missing note: {note}")
    for layer in ("top", "heart", "base"):
        if layer not in lowered:
            problems.append(f"missing layer: {layer}")
    gram_amounts = re.findall(r"\d+\.\d\d g", text)
    # FORMULA lines + alcohol + "10.00 g bottle" + "0.01 g scale".
    if len(gram_amounts) != len(FORMULA) + 3:
        problems.append("not every ingredient carries a gram amount")
    total = sum(grams for _, _, grams in FORMULA) + ALCOHOL_GRAMS
    if abs(total - 10.00) > 1e-9:
        problems.append(f"formula totals {total:.2f} g, not 10.00 g")
    if "patch test" not in lowered:
        problems.append("missing patch-test safety note")
    if "macerate" not in lowered:
        problems.append("missing maceration step")
    return problems


def main():
    text = entry_text()
    problems = check_gate(text)
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {out_path}: {len(text)} characters, gate ok")


if __name__ == "__main__":
    main()
