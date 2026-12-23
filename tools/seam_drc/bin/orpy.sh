#!/bin/bash
# usage: orpy.sh SCRIPT.py INDIR OUTDIR MEM "K=V K=V ..."  (INDIR -> /d ro, OUTDIR -> /w, this bin dir -> /b ro)
S=$(cd "$(dirname "$0")" && pwd); E=""; for kv in $5; do E="$E -e $kv"; done; mkdir -p $3
docker run --rm --network none --memory ${4}g -u $(id -u):$(id -g) -v $2:/d:ro -v $3:/w -v $S:/b:ro $E openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /b/$1 > $3/$(basename $1 .py).log
