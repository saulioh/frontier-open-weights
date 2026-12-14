#!/usr/bin/env bash
# Telecharge un modele de l'index via la CLI Hugging Face.
#
# Usage:
#   ./scripts/download.sh <famille> [variante]
#
#   famille   : ergo | glm53 | glm53flash | dsv41flash | qwen4 | qwen38fn | inkling2mini | inkling2small
#   variante  : "officiel" (defaut) ou l'identifiant d'un depot liste dans data/models.json
#
# Exemples:
#   ./scripts/download.sh qwen4
#   ./scripts/download.sh qwen4 ggml-org/Qwen4-35B-A3B-GGUF
#   HF_INCLUDE='Q4_K_M/*' ./scripts/download.sh inkling2mini

set -euo pipefail

FAMILY="${1:-}"
VARIANT="${2:-officiel}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ -z "$FAMILY" ]; then
  sed -n '2,12p' "$0"
  exit 1
fi

if ! command -v hf >/dev/null 2>&1; then
  echo "CLI 'hf' introuvable. Installez-la :" >&2
  echo "  curl -LsSf https://hf.co/cli/install.sh | bash   # ou : pip install -U huggingface_hub" >&2
  exit 1
fi

REPO=$(python3 "$ROOT/scripts/resolve.py" "$FAMILY" "$VARIANT")

DEST="./models/$(basename "$REPO")"
mkdir -p "$DEST"
echo "==> $REPO -> $DEST"
if [ -n "${HF_INCLUDE:-}" ]; then
  hf download "$REPO" --include "$HF_INCLUDE" --local-dir "$DEST"
else
  hf download "$REPO" --local-dir "$DEST"
fi
