#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
name=$1
odb=$(realpath "$2")
deck=$(realpath "$3")
[[ $odb = "$root"/* && $deck = "$root"/* ]]
out=$root/seam_$name
mkdir -p "$out"
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$odb:/parent.odb:ro" -v "$deck:/deck:ro" -v "$out:/out" -v "$root/source/tools/die_plan:/tool:ro" \
  -e ODB=/parent.odb -e MARKERS=/deck/new_markers.jsonl -e TRIM_MARKERS=/deck/new_markers.jsonl \
  -e WITNESS=/deck/net_witness.json -e OUT=/out \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock \
  -no_init -threads 4 -python -exit /tool/merged_seam_obs.py
sha256sum "$odb" "$deck"/{new_markers.jsonl,net_witness.json} > "$out/inputs.sha256"
