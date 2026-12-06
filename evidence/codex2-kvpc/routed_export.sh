#!/bin/bash
set -eu
root=$(dirname "$PWD")
kit="$root/router"
top=kv3_pc_v1__cl23f6a148
base="$kit/run/results/asap7/dp_$top/base"
out="$PWD/routed_export"
mkdir -p "$out"
# The route remains harvestable even if the LEF step later fails.
for f in 6_final.odb 6_final.def 6_final.v 6_final.sdc 6_final.spef; do
    test -s "$base/$f"
    if ! test -f "$out/$f"; then ln "$base/$f" "$out/$f"; fi
done
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$kit:/work" "$img" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec make --no-print-directory DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 do-generate_abstract'
test -s "$base/$top.lef"
if ! test -f "$out/$top.lef"; then ln "$base/$top.lef" "$out/$top.lef"; fi
(cd "$out"; sha256sum 6_final.{odb,def,v,sdc,spef} "$top.lef" >SHA256SUMS)
