#!/bin/bash
# run_pm.sh KITDIR ODB OUTDIR [margin]   (ON the build host, through ot-run; KITDIR is mounted read-only, nothing in it is written)
# A control (unmoved) measure + dump, solve (python), B apply + legalise + measure, C FF hold of control and moved.
set -u
K=$1; ODB=$2; O=$3; MARGIN=${4:-0}; T=$(dirname "$(readlink -f "$0")")
mkdir -p $O; cp $T/place_move*.tcl $O/
python3 - "$K" "$O" <<'PY'
import sys
k,o=sys.argv[1:]
s=open(k+'/tt_setup_repair.tcl').read()
key='  lassign [ot_tt_wns measure] ot_pw_wns\n'
assert s.count(key)==1, 'measure hook not found'
open(o+'/pm_measure_a.tcl','w').write(s.replace(key,key+'  source /out/place_move_stats.tcl\n  pm_stats control\n  source /out/place_move_dump.tcl\n  exit\n'))
open(o+'/pm_measure_b.tcl','w').write(s.replace(key,key+'  source /out/place_move_stats.tcl\n  source /out/place_move_apply.tcl\n  estimate_parasitics -placement\n  pm_stats moved\n  write_db /out/moved.odb\n  exit\n'))
PY
RUN="docker run --rm -v $K:/work:ro -v $O:/out -e OT_TT_SETUP_MEASURE=1 -w /out openroad/orfs:asap7lock bash -c"
$RUN "source /OpenROAD-flow-scripts/env.sh >/dev/null; ODB=$ODB PM_OUT=/out/pm_dump.tsv PM_MARGIN=$MARGIN openroad -exit -threads 8 /out/pm_measure_a.tcl" > $O/a.log 2>&1 || exit 11
grep -E "PM_|OT_TT_SETUP_REPAIR" $O/a.log | tail -4
python3 -B $T/place_move.py $O/pm_dump.tsv $O/pm_moves.tsv --margin ${PM_SM:-10} --k ${PM_K:-0.6} --max-move ${PM_MAX:-400} ${PM_ARGS:-} > $O/solve.log 2>&1; cat $O/solve.log
[ -s $O/pm_moves.tsv ] || { echo "PM no moves"; exit 0; }
$RUN "source /OpenROAD-flow-scripts/env.sh >/dev/null; ODB=$ODB PM_MOVES=/out/pm_moves.tsv openroad -exit -threads 8 /out/pm_measure_b.tcl" > $O/b.log 2>&1 || exit 12
grep -E "PM_|OT_TT_SETUP_REPAIR|check_placement|DPL-" $O/b.log | tail -8
