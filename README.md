# Modeles frontiere open-weights — dernieres sorties

Index verifie des dernieres sorties **open-weights** (poids reellement telechargeables) des modeles
cites : Ergo, GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash, Qwen4-35B, Qwen3.8-Flash-Next, Inkling 2 Mini, Inkling 2 Small.

> **Ce depot ne contient aucun poids.** GitHub ne peut pas heberger ces modeles : de 26 B a 1,1 T de
> parametres, soit de quelques dizaines de Go a environ 2 To en BF16. Ce depot fournit l'index, les
> metadonnees et les liens de telechargement directs vers Hugging Face.

*Verification des metadonnees via l'API Hugging Face : 2026-12-15. Les compteurs de telechargement
evoluent en permanence ; relancez `python3 scripts/check_updates.py` pour les rafraichir.*

Depots freres : les variantes **abliterated / uncensored** de ces memes familles sont indexees dans
[`frontier-open-weights-abliterated`](https://github.com/saulioh/frontier-open-weights-abliterated), et les modeles de generation d'images, de videos et d'audio dans
[`open-media-models`](https://github.com/saulioh/open-media-models).

## Vue d'ensemble

| # | Famille | Depot Hugging Face | Params total | Actifs | Contexte | Licence | Sortie | DL 30 j | Likes |
|---|---------|--------------------|--------------|--------|----------|---------|--------|---------|-------|
| 1 | **Ergo** | [`Amazon-FMR/Ergo`](https://huggingface.co/Amazon-FMR/Ergo) | 1,1 T | 55 B | 1 M tokens | Amazon Ergo Open-Weights License (custom) | 2026-12-01 | 54 345 | 3 143 |
| 2 | **GLM-5.3** | [`zai-org/GLM-5.3`](https://huggingface.co/zai-org/GLM-5.3) | 753 B | — | 1 M tokens | GLM-5.3 (licence custom Z.ai) | 2026-08-27 | 586 260 | 2 606 |
| 3 | **GLM-5.3-Flash** | [`zai-org/GLM-5.3-Flash`](https://huggingface.co/zai-org/GLM-5.3-Flash) | 320 B | 18 B | 1 M tokens | MIT | 2026-08-26 | 4 478 682 | 3 315 |
| 4 | **DeepSeek V4.1 Flash** | [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 552 B (763 B avec Engram/MTP) | 8 B en entree / 16 B en sortie | 1 M tokens (sortie recommandee : au moins 256 K tokens) | MIT | 2026-12-14 | 0 | 1 604 |
| 5 | **Qwen4-35B** | [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 35 B + 20,5 B PLE (56,8 B) | ~3,8 B | 1 M tokens | Apache-2.0 | 2026-12-04 | 313 071 | 9 512 |
| 6 | **Qwen3.8-Flash-Next** | [`Qwen/Qwen3.8-Flash-Next`](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 125 B + 51 B n-gram (180 B) | 6 B | 1 M tokens | Qwen (licence custom, voir la carte du modele) | 2026-08-26 | 411 232 | 7 389 |
| 7 | **Inkling 2 Mini** | [`thinkingmachines/Inkling-2-Mini`](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | 26,4 B | 5,4 B (3,1 B uniques) | 1 M tokens | Apache-2.0 | 2026-11-20 | 486 022 | 4 399 |
| 8 | **Inkling 2 Small** | [`thinkingmachines/Inkling-2-Small`](https://huggingface.co/thinkingmachines/Inkling-2-Small) | 594 B | — | 1 M tokens | Apache-2.0 | 2026-11-12 | 240 551 | 744 |

## Detail par modele

### 1. Ergo — [`Amazon-FMR/Ergo`](https://huggingface.co/Amazon-FMR/Ergo)

- **Editeur** : Amazon Frontier Model Research (Amazon FMR)
- **Sortie** : 2026-12-01
- **Parametres** : 1,1 T au total, 55 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte
- **Licence** : Amazon Ergo Open-Weights License (custom)
- **Telechargements (30 j)** : 54 345 — **Likes** : 3 143
- **Parametres (safetensors)** : 1 105 550 933 760
- **Notes** : MoE 256 experts/couche. Premier modele frontiere open-weights d'Amazon, cible software engineering et workflows agentiques. Servi aussi sur Amazon Bedrock.
- **Quants / formats derives** :
  - [`antirez/ergo-gguf`](https://huggingface.co/antirez/ergo-gguf) — 241 248 telechargements
  - [`ggml-org/Ergo-GGUF`](https://huggingface.co/ggml-org/Ergo-GGUF) — 38 804 telechargements

### 2. GLM-5.3 — [`zai-org/GLM-5.3`](https://huggingface.co/zai-org/GLM-5.3)

- **Editeur** : Z.ai (Zhipu AI)
- **Sortie** : 2026-08-27
- **Parametres** : 753 B au total, — actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte
- **Licence** : GLM-5.3 (licence custom Z.ai)
- **Telechargements (30 j)** : 586 260 — **Likes** : 2 606
- **Parametres (safetensors)** : 753 329 940 480
- **Notes** : MoE 753 B, meme base que GLM-5.2 (les gains viennent du post-training). SOTA open-weights en coding ; capacites cyber emergentes. Poids BF16 et FP8.
- **Quants / formats derives** :
  - [`unsloth/GLM-5.3-GGUF`](https://huggingface.co/unsloth/GLM-5.3-GGUF) — 412 387 telechargements

### 3. GLM-5.3-Flash — [`zai-org/GLM-5.3-Flash`](https://huggingface.co/zai-org/GLM-5.3-Flash)

- **Editeur** : Z.ai (Zhipu AI)
- **Sortie** : 2026-08-26
- **Parametres** : 320 B au total, 18 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image, video
- **Licence** : MIT
- **Telechargements (30 j)** : 4 478 682 — **Likes** : 3 315
- **Parametres (safetensors)** : 321 323 031 390
- **Notes** : Premier modele nativement multimodal de la serie GLM-5. Attention hybride sparse + lineaire (3,0x moins de calcul d'attention, 4,4x moins de KV cache que GLM-5.3), Manifold-Constrained Hyper-Connections. Teste anonymement sous le nom ox-alpha.
- **Quants / formats derives** :
  - [`unsloth/GLM-5.3-Flash-GGUF`](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF) — 896 170 telechargements
  - [`peasantsmith/GLM-5.3-Flash-Maya-GGUF`](https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF) — 2 421 620 telechargements
  - [`zai-org/GLM-5.3-Flash-BF16`](https://huggingface.co/zai-org/GLM-5.3-Flash-BF16) — 59 918 telechargements

### 4. DeepSeek V4.1 Flash — [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)

- **Editeur** : DeepSeek
- **Sortie** : 2026-12-14 (snapshot 1214 ; 1017 le 17/10/2026, version initiale le 10/09/2026)
- **Parametres** : 552 B (763 B avec Engram/MTP) au total, 8 B en entree / 16 B en sortie actifs par token
- **Contexte** : 1 M tokens (sortie recommandee : au moins 256 K tokens)
- **Modalites** : texte, image
- **Licence** : MIT
- **Telechargements (30 j)** : 0 — **Likes** : 1 604
- **Parametres (safetensors)** : 763 205 315 794
- **Notes** : Dernier cru du Flash V4.1 (12/12/2026, annonce le 14/12 a 12:28 UTC). Premier modele de l'architecture Causal Encoder-Decoder (CED) de DeepSeek : MoE 384 experts top-6 + 1 partage, Hyper-Connections 4 canaux, attention sparse CSA2, memoire n-gram Engram, tete speculative DSpark, KV cache compresse a ~1/4 de la generation Flash precedente. 1214 introduit l'appel d'outils en parallele, ce qui coupe le nombre d'aller-retours et le temps de tache de bout en bout a longueur de sortie quasi identique. Gains annonces sur 1017 : Terminal-Bench 4.1 39,2 -> 61,1 ; Terminal-Bench Science 0.1 11,3 -> 46,5 ; SWE-sweep 4,9 -> 13,1 ; OSWorld V2.1 74,9 -> 83,3 ; THU-ResearchMath 42,7 -> 65,7. L'ID d'API et les tarifs restent inchanges.
- **Version precedente** : [`deepseek-ai/DeepSeek-V4.1-Flash-1017`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **Quants / formats derives** :
  - [`unsloth/DeepSeek-V4.1-Flash-1214-GGUF`](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF) — 0 telechargements
  - [`AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF`](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF) — 0 telechargements
  - [`mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp`](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp) — 0 telechargements
  - [`PixelML/DeepSeek-V4.1-Flash-1214-EXL3-3bpw`](https://huggingface.co/PixelML/DeepSeek-V4.1-Flash-1214-EXL3-3bpw) — 0 telechargements
  - [`mondk/DeepSeek-V4.1-Flash-1214-NVFP4`](https://huggingface.co/mondk/DeepSeek-V4.1-Flash-1214-NVFP4) — 0 telechargements
  - [`local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF`](https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF) — 0 telechargements
  - [`peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF`](https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF) — 0 telechargements

### 5. Qwen4-35B — [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B)

- **Editeur** : Alibaba Qwen Team
- **Sortie** : 2026-12-04
- **Parametres** : 35 B + 20,5 B PLE (56,8 B) au total, ~3,8 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image, video
- **Licence** : Apache-2.0
- **Telechargements (30 j)** : 313 071 — **Likes** : 9 512
- **Parametres (safetensors)** : 56 823 261 843
- **Notes** : MoE multimodal 256 experts routes, architecture hybride Gated DeltaNet + Qwen Sparse Attention (QSA) + n-gram embeddings. Tourne sur un seul GPU quantifie ; comparable a Qwen3.8-Flash-Next pour ~1/3 de la taille.
- **Quants / formats derives** :
  - [`ggml-org/Qwen4-35B-A3B-GGUF`](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) — 1 635 729 telechargements
  - [`unsloth/Qwen4-35B-A3B-GGUF`](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) — 30 442 817 telechargements

### 6. Qwen3.8-Flash-Next — [`Qwen/Qwen3.8-Flash-Next`](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

- **Editeur** : Alibaba Qwen Team
- **Sortie** : 2026-08-26
- **Parametres** : 125 B + 51 B n-gram (180 B) au total, 6 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : Qwen (licence custom, voir la carte du modele)
- **Telechargements (30 j)** : 411 232 — **Likes** : 7 389
- **Parametres (safetensors)** : 179 999 981 459
- **Notes** : Apercu architectural de la generation suivante, repris en production par Qwen4. Cout d'entrainement ~1/9 de Qwen3.7-Plus pour de meilleures capacites coding/bureau.
- **Quants / formats derives** :
  - [`ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) — 8 326 217 telechargements

### 7. Inkling 2 Mini — [`thinkingmachines/Inkling-2-Mini`](https://huggingface.co/thinkingmachines/Inkling-2-Mini)

- **Editeur** : Thinking Machines Lab
- **Sortie** : 2026-11-20
- **Parametres** : 26,4 B au total, 5,4 B (3,1 B uniques) actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : Apache-2.0
- **Telechargements (30 j)** : 486 022 — **Likes** : 4 399
- **Parametres (safetensors)** : 26 388 646 440
- **Notes** : Transformer 'looped' : les 12 couches centrales sont rejouees 3x (48 passes de couche pour 24 couches de poids), 8 experts sur 128 par couche. Tourne sur un seul GPU consumer / MacBook. Quants NVFP4 et MXFP8 natifs + draft DSpark.
- **Quants / formats derives** :
  - [`ggml-org/Inkling-2-Mini-GGUF`](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF) — 1 259 416 telechargements
  - [`unsloth/Inkling-2-Mini-GGUF`](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) — 8 487 840 telechargements
  - [`lmstudio-community/Inkling-2-Mini-MLX-4bit`](https://huggingface.co/lmstudio-community/Inkling-2-Mini-MLX-4bit) — 1 558 952 telechargements

### 8. Inkling 2 Small — [`thinkingmachines/Inkling-2-Small`](https://huggingface.co/thinkingmachines/Inkling-2-Small)

- **Editeur** : Thinking Machines Lab
- **Sortie** : 2026-11-12
- **Parametres** : 594 B au total, — actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : Apache-2.0
- **Telechargements (30 j)** : 240 551 — **Likes** : 744
- **Parametres (safetensors)** : 594 050 672 720
- **Notes** : Gros MoE agentique (384 experts par couche, 48 passes de couche par token), Block Attention Residuals + attention hybride locale/globale. Cible : coding agentique, raisonnement visuel, travail documentaire.
- **Quants / formats derives** :
  - [`thinkingmachines/Inkling-2-Small-MXFP8`](https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8) — 6 496 telechargements
  - [`mlx-community/Inkling-2-Small-4bit`](https://huggingface.co/mlx-community/Inkling-2-Small-4bit) — 1 159 telechargements

## Telecharger

Avec la CLI Hugging Face (`pip install -U huggingface_hub` ou `curl -LsSf https://hf.co/cli/install.sh | bash`) :

```bash
# poids officiels d'une famille (exemple : Qwen4-35B-A3B)
hf download Qwen/Qwen4-35B-A3B --local-dir ./models/Qwen4-35B-A3B

# un quant GGUF specifique
hf download ggml-org/Qwen4-35B-A3B-GGUF --include "Q4_K_M/*" --local-dir ./models/qwen4-gguf

# via le script du depot (resolution automatique du nom)
./scripts/download.sh qwen4
./scripts/download.sh qwen4 unsloth/Qwen4-35B-A3B-GGUF
```

Les modeles sont aussi disponibles sur ModelScope pour Qwen (`modelscope.cn/organization/qwen`) et
sur les Inference Providers de Hugging Face pour la plupart des familles.

## Mise a jour de l'index

```bash
python3 scripts/check_updates.py          # rafraichit data/models.json depuis l'API HF
python3 scripts/check_updates.py --check  # signale uniquement les depots devenus indisponibles
python3 scripts/build_readme.py           # reconstruit ce README depuis models.json
```

## Licence de ce depot

Le contenu de cet index (README, metadonnees, scripts) est publie sous **MIT**. Les modeles eux-memes
restent soumis a leurs licences respectives, listees ci-dessus — verifiez-les avant tout usage
commercial ou toute redistribution.
