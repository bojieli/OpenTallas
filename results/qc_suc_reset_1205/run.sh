#!/bin/bash
# Inside an admitted ot-run job: bash run.sh INPUT_KIT EMPTY_OUTPUT_DIR
set -euo pipefail
kit=$(realpath "${1:?supply the slw_su_c__cl92142dac seat kit}")
out=$(realpath "${2:?supply an existing empty output directory}")
src=$(dirname "$(realpath "$0")")
if [[ -n $(ls -A "$out") ]]; then
  echo "Output directory already contains files" >&2
  exit 1
fi
docker run --rm --user "$(id -u):$(id -g)" --cpus 4 \
  -v "$kit:/kit:ro" -v "$src/probe.tcl:/probe.tcl:ro" -v "$out:/out" -w /out \
  openroad/orfs:asap7lock bash -lc \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 4 -exit /probe.tcl' \
  > "$out/probe.log" 2>&1
python3 "$src/collect.py" "$out" > "$out/measurements.json"
