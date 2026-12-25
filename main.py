#!/usr/bin/env python3
"""Santal 33 kitchen-table recipe card (round-2 rebuild).

Weighed tiers with running scale totals a beginner can check mid-pour.

Writes one beginner EDP recipe (<=1000 chars) to the --out path.
Pure standard library, deterministic, asserts its own gram arithmetic.
"""
import argparse
import pathlib

# (tier name, [(ingredient, grams), ...]) in weighing order.
TIERS = [
    ("BASE", [
        ("sandalwood fragrance oil", 7.00),
        ("cedarwood oil", 2.80),
        ("ambroxan", 1.80),
        ("papyrus fragrance oil", 0.80),
    ]),
    ("HEART", [
        ("iris fragrance oil", 2.40),
        ("leather fragrance oil", 1.60),
        ("violet fragrance oil", 0.90),
    ]),
    ("TOP", [
        ("cardamom oil", 0.70),
    ]),
]
ALCOHOL_G = 82.00


def tier_total(items):
    return round(sum(g for _, g in items), 2)


def build_card():
    lines = [
        "Kitchen-Table Santal 33, beginner EDP: dry sandalwood-cedar, "
        "powdery iris-violet, soft leather. 100.00 g at 18%, 0.1 g scale, "
        "glass bottle."
    ]
    running = 0.0
    for name, items in TIERS:
        total = tier_total(items)
        running = round(running + total, 2)
        parts = "; ".join(f"{ing} {g:.2f} g" for ing, g in items)
        lines.append(f"{name} {total:.2f} g: {parts}. Scale reads {running:.2f}.")
    lines.append(
        "1. Tare the bottle; weigh base, heart, then top; swirl 1 minute."
    )
    lines.append(
        "2. Add perfumer's alcohol (96% ethanol, never vodka) "
        f"{ALCOHOL_G:.2f} g to reach 100.00 g. Swirl, cap, label name and date."
    )
    lines.append(
        "3. Macerate 4 weeks cool and dark, swirling weekly, then cure "
        "2 weeks undisturbed. Green cardamom opening, powdery iris heart, "
        "creamy sandalwood-leather drydown."
    )
    lines.append(
        "Safety: flammable, ventilate, keep from eyes, broken skin and "
        "children; follow supplier IFRA limits. Patch-test 1 spray on the "
        "inner forearm, wait 48 hours; stop if red or itchy."
    )
    return "\n".join(lines) + "\n"


def check(card):
    oils = round(sum(tier_total(items) for _, items in TIERS), 2)
    assert oils == 18.00, oils
    assert round(oils + ALCOHOL_G, 2) == 100.00
    assert 1 <= len(card.strip()) <= 1000, len(card.strip())
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambrox",
                 "leather", "papyrus", "cedar"):
        assert note in card.lower(), note
    assert "Patch-test" in card and "Macerate 4 weeks" in card


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/output/entry.txt")
    args = ap.parse_args()
    card = build_card()
    check(card)
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(card, encoding="utf-8")


if __name__ == "__main__":
    main()
