#!/usr/bin/env python3
"""Rafraichit les metadonnees de data/models.json depuis l'API Hugging Face.

Usage:
  python3 scripts/check_updates.py          # met a jour telechargements/likes/dates
  python3 scripts/check_updates.py --check  # verifie seulement que les depots existent encore

Aucune dependance externe : uniquement la bibliotheque standard.
"""
import argparse
import json
import os
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "models.json")
API = "https://huggingface.co/api/models/"


def fetch(model_id):
    req = urllib.request.Request(API + model_id, headers={"User-Agent": "frontier-open-weights-index"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.load(r)
    return {
        "dl": d.get("downloads"),
        "likes": d.get("likes"),
        "created": str(d.get("createdAt"))[:10],
        "lic": (d.get("cardData") or {}).get("license"),
        "params": (d.get("safetensors") or {}).get("total"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verifier l'existence des depots seulement")
    args = ap.parse_args()

    with open(DATA, encoding="utf-8") as fh:
        data = json.load(fh)

    dead, changed, checked = [], [], 0
    for fam in data["families"]:
        entries = []
        for slot in ("official",):
            if fam.get(slot):
                entries.append((f"{fam['name']} / {slot}", fam[slot], fam["repo"]))
        for q in fam.get("quants", []):
            entries.append((f"{fam['name']} / quant", q, q["id"]))
        for v in fam.get("variants", []):
            entries.append((f"{fam['name']} / variante", v, v["repo"]))

        for label, obj, model_id in entries:
            checked += 1
            try:
                fresh = fetch(model_id)
            except Exception as exc:  # 404, 401 (gated), reseau
                dead.append((label, model_id, str(exc)[:70]))
                continue
            for key in ("dl", "likes", "created", "lic"):
                if fresh.get(key) is not None and obj.get(key) != fresh[key]:
                    if key in ("dl", "likes"):
                        changed.append((label, model_id, key, obj.get(key), fresh[key]))
                    obj[key] = fresh[key]
            if fresh.get("params"):
                obj["params"] = fresh["params"]

    print(f"{checked} depots verifies")
    if changed and not args.check:
        print("\nCompteurs mis a jour :")
        for label, model_id, key, before, after in sorted(changed, key=lambda x: -(x[4] or 0))[:25]:
            print(f"  {model_id:70} {key}: {before} -> {after}")
    if dead:
        print("\nDepots indisponibles (supprimes, renommes ou soumis a autorisation) :")
        for label, model_id, err in dead:
            print(f"  [{label}] {model_id} : {err}")
    else:
        print("Aucun lien mort.")

    if not args.check:
        with open(DATA, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
        print(f"\n{DATA} mis a jour.")

    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main())
