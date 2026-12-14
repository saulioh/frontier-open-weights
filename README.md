# Modeles frontiere open-weights — dernieres sorties

Index verifie des dernieres sorties **open-weights** (poids reellement telechargeables) des modeles
cites : Ergo, GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash, Qwen4-35B, Qwen3.8-Flash-Next,
Inkling 2 Mini et Inkling 2 Small.

> **Ce depot ne contient aucun poids.** GitHub ne peut pas heberger ces modeles : de 26 B a 1,1 T de
> parametres, soit de quelques dizaines de Go a environ 2 To en BF16. Ce depot fournit l'index, les
> metadonnees et les liens de telechargement directs vers Hugging Face.

*Verification des metadonnees via l'API Hugging Face : 2026-12-14. Les compteurs de telechargement
evoluent en permanence ; relancez `python3 scripts/check_updates.py` pour les rafraichir.*

Depot jumeau : les variantes **abliterated / uncensored** de ces memes familles sont indexees dans
[`frontier-open-weights-abliterated`](https://github.com/saulioh/frontier-open-weights-abliterated).

## Vue d'ensemble

| # | Famille | Depot Hugging Face | Params total | Actifs | Contexte | Licence | Sortie | DL 30 j | Likes |
|---|---------|--------------------|--------------|--------|----------|---------|--------|---------|-------|
| 1 | **Ergo** | [`Amazon-FMR/Ergo`](https://huggingface.co/Amazon-FMR/Ergo) | 1,1 T | 55 B | 1 M tokens | Amazon Ergo Open-Weights License (custom) | 2026-12-01 | 51 784 | 3 136 |
| 2 | **GLM-5.3** | [`zai-org/GLM-5.3`](https://huggingface.co/zai-org/GLM-5.3) | 753 B | — | 1 M tokens | GLM-5.3 (licence custom Z.ai) | 2026-08-27 | 584 755 | 2 598 |
| 3 | **GLM-5.3-Flash** | [`zai-org/GLM-5.3-Flash`](https://huggingface.co/zai-org/GLM-5.3-Flash) | 320 B | 18 B | 1 M tokens | MIT | 2026-08-26 | 4 667 964 | 3 315 |
| 4 | **DeepSeek V4.1 Flash** | [`deepseek-ai/DeepSeek-V4.1-Flash-1017`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | 552 B (763 B avec Engram/MTP) | 8 B en entree / 16 B en sortie | 1 M tokens | MIT | 2026-10-17 | 508 849 | 5 908 |
| 5 | **Qwen4-35B** | [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 35 B + 20,5 B PLE (56,8 B) | ~3,8 B | 1 M tokens | Apache-2.0 | 2026-12-04 | 290 818 | 9 280 |
| 6 | **Qwen3.8-Flash-Next** | [`Qwen/Qwen3.8-Flash-Next`](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 125 B + 51 B n-gram (180 B) | 6 B | 1 M tokens | Qwen (licence custom, voir la carte du modele) | 2026-08-26 | 463 369 | 7 387 |
| 7 | **Inkling 2 Mini** | [`thinkingmachines/Inkling-2-Mini`](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | 26,4 B | 5,4 B (3,1 B uniques) | 1 M tokens | Apache-2.0 | 2026-11-20 | 468 384 | 4 372 |
| 8 | **Inkling 2 Small** | [`thinkingmachines/Inkling-2-Small`](https://huggingface.co/thinkingmachines/Inkling-2-Small) | 594 B | — | 1 M tokens | Apache-2.0 | 2026-11-12 | 238 404 | 740 |

## Detail par modele

### 1. Ergo — [`Amazon-FMR/Ergo`](https://huggingface.co/Amazon-FMR/Ergo)

- **Editeur** : Amazon Frontier Model Research (Amazon FMR)
- **Sortie** : 2026-12-01
- **Parametres** : 1,1 T au total, 55 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte
- **Licence** : Amazon Ergo Open-Weights License (custom)
- **Telechargements (30 j)** : 51 784 — **Likes** : 3 136
- **Parametres (safetensors)** : 1 105 550 933 760
- **Notes** : MoE 256 experts/couche. Premier modele frontiere open-weights d'Amazon, cible software engineering et workflows agentiques. Servi aussi sur Amazon Bedrock.
- **Quants / formats derives** :
  - [`antirez/ergo-gguf`](https://huggingface.co/antirez/ergo-gguf) — 240 950 telechargements
  - [`ggml-org/Ergo-GGUF`](https://huggingface.co/ggml-org/Ergo-GGUF) — 36 173 telechargements

### 2. GLM-5.3 — [`zai-org/GLM-5.3`](https://huggingface.co/zai-org/GLM-5.3)

- **Editeur** : Z.ai (Zhipu AI)
- **Sortie** : 2026-08-27
- **Parametres** : 753 B au total, — actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte
- **Licence** : GLM-5.3 (licence custom Z.ai)
- **Telechargements (30 j)** : 584 755 — **Likes** : 2 598
- **Parametres (safetensors)** : 753 329 940 480
- **Notes** : MoE 753 B, meme base que GLM-5.2 (les gains viennent du post-training). SOTA open-weights en coding ; capacites cyber emergentes. Poids BF16 et FP8.
- **Quants / formats derives** :
  - [`unsloth/GLM-5.3-GGUF`](https://huggingface.co/unsloth/GLM-5.3-GGUF) — 405 966 telechargements

### 3. GLM-5.3-Flash — [`zai-org/GLM-5.3-Flash`](https://huggingface.co/zai-org/GLM-5.3-Flash)

- **Editeur** : Z.ai (Zhipu AI)
- **Sortie** : 2026-08-26
- **Parametres** : 320 B au total, 18 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image, video
- **Licence** : MIT
- **Telechargements (30 j)** : 4 667 964 — **Likes** : 3 315
- **Parametres (safetensors)** : 321 323 031 390
- **Notes** : Premier modele nativement multimodal de la serie GLM-5. Attention hybride sparse + lineaire (3,0x moins de calcul d'attention, 4,4x moins de KV cache que GLM-5.3), Manifold-Constrained Hyper-Connections. Teste anonymement sous le nom ox-alpha.
- **Quants / formats derives** :
  - [`unsloth/GLM-5.3-Flash-GGUF`](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF) — 882 092 telechargements
  - [`peasantsmith/GLM-5.3-Flash-Maya-GGUF`](https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF) — 2 388 231 telechargements
  - [`zai-org/GLM-5.3-Flash-BF16`](https://huggingface.co/zai-org/GLM-5.3-Flash-BF16) — 57 992 telechargements

### 4. DeepSeek V4.1 Flash — [`deepseek-ai/DeepSeek-V4.1-Flash-1017`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)

- **Editeur** : DeepSeek
- **Sortie** : 2026-10-17 (snapshot 1017 ; version initiale 2026-09-10)
- **Parametres** : 552 B (763 B avec Engram/MTP) au total, 8 B en entree / 16 B en sortie actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : MIT
- **Telechargements (30 j)** : 508 849 — **Likes** : 5 908
- **Parametres (safetensors)** : 763 205 315 794
- **Notes** : Premier modele de l'architecture Causal Encoder-Decoder (CED) de DeepSeek. MoE 384 experts top-6 + 1 partage, Hyper-Connections 4 canaux, attention sparse CSA2, memoire n-gram Engram, tete speculative DSpark. KV cache compresse a ~1/4 de la gen Flash precedente.
- **Version initiale** : [`deepseek-ai/DeepSeek-V4.1-Flash`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- **Quants / formats derives** :
  - [`unsloth/DeepSeek-V4.1-Flash-1017-GGUF`](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF) — 742 170 telechargements
  - [`ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF`](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF) — 1 923 861 telechargements

### 5. Qwen4-35B — [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B)

- **Editeur** : Alibaba Qwen Team
- **Sortie** : 2026-12-04
- **Parametres** : 35 B + 20,5 B PLE (56,8 B) au total, ~3,8 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image, video
- **Licence** : Apache-2.0
- **Telechargements (30 j)** : 290 818 — **Likes** : 9 280
- **Parametres (safetensors)** : 56 823 261 843
- **Notes** : MoE multimodal 256 experts routes, architecture hybride Gated DeltaNet + Qwen Sparse Attention (QSA) + n-gram embeddings. Tourne sur un seul GPU quantifie ; comparable a Qwen3.8-Flash-Next pour ~1/3 de la taille.
- **Quants / formats derives** :
  - [`ggml-org/Qwen4-35B-A3B-GGUF`](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) — 1 577 833 telechargements
  - [`unsloth/Qwen4-35B-A3B-GGUF`](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) — 28 462 711 telechargements

### 6. Qwen3.8-Flash-Next — [`Qwen/Qwen3.8-Flash-Next`](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

- **Editeur** : Alibaba Qwen Team
- **Sortie** : 2026-08-26
- **Parametres** : 125 B + 51 B n-gram (180 B) au total, 6 B actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : Qwen (licence custom, voir la carte du modele)
- **Telechargements (30 j)** : 463 369 — **Likes** : 7 387
- **Parametres (safetensors)** : 179 999 981 459
- **Notes** : Apercu architectural de la generation suivante, repris en production par Qwen4. Cout d'entrainement ~1/9 de Qwen3.7-Plus pour de meilleures capacites coding/bureau.
- **Quants / formats derives** :
  - [`ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) — 8 224 451 telechargements

### 7. Inkling 2 Mini — [`thinkingmachines/Inkling-2-Mini`](https://huggingface.co/thinkingmachines/Inkling-2-Mini)

- **Editeur** : Thinking Machines Lab
- **Sortie** : 2026-11-20
- **Parametres** : 26,4 B au total, 5,4 B (3,1 B uniques) actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : Apache-2.0
- **Telechargements (30 j)** : 468 384 — **Likes** : 4 372
- **Parametres (safetensors)** : 26 388 646 440
- **Notes** : Transformer 'looped' : les 12 couches centrales sont rejouees 3x (48 passes de couche pour 24 couches de poids), 8 experts sur 128 par couche. Tourne sur un seul GPU consumer / MacBook. Quants NVFP4 et MXFP8 natifs + draft DSpark.
- **Quants / formats derives** :
  - [`ggml-org/Inkling-2-Mini-GGUF`](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF) — 1 241 996 telechargements
  - [`unsloth/Inkling-2-Mini-GGUF`](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) — 8 120 507 telechargements
  - [`lmstudio-community/Inkling-2-Mini-MLX-4bit`](https://huggingface.co/lmstudio-community/Inkling-2-Mini-MLX-4bit) — 1 515 565 telechargements

### 8. Inkling 2 Small — [`thinkingmachines/Inkling-2-Small`](https://huggingface.co/thinkingmachines/Inkling-2-Small)

- **Editeur** : Thinking Machines Lab
- **Sortie** : 2026-11-12
- **Parametres** : 594 B au total, — actifs par token
- **Contexte** : 1 M tokens
- **Modalites** : texte, image
- **Licence** : Apache-2.0
- **Telechargements (30 j)** : 238 404 — **Likes** : 740
- **Parametres (safetensors)** : 594 050 672 720
- **Notes** : Gros MoE agentique (384 experts par couche, 48 passes de couche par token), Block Attention Residuals + attention hybride locale/globale. Cible : coding agentique, raisonnement visuel, travail documentaire.
- **Quants / formats derives** :
  - [`thinkingmachines/Inkling-2-Small-MXFP8`](https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8) — 6 564 telechargements
  - [`mlx-community/Inkling-2-Small-4bit`](https://huggingface.co/mlx-community/Inkling-2-Small-4bit) — 1 207 telechargements

## Telecharger

Avec la CLI Hugging Face (`pip install -U huggingface_hub` ou `curl -LsSf https://hf.co/cli/install.sh | bash`) :

```bash
# poids officiels d'une famille (exemple : Qwen4-35B-A3B)
hf download Qwen/Qwen4-35B-A3B --local-dir ./models/Qwen4-35B-A3B

# un quant GGUF specifique
hf download ggml-org/Qwen4-35B-A3B-GGUF --include "Q4_K_M/*" --local-dir ./models/qwen4-gguf
```

Les modeles sont aussi disponibles sur ModelScope pour Qwen (`modelscope.cn/organization/qwen`) et
sur les Inference Providers de Hugging Face pour la plupart des familles.

## Mise a jour de l'index

```bash
python3 scripts/check_updates.py          # rafraichit data/models.json depuis l'API HF
python3 scripts/check_updates.py --check  # signale uniquement les depots devenus indisponibles
```

## Licence de ce depot

Le contenu de cet index (README, metadonnees, scripts) est publie sous **MIT**. Les modeles eux-memes
restent soumis a leurs licences respectives, listees ci-dessus — verifiez-les avant tout usage
commercial ou toute redistribution.
