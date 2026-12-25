#!/bin/bash
# resume_kit.sh KIT [DBREPLACE] : drop CTS-and-later results (or keep a replaced 4_cts), order mtimes by stage so make resumes at CTS/GRT, launch route via ot-run
K=$1; R=$(ls -d $K/run/results/asap7/*/base)
rm -f $R/5_* $R/6_* $R/kv3_hgland_e* $K/pin_audit.json $K/lec_async.done $K/lec_async.rc $K/lec_async.ready $K/lec_async.pid $K/lec_async.unit_rc $K/lec_async.lock $K/lec_async.owner
[ -z "$2" ] && rm -f $R/4_1_cts.odb $R/4_cts.odb $R/4_cts.sdc
i=0; for pat in "1_*" "2_1_*" "2_2_*" "2_3_*" "2_4_*" "2_floorplan*" "3_1_*" "3_2_*" "3_3_*" "3_4_*" "3_5_*" "3_place*" "4_1_*" "4_cts*"; do i=$((i+1)); for f in $R/$pat; do [ -e "$f" ] && touch -d "2026-12-05 07:00:$(printf %02d $i)" "$f"; done; done
touch -d "2026-12-05 07:00:00" $R/clock_period.txt $R/mem.json 2>/dev/null
cd $K && nohup ot-run --mem 64 --threads 16 --hosts epyc7 --dir $K -- bash run_kit_kv.sh $K route 64 16 > ../$(basename $K).otrun.log 2>&1 < /dev/null &
sleep 3; echo launched $K
