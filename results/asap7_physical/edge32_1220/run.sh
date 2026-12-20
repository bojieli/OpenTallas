#!/bin/bash
# Run from a checkout under the project's normal resource admission.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
m=ot_sram_1r1w2c_32x64_m1
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "$here"/{candidate.v,test.sv,map.sh,sim.sh} "$work"
cp "$repo/physical/asap7_memory_macros_v2/$m/$m.v" "$work/gold.v"
cd "$work"
echo '2a2a1aa8e015910789e25f178352fb4af6c0255fbbe472708c3a4bd5922bce9e  gold.v' | sha256sum -c -
image=${ASAP7_IMAGE:-openroad/orfs:asap7lock}
digest=$(docker image inspect --format '{{.Id}}' "$image")
echo "$digest"
docker run --rm --cpus 1 --memory 2g --memory-swap 2g --network none \
  --user "$(id -u):$(id -g)" -v "$work:/work" -w /work "$digest" \
  bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 && exec bash map.sh'
bash sim.sh
