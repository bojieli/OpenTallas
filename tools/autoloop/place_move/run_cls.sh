#!/bin/bash
# run_cls.sh KITDIR ODB DIR   (DIR holds pm_moves.tsv and place_move*.tcl from run_pm.sh)
K=$1; ODB=$2; O=$3
cp $(dirname "$(readlink -f "$0")")/place_move_classes.tcl $O/
python3 - "$K" "$O" <<'PY'
import sys
k,o=sys.argv[1:]
s=open(k+'/tt_setup_repair.tcl').read()
key='  lassign [ot_tt_wns measure] ot_pw_wns\n'
open(o+'/pm_measure_c.tcl','w').write(s.replace(key,key+'  source /out/place_move_stats.tcl\n  source /out/place_move_classes.tcl\n  exit\n'))
PY
docker run --rm -v $K:/work:ro -v $O:/out -e OT_TT_SETUP_MEASURE=1 -w /out openroad/orfs:asap7lock bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null; ODB=$ODB PM_MOVES=/out/pm_moves.tsv openroad -exit -threads 8 /out/pm_measure_c.tcl" > $O/c.log 2>&1
grep PM_STATS $O/c.log
