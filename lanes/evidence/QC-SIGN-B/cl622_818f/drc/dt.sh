#!/bin/bash
# strict DRC of cbn_q00 candidate 818f38c5869d on three grids, drc_truth e103b4c57ed1
O=/srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/c818; T3=/srv/opentallas-scratch2/claude/rt/4fa559346926/tools/die_plan; mkdir -p $O/dt $O/g3; sha256sum $O/6_final.odb
OT_DRC_TRUTH_LOAD_BOX=1 python3 -I $T3/drc_truth.py --odb $O/6_final.odb --image openroad/orfs:asap7lock-ot6 --threads 12 --mem 40 --work $O/dt --out $O/dt/result.json > $O/dt.log 2>&1; echo "DRC rc $?"; tail -n 1 $O/dt.log | cut -c1-300
python3 -I /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nlx/r9/g3/g3.py $O/6_final.odb $O/g3/w $O/g3/result_grids23.json 12 40 > $O/g3.log 2>&1; echo "G3 EXIT $?"; grep -E '"real' $O/g3/result_grids23.json | head -4; echo DTEND
