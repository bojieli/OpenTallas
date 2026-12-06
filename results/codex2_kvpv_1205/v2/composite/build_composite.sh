#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
img=openroad/orfs:asap7lock-ot6
bin=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
docker run --rm --user 1000:1000 --cpus=8 --memory=30g -v "$PWD:/work" "$img" bash -ec '"$1" -no_init -threads 8 -exit /work/east_first.tcl; "$1" -no_init -threads 8 -exit -python /work/combined_seat.py' _ "$bin"
kit=$(realpath ../seam-extra-synth/kit)
for c in ff tt; do
    docker run --rm --user 1000:1000 --cpus=8 --memory=30g -v "$PWD:/out" -v "$kit:/work:ro" "$img" "$bin" -no_init -threads 8 -exit "/out/sta-$c.tcl"
done
sha256sum north_margin.odb composite.odb
