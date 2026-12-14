#!/usr/bin/env python3
"""Resout un identifiant de depot Hugging Face depuis data/models.json.

Usage: python3 scripts/resolve.py <famille> [variante]
  variante : "officiel" (defaut) ou l'identifiant d'un depot de quants / d'une variante
"""
import json
import os
import sys

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "models.json")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    family, variant = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "officiel")
    with open(DATA, encoding="utf-8") as fh:
        data = json.load(fh)
    fam = next((f for f in data["families"] if f["key"] == family), None)
    if fam is None:
        keys = ", ".join(f["key"] for f in data["families"])
        print(f"famille inconnue : {family}\nconnues : {keys}", file=sys.stderr)
        return 1
    if variant in ("officiel", "official", ""):
        print(fam["repo"])
        return 0
    known = [q["id"] for q in fam.get("quants", [])] + [v["repo"] for v in fam.get("variants", [])]
    if variant not in known:
        print(f"variante inconnue pour {family} : {variant}\nconnues : " + ", ".join(known), file=sys.stderr)
        return 1
    print(variant)
    return 0


if __name__ == "__main__":
    sys.exit(main())
