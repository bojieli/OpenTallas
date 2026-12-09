#!/bin/bash
# kvprep.sh TYPE TAR : unpack a PV source kit into ~/tmp/kvpv/ready/TYPE, apply the stack14 copy recipe (KV kvcopy.sh minus launch), preflight.
t=$1; tarf=$2; D=$HOME/tmp/kvpv/ready/$t; K=$D/$t; S=$HOME/tmp/kvpv/S14c
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
rm -rf $D; mkdir -p $D; tar -xf $tarf -C $D || { echo "$t PREP FAIL untar"; exit 1; }
rm -f $K/resume.json $K/FAIL_PREFLOOR
[ -f $K/grt_pg_replay.tcl ] || cp $rt/tools/die_plan/grt_pg_replay.tcl $K/
[ -f $D/orfs_image ] || cp $HOME/tmp/kvpv/orfs_image $D/orfs_image
mkdir -p $K/run; python3 -I $S/kitpatch.py $K 2 > $D/prep.log 2>&1 && touch $K/kv_comb_done || { echo "$t PREP FAIL comb"; exit 1; }
grep -E "^place_pin -pin_name clk[A-Za-z0-9_]* " $K/io.tcl | sed -E 's/.*-location \{([0-9.]+) ([0-9.]+)\}.*/\1 \2/' > $K/s14_taps.txt
[ -s $K/s14_taps.txt ] || { echo "$t PREP FAIL no clock taps"; exit 1; }
python3 -I $S/stack14.py patch $K --taps $K/s14_taps.txt --files $S >> $D/prep.log 2>&1 && touch $K/kv_s14_patched || { echo "$t PREP FAIL stack14 patch"; exit 1; }
echo "STACK14 pads per DIE-ASSEMBLY rule (stack14.py of 12-07); die-side M13/M14 PG grid PROVISIONAL. ASAP7 + 5 added layers; added values are assumptions. Copy of the kv3_pv_v12e recipe." > $K/STACK14_PG_PROVISIONAL.txt
cp $S/kv_cland_pullback.tcl $K/ 2>>$D/prep.log || { echo "$t PREP FAIL no pullback tcl"; exit 1; }
for f in $K/grt_pre_nonport.tcl $K/hold_repair_pre.tcl; do [ -f $f ] || continue; grep -q kv_cland_pullback $f || { m=$(stat -c %y $f); { echo "source /work/kv_cland_pullback.tcl"; cat $f; } > $f.tmp && rm -f $f && mv $f.tmp $f && touch -d "$m" $f; }; done
if [ -f $rt/tools/die_plan/dpl_unstick.py ]; then python3 -I $rt/tools/die_plan/dpl_unstick.py $K >> $D/prep.log 2>&1 || { echo "$t PREP FAIL dpl_unstick"; exit 1; }; fi
python3 -I $K/kit_preflight.py $K --out $D/preflight.json > $D/preflight.log 2>&1; rc=$?
echo "$t PREP preflight rc=$rc $(grep -E '^KIT_PREFLIGHT (PASS|FAIL)' $D/preflight.log | tail -1) max=$(grep MAX_ROUTING $K/config.mk | tail -1 | awk '{print $NF}') $(grep -c 'KIT_PREFLIGHT FAIL' $D/preflight.log)"
# OWNER 12-08: every block build reserves the die clock / reset spots (before PDN)
bash $HOME/tmp/kvpv/bayspad.sh $K | tail -1
