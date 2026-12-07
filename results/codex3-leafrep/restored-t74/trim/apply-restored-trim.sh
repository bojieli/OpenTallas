#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=$PWD/../frozen-t74/kit/run/results/asap7/dp_ot_s81sl_leaf__t74/base
printf '%s  %s\n' \
    3b207b16572aecbf5c19bc2de425c3eb8f61e27e3c0251974cce3973ab7b7fb0 "$base/6_final.odb" \
    eea1ab0c09b5df7066e1ec7280e8be12cc8bff5d9cb3bb46c92dbfc81009e3c0 "$base/6_final.def" | sha256sum -c
mkdir -p native
bash "$PWD/trim.sh" "$base/6_final.odb" "$PWD/edits.tcl" "$PWD/native"
python3 verify_def.py "$base/6_final.def" native/trimmed.def
python3 ../frozen-t74/audit_routed_clock.py native/trimmed.def ../frozen-t74/kit/plan_pins.json > trim-clock-audit.json
