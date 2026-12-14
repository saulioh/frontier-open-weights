#!/usr/bin/env python3
"""Rafraichit les metadonnees de data/models.json depuis l'API Hugging Face.

Usage:
  python3 scripts/check_updates.py          # met a jour telechargements/likes/dates
  python3 scripts/check_updates.py --check  # verifie seulement que les depots existent encore

Aucune dependance externe : uniquement la bibliotheque standard.

Un HTTP 429 (limite de debit de l'API) n'est PAS un lien mort : le depot est reporte dans une
section distincte et n'affecte pas le code de sortie. Le script patiente 0,12 s entre deux
requetes ; espacez les executions si l'API limite malgre tout.
"""
import argparse
import json
import os
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "models.json")
API = "https://huggingface.co/api/models/"
DELAY = 0.12


def fetch(model_id):
    req = urllib.request.Request(API + model_id, headers={"User-Agent": "open-weights-index"})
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

    dead, changed, limited, checked = [], [], [], 0
    for fam in data["families"]:
        entries = []
        if fam.get("official"):
            entries.append((f"{fam['name']} / official", fam["official"], fam["repo"]))
        for q in fam.get("quants", []):
            entries.append((f"{fam['name']} / quant", q, q["id"]))
        for v in fam.get("variants", []):
            entries.append((f"{fam['name']} / variante", v, v["repo"]))

        for label, obj, model_id in entries:
            checked += 1
            time.sleep(DELAY)
            try:
                fresh = fetch(model_id)
            except Exception as exc:  # 404, 401 (acces restreint), 429 (limite de debit), reseau
                msg = str(exc)
                if "429" in msg or "Too Many Requests" in msg:
                    limited.append((label, model_id))
                else:
                    dead.append((label, model_id, msg[:70]))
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
    if limited:
        print(f"\n{len(limited)} depots non verifies (limite de debit de l'API, HTTP 429) — relancez plus tard :")
        for label, model_id in limited[:10]:
            print(f"  [{label}] {model_id}")
    if dead:
        print("\nDepots indisponibles (supprimes, renommes ou acces restreint) :")
        for label, model_id, err in dead:
            print(f"  [{label}] {model_id} : {err}")
    elif not limited:
        print("Aucun lien mort.")

    if not args.check:
        with open(DATA, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
        print(f"\n{DATA} mis a jour.")

    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main())
