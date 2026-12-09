#!/bin/bash
# ex13prep.sh (hub): PV example restart on ASAP7+4 (stack13, M10/M11 124 nm), signals M2-M9, join channel opened; kit on epyc9
set -e
t=kv3_pv_v12e; W=/srv/opentallas-scratch2/claude/KV-PV; B=$HOME/tmp/kv-pv; rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
ssh epyc9 "mkdir -p $W/S13 $W/ex13"
tar -C $HOME/coord/lanes/evidence/LAYERS2/stack13_kit -cf - . | ssh epyc9 "tar -C $W/S13 -xf -"
scp -q $B/mkvfix.py $B/facing.py $B/bandchk.py $HOME/tmp/kv-dispatch/kv_cland_pullback.tcl $HOME/tmp/kv-dispatch/S14c/kitpatch.py epyc9:$W/S13/
ssh epyc14 "cat tmp/kvpv/kits/$t.tar" | ssh epyc9 "tar -C $W/ex13 -xf -"
ssh epyc14 "cat tmp/kvpv/orfs_image" | ssh epyc9 "test -f $W/ex13/orfs_image || cat > $W/ex13/orfs_image"
ssh epyc9 "bash -s" <<'R'
set -e
W=/srv/opentallas-scratch2/claude/KV-PV; D=$W/ex13; K=$D/kv3_pv_v12e; S=$W/S13; rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
[ -f $K/grt_pg_replay.tcl ] || cp $rt/tools/die_plan/grt_pg_replay.tcl $K/
mkdir -p $K/run
python3 -I $S/kitpatch.py $K 2
grep -E "^place_pin -pin_name clk[A-Za-z0-9_]* " $K/io.tcl | sed -E 's/.*-location \{([0-9.]+) ([0-9.]+)\}.*/\1 \2/' > $K/s13_taps.txt
python3 -I $S/stack13.py patch $K --taps $K/s13_taps.txt --files $S --max-layer M9
echo "STACK13 (ASAP7 + 4 added layers; added values are assumptions), block signals M2-M9; die PG/clock on M12/M13 PROVISIONAL" > $K/STACK13_PROVISIONAL.txt
cp $S/kv_cland_pullback.tcl $K/
for f in $K/grt_pre_nonport.tcl $K/hold_repair_pre.tcl; do [ -f $f ] || continue; grep -q kv_cland_pullback $f || { echo "source /work/kv_cland_pullback.tcl"; cat $f; } > $f.tmp && { [ -f $f.tmp ] && mv $f.tmp $f; }; done
python3 -I $rt/tools/die_plan/dpl_unstick.py $K
cp $K/macro_place.tcl $D/macro_place.plan.tcl
python3 -I $S/mkvfix.py $K
cd $S; python3 -I -c "import sys;sys.argv=[0,'$K','$D/macro_place.plan.tcl'];exec(open('bandchk.py').read())"
python3 -I facing.py $K 40
python3 -I $K/kit_preflight.py $K --out $D/preflight.json 2>&1 | grep -E "PREFLIGHT (PASS|FAIL)"
grep -E "MAX_ROUTING|PLACE_DENSITY" $K/config.mk
R
