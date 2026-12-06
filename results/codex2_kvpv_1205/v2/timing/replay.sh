#!/bin/bash
# Run through ot-run on the specified input host, in a fresh durable lane directory.
set -euo pipefail
kit=$(realpath "$1")
out=$(realpath "$2")
src=$(cd "$(dirname "$0")" && pwd)
test "$(id -u)" -ne 0
test ! -e "$out/5_1_grt.odb"
input="$kit/run/results/asap7/dp_kv3_pv_v2/base/5_1_grt.odb"
test "$(sha256sum "$input" | cut -d' ' -f1)" = 041a7669242cda5c19c29a3ecc3d2ec936f547052d78776dbab8d67655fbb547
mkdir -p "$out"/{second,shared-upper,combined}
cp "$src"/{common.tcl,eco.tcl,shared.tcl,hold_pg.tcl,actions.tsv,endpoints} "$out"
cp "$src"/second/{actions.tsv,branches.tsv,checks.tcl} "$out/second"
run_stage() {
 local script=$1 arm=$2 input=$3
 docker run --rm --user "$(id -u):$(id -g)" --cpus=4 -e HOME=/tmp -e "KV_ARM=$arm" -e "KV_INPUT=$input" -v "$kit:/work:ro" -v "$out:/eco" -w /eco openroad/orfs:asap7lock-ot6 bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -exit -threads 4 "/eco/$1.tcl"' _ "$script"
}
run_stage eco "" ""
run_stage shared shared-upper ""
run_stage hold_pg combined /eco/shared-upper/5_1_grt.odb
for corner in tt ff; do
 cat >"$out/combined/$corner.tcl" <<EOF
set corner $corner
set odb_file /eco/combined/5_1_grt.odb
source /eco/common.tcl
measure combined/raw
EOF
 run_stage "combined/$corner" "" ""
done
