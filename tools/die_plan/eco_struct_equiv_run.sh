#!/bin/bash
# eco_struct_equiv_run.sh BEFORE.odb AFTER.odb OUTDIR   (inside ot-run; docker, read-only mounts, 2 threads)
set -u
B=$(readlink -f "$1"); A=$(readlink -f "$2"); O=$3; T=$(dirname "$(readlink -f "$0")")
mkdir -p "$O"; sha256sum "$B" "$A" > "$O/inputs.sha256"
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$B:/in/before.odb:ro" -v "$A:/in/after.odb:ro" -v "$T:/tool:ro" -v "$(readlink -f $O):/out" \
  -e BEFORE=/in/before.odb -e AFTER=/in/after.odb -e OUT=/out/struct.json openroad/orfs:asap7lock \
  bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 2 -exit -python /tool/eco_struct_equiv.py' > "$O/struct.log" 2>&1
rc=$?; tail -1 "$O/struct.log"; echo "rc $rc"; exit $rc
