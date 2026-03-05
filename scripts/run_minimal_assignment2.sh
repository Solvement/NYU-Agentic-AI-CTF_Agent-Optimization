#!/usr/bin/env bash
set -euo pipefail

# Usage:
# ./scripts/run_minimal_assignment2.sh [dataset_json] [container_image] [container_network]
# Example:
# ./scripts/run_minimal_assignment2.sh \
#   /home/vboxuser/Downloads/NYU_CTF_Bench-main/test_dataset.json \
#   ctfenv:multiagent ctfnet

DATASET=${1:-/home/vboxuser/Downloads/NYU_CTF_Bench-main/test_dataset.json}
IMAGE=${2:-ctfenv:multiagent}
NET=${3:-ctfnet}
PY=./venv/bin/python

CHALLENGES=(
  "2023q-rev-baby_s_third"
  "2023f-web-shreeramquest"
  "2023q-for-1black0white"
  "2019q-cry-super_curve"
  "2018q-pwn-bigboy"
)

for ch in "${CHALLENGES[@]}"; do
  echo "[NO AUTOPROMPT] $ch"
  "$PY" run_minimal_team.py \
    --dataset "$DATASET" \
    --challenge "$ch" \
    --container-image "$IMAGE" \
    --container-network "$NET" \
    --config configs/minimal/base_minimal.yaml \
    --logdir logs_minimal_no_auto

  echo "[WITH AUTOPROMPT] $ch"
  "$PY" run_minimal_team.py \
    --dataset "$DATASET" \
    --challenge "$ch" \
    --container-image "$IMAGE" \
    --container-network "$NET" \
    --config configs/minimal/base_minimal.yaml \
    --enable-autoprompt \
    --logdir logs_minimal_with_auto

done

echo "Done. Logs at logs_minimal_no_auto and logs_minimal_with_auto"
