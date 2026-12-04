#!/bin/bash
# run_ff.sh KITDIR _ _ OUT  (control = kit 4_cts.odb, moved = OUT/moved.odb)
K=$1; O=$4; T=$(dirname "$(readlink -f "$0")"); cp $T/place_move_ff.tcl $O/
V=$(grep -oP '^export OT_VCLK_FF\s*=\s*\K\S+' $K/config.mk)
for p in "control /work/run/results/asap7/dp_ot_s81sl_leaf__t12/base/4_cts.odb" "moved /out/moved.odb"; do set -- $p
docker run --rm -v $K:/work:ro -v $O:/out -e OT_VCLK_FF=$V -e PM_TAG=$1 -e ODB=$2 -w /out openroad/orfs:asap7lock bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null; openroad -exit -threads 8 /out/place_move_ff.tcl" 2>&1 | grep -E "PM_FF|Error|ERROR" 
done
