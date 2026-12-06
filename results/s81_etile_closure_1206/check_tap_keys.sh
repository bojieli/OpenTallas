#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
odb=$(realpath "$1")
name=$2
[[ $odb = "$root"/* && $name =~ ^[a-zA-Z0-9_-]+$ ]]
out=$root/taps_$name
mkdir -p "$out"
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$odb:/physical.odb:ro" -v "$root/jobs:/job:ro" -v "$root/etile_seed:/kit:ro" -v "$out:/out" \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock \
  -no_init -threads 2 -exit /job/tap_keys.tcl
sha256sum "$odb" "$root/etile_seed/core_taps.txt" > "$out/inputs.sha256"
