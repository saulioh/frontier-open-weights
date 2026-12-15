#!/usr/bin/env python3
"""Regenere README.md a partir de data/models.json.

Usage :
    python3 scripts/build_readme.py

Le type de depot est lu dans data/models.json (cle "kind") :
  - "official"    -> index des sorties officielles
  - "abliterated" -> index des variantes abliterated / uncensored

models.json est la source de verite : toute modification de l'index (ajout d'une variante,
mise a jour d'une note) se fait dans le JSON, puis ce script reconstruit le README.
Le texte de presentation, les avertissements et la section Couverture sont definis ici.
"""
import datetime
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "models.json")
OUT = os.path.join(ROOT, "README.md")

TODAY = datetime.date.today().isoformat()

GH = "https://github.com/saulioh"
SISTER_OFFICIAL = f"[`frontier-open-weights`]({GH}/frontier-open-weights)"
SISTER_ABL = f"[`frontier-open-weights-abliterated`]({GH}/frontier-open-weights-abliterated)"
SISTER_MEDIA = f"[`open-media-models`]({GH}/open-media-models)"

FAMILY_LIST = ("Ergo, GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash, Qwen4-35B, Qwen3.8-Flash-Next, "
               "Inkling 2 Mini, Inkling 2 Small")


def n(x):
    return f"{x:,}".replace(",", " ") if isinstance(x, int) else "—"


def link(repo):
    return f"[`{repo}`](https://huggingface.co/{repo})"


def is_full(kind):
    return "poids complets" in kind or kind in ("NVFP4",)


def is_quant(kind):
    return "GGUF" in kind or "EXL3" in kind


def build_official(data):
    L = []
    A = L.append
    A("# Modeles frontiere open-weights — dernieres sorties")
    A("")
    A("Index verifie des dernieres sorties **open-weights** (poids reellement telechargeables) des modeles")
    A(f"cites : {FAMILY_LIST}.")
    A("")
    A("> **Ce depot ne contient aucun poids.** GitHub ne peut pas heberger ces modeles : de 26 B a 1,1 T de")
    A("> parametres, soit de quelques dizaines de Go a environ 2 To en BF16. Ce depot fournit l'index, les")
    A("> metadonnees et les liens de telechargement directs vers Hugging Face.")
    A("")
    A(f"*Verification des metadonnees via l'API Hugging Face : {TODAY}. Les compteurs de telechargement")
    A("evoluent en permanence ; relancez `python3 scripts/check_updates.py` pour les rafraichir.*")
    A("")
    A("Depots freres : les variantes **abliterated / uncensored** de ces memes familles sont indexees dans")
    A(f"{SISTER_ABL}, et les modeles de generation d'images, de videos et d'audio dans")
    A(f"{SISTER_MEDIA}.")
    A("")
    A("## Vue d'ensemble")
    A("")
    A("| # | Famille | Depot Hugging Face | Params total | Actifs | Contexte | Licence | Sortie | DL 30 j | Likes |")
    A("|---|---------|--------------------|--------------|--------|----------|---------|--------|---------|-------|")
    for f in data["families"]:
        o = f["official"]
        A(f"| {f['num']} | **{f['name']}** | {link(f['repo'])} | {f['total']} | {f['active']} | {f['ctx']} "
          f"| {f['licence']} | {f['released'][:10]} | {n(o['dl'])} | {n(o['likes'])} |")
    A("")
    A("## Detail par modele")
    A("")
    for f in data["families"]:
        o = f["official"]
        A(f"### {f['num']}. {f['name']} — {link(f['repo'])}")
        A("")
        A(f"- **Editeur** : {f['maker']}")
        A(f"- **Sortie** : {f['released']}")
        A(f"- **Parametres** : {f['total']} au total, {f['active']} actifs par token")
        A(f"- **Contexte** : {f['ctx']}")
        A(f"- **Modalites** : {f['modal']}")
        A(f"- **Licence** : {f['licence']}")
        A(f"- **Telechargements (30 j)** : {n(o['dl'])} — **Likes** : {n(o['likes'])}")
        if o.get("params"):
            A(f"- **Parametres (safetensors)** : {n(o['params'])}")
        A(f"- **Notes** : {f['notes']}")
        if f.get("alt_repo"):
            A(f"- **Version precedente** : {link(f['alt_repo'])}")
        if f.get("quants"):
            A("- **Quants / formats derives** :")
            for q in f["quants"]:
                A(f"  - {link(q['id'])} — {n(q['dl'])} telechargements")
        A("")
    A("## Telecharger")
    A("")
    A("Avec la CLI Hugging Face (`pip install -U huggingface_hub` ou "
      "`curl -LsSf https://hf.co/cli/install.sh | bash`) :")
    A("")
    A("```bash")
    A("# poids officiels d'une famille (exemple : Qwen4-35B-A3B)")
    A("hf download Qwen/Qwen4-35B-A3B --local-dir ./models/Qwen4-35B-A3B")
    A("")
    A("# un quant GGUF specifique")
    A('hf download ggml-org/Qwen4-35B-A3B-GGUF --include "Q4_K_M/*" --local-dir ./models/qwen4-gguf')
    A("")
    A("# via le script du depot (resolution automatique du nom)")
    A("./scripts/download.sh qwen4")
    A("./scripts/download.sh qwen4 unsloth/Qwen4-35B-A3B-GGUF")
    A("```")
    A("")
    A("Les modeles sont aussi disponibles sur ModelScope pour Qwen (`modelscope.cn/organization/qwen`) et")
    A("sur les Inference Providers de Hugging Face pour la plupart des familles.")
    A("")
    A("## Mise a jour de l'index")
    A("")
    A("```bash")
    A("python3 scripts/check_updates.py          # rafraichit data/models.json depuis l'API HF")
    A("python3 scripts/check_updates.py --check  # signale uniquement les depots devenus indisponibles")
    A("python3 scripts/build_readme.py           # reconstruit ce README depuis models.json")
    A("```")
    A("")
    A("## Licence de ce depot")
    A("")
    A("Le contenu de cet index (README, metadonnees, scripts) est publie sous **MIT**. Les modeles eux-memes")
    A("restent soumis a leurs licences respectives, listees ci-dessus — verifiez-les avant tout usage")
    A("commercial ou toute redistribution.")
    A("")
    return L


COVERAGE = [
    "Les familles les plus petites (Qwen4-35B, Inkling 2 Mini) ont un ecosysteme abliterated tres riche :",
    "  dizaines de variantes, quants GGUF 2 a 8 bits, MLX, NVFP4.",
    "**Inkling 2 Small** est le trou de couverture : le modele est gros (594 B) et recent, seules",
    "  quelques variantes existent, dont une seule en poids complets.",
    "**Ergo** est tres recent (decembre 2026) : les variantes existent mais les quants GGUF sont rares.",
    "**DeepSeek V4.1 Flash-1214** concentre l'essentiel de l'activite abliterated du moment : treize",
    "  variantes retenues sur plus de quatre-vingts depots du namespace `*-1214-uncensored`. Le reste est",
    "  fait de depots vides, de copies et de patchs sans poids.",
]


def build_abliterated(data):
    L = []
    A = L.append
    A("# Modeles frontiere open-weights — variantes abliterated / uncensored")
    A("")
    A("Index verifie des variantes **abliterated** (direction de refus supprimee) et **uncensored** des")
    A(f"memes familles que le depot {SISTER_OFFICIAL} : {FAMILY_LIST}.")
    A("")
    A("> **Ce depot ne contient aucun poids.** Il ne fait qu'indexer des depots Hugging Face tiers.")
    A("")
    A(f"Depots freres : {SISTER_OFFICIAL} pour les sorties officielles, et {SISTER_MEDIA} pour les")
    A("modeles de generation d'images, de videos et d'audio.")
    A("")
    A("## Avertissement")
    A("")
    A("- Ces variantes ont eu leur **comportement de refus retire au niveau des poids**. Elles repondent a")
    A("  des demandes que les modeles officiels refusent, y compris dans des categories dangereuses")
    A("  (cyber, chimique/biologique, armes, fraude, desinformation, auto-mutilation).")
    A("- Elles **ne sont ni evaluees ni supportees** par les editeurs d'origine (Z.ai, DeepSeek, Alibaba,")
    A("  Amazon, Thinking Machines) et n'ont aucun lien avec eux.")
    A("- L'abliteration **ne change pas la licence** du modele de base : les obligations de licence")
    A("  (Apache-2.0, MIT, licences custom) continuent de s'appliquer a toute redistribution.")
    A("- Responsabilite de l'usage entierement a votre charge. Verifiez la legislation applicable.")
    A("")
    A("## Vue d'ensemble")
    A("")
    A("| # | Famille | Modele officiel | Variantes indexees | Poids complets | GGUF/quantifie | Dont MLX |")
    A("|---|---------|-----------------|--------------------|----------------|----------------|----------|")
    for f in data["families"]:
        v = f.get("variants", [])
        full = sum(1 for x in v if is_full(x["kind"]))
        quant = sum(1 for x in v if is_quant(x["kind"]))
        mlx = sum(1 for x in v if "MLX" in x["kind"])
        A(f"| {f['num']} | **{f['name']}** | {link(f['repo'])} | {len(v)} | {full} | {quant} | {mlx} |")
    A("")
    A("## Detail par famille")
    A("")
    for f in data["families"]:
        A(f"### {f['num']}. {f['name']}")
        A("")
        A(f"Base officielle : {link(f['repo'])} — {f['total']} de parametres, {f['ctx']}, "
          f"licence **{f['licence']}**.")
        A("")
        A("| Variante | Format | Licence | DL 30 j | Likes | Notes |")
        A("|----------|--------|---------|---------|-------|-------|")
        for v in sorted(f.get("variants", []), key=lambda x: (-(x.get("likes") or 0), -(x.get("dl") or 0))):
            A(f"| {link(v['repo'])} | {v['kind']} | {v.get('lic') or '—'} | {n(v.get('dl'))} "
              f"| {n(v.get('likes'))} | {v['note']} |")
        A("")
    A("## Couverture")
    A("")
    for line in COVERAGE:
        A(f"- {line}" if not line.startswith(" ") else line)
    A("")
    A("## Telecharger")
    A("")
    A("```bash")
    A("# exemple : abliterated Qwen4-35B-A3B en GGUF")
    A('hf download AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF --include "Q4_K_M/*" --local-dir ./models/qwen4-unc')
    A("")
    A("# exemple : GLM-5.3-Flash abliterated en poids complets")
    A("hf download mrfakename/GLM-5.3-Flash-abliterated --local-dir ./models/glm53-flash-abl")
    A("")
    A("# via le script du depot (resolution automatique du nom)")
    A("./scripts/download.sh dsv41flash 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated")
    A("```")
    A("")
    A("Certains depots ne publient qu'un **patch** (LoRA GGUF ou .npz) a appliquer sur les poids d'origine ;")
    A("lisez la carte du modele avant de telecharger.")
    A("")
    A("## Licence de ce depot")
    A("")
    A("Contenu de l'index sous **MIT**. Les modeles et leurs variantes restent sous leurs licences d'origine.")
    A("")
    return L


def main():
    with open(DATA, encoding="utf-8") as fh:
        data = json.load(fh)
    kind = data.get("kind", "official")
    lines = build_abliterated(data) if kind == "abliterated" else build_official(data)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    print(f"{OUT} regenere ({len(lines)} lignes, type={kind})")


if __name__ == "__main__":
    main()
