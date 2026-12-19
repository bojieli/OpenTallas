#!/bin/bash
# blkrun.sh <stepdir> <mem> <minL> <maxL> ; ECO_BLOCK env ; stepdir holds 6_final.odb + nets.txt
B=/srv/opentallas-scratch2/claude/QC-DRC-REPAIR2; w=$1
bash $B/ref/eco_run_blk.sh $w $2 $3 $4 > $w/eco.log 2>&1
grep -E "^HDB|ERROR" $w/eco.log | grep -v SKIP-FREEZE | tail -n 8 > $w/hdb.txt
[ -f $w/eco_out/5_2_route.odb ] || { echo "ECO FAILED" >> $w/hdb.txt; exit 1; }
mkdir -p $w/fix; cp $w/eco_out/5_2_route.odb $w/fix/6_final.odb
bash $B/ref/verify.sh $w/fix/6_final.odb $w/ver $2
echo BLKRUN-END >> $w/hdb.txt
