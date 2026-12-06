#!/bin/bash
# LIB-INTEG 12-05: FF + TT ETM regen of one signed routed DB (FF-LIB-REGEN regen.tcl, unchanged) and TT reproduction check
set -uo pipefail
W=$(dirname "$(readlink -f "$0")"); R=$W/regen2/$1; M=$2; cd $R || exit 2
IMG=openroad/orfs:asap7lock; OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
[ -f base/6_final.spef ] || zstd -q -d base/6_final.spef.zst -o base/6_final.spef || exit 3
python3 -I $W/clkpins.py old_tt.lib > clocks.txt; mkdir -p macros
for c in TT FF; do
  /usr/bin/time -v -o time_$c.txt docker run --rm --network none --user $(id -u):$(id -g) --name libinteg_rg_${1}_${c} --memory 48g -e OT_C=$c -e OT_MOD=$M -v $R:/r -v $W/regen2.tcl:/regen.tcl:ro $IMG $OR -no_init -exit /regen.tcl > regen_$c.log 2>&1
  rc=$?; echo "$1 $c rc $rc wrote $(grep -c 'OT_REGEN WROTE' regen_$c.log) $(grep -m1 -E '^\[ERROR' regen_$c.log)"
done
[ -s out_tt.lib ] && [ -s out_ff.lib ] || exit 4
python3 -I $W/compare.py $R > compare.log 2>&1 || exit 5
gzip -6 -c out_ff.lib > out_ff.lib.gz && sha256sum out_ff.lib.gz > out_ff.lib.gz.sha256
rm -f base/6_final.spef out_tt.lib
cat compare.log; echo "$1 DONE"
