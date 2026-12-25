#!/bin/bash
# autoclose_run.sh KITDIR ODB_IN_KIT OUTDIR [MAXITER]: AUTOCLOSE closed loop (dump -> autoclose.py solve -> apply -> repeat) in one OpenROAD session.
# KITDIR is mounted read-only at /work; ODB_IN_KIT is the DB path inside the container (e.g. /work/run/results/asap7/<d>/base/3_place.odb).
# env: ACL_POST=1 (placed DB without clock tree: ideal clocks) | ACL_RC=grt (5_1_grt.odb) | ACL_MEM (96) | ACL_THREADS (8) | ACL_REPAIR=1 | ACL_BUDGET json | ACL_SOLVE_ARGS
# Heavy: run through ot-run (docs in the lane notes); after the loop: autoclose.py cert (first vs last graph) and classify (first paths).
set -e
LRC=0
K=$1; ODB=$2; O=$3; MAXI=${4:-8}
T=${ACL_TOOL_DIR:-$(cd "$(dirname "$0")" && pwd)}
R=${WP_TT_FRAME:-$T/tt_setup_repair.tcl}
mkdir -p $O
# T6: never continue on an old state silently
RESUME=${ACL_RESUME:-0}; ITER0=0
if [ -s $O/state.json ] && [ "$RESUME" != 1 ]; then echo "autoclose_run: $O has an old state.json; refusing (set ACL_RESUME=1 to continue: ODB must then be the previous acl.odb, graph_0.json kept)"; exit 4; fi
if [ "$RESUME" = 1 ]; then ITER0=$(python3 -c "import json;print(json.load(open('$O/state.json'))['iter']+1)"); fi
L=$(grep -n 'return \[list \$max_hop \$length \$span \$stages\]' $R | head -1 | cut -d: -f1); L=$((L+1))
sed -n "1,${L}p" $R > $O/acl_run.tcl
cat $T/autoclose_dump.tcl $T/autoclose_apply.tcl $T/autoclose_loop.tcl >> $O/acl_run.tcl
cp -f $T/autoclose.py $O/autoclose.py
[ "$RESUME" = 1 ] || : > $O/iters.tsv
RC=${ACL_RC:-placement}; POST=${ACL_POST:-0}
docker run --rm --name acl-$$ --cpus=${ACL_THREADS:-8} --memory=${ACL_MEM:-96}g --memory-swap=${ACL_MEM:-96}g -v $K:/work:ro -v $O:/out \
  -e ODB=$ODB -e OT_POSTPLACE_WORST=$POST -e OT_TT_SETUP_RC=$RC -e ACL_ITER0=$ITER0 -e ACL_OUT=/out -e ACL_MAXITER=$MAXI -e ACL_REPAIR=${ACL_REPAIR:-0} \
  -e ACL_BUDGET=${ACL_BUDGET:-} -e ACL_SOLVE_ARGS="${ACL_SOLVE_ARGS:-}" -e ACL_WRITE=${ACL_WRITE:-1} -e ACL_CLK=${ACL_CLK:-auto} -e ACL_CKREPAIR=${ACL_CKREPAIR:-0} -e ACL_REACH_DIST=${ACL_REACH_DIST:-} -e ACL_LEAF_CAP=${ACL_LEAF_CAP:-} -e ACL_LEAF_DIST=${ACL_LEAF_DIST:-} -e ACL_OUTLIER_PS=${ACL_OUTLIER_PS:-} -e ACL_OUTLIER_FAIL_PS=${ACL_OUTLIER_FAIL_PS:-} -e ACL_TAP_FALLBACK=${ACL_TAP_FALLBACK:-0} -e ACL_TAP_PENALTY=${ACL_TAP_PENALTY:-} -e ACL_TARGET=${ACL_TARGET:-} -e ACL_NPATH=${ACL_NPATH:-} -e ACL_SPREAD=${ACL_SPREAD:-} -e ACL_SPREAD_SEC=${ACL_SPREAD_SEC:-} openroad/orfs:asap7lock \
  bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out; t0=\$(date +%s); openroad -threads ${ACL_THREADS:-8} -exit /out/acl_run.tcl > /out/loop.log 2>&1; rc=\$?; echo rc=\$rc wall=\$((\$(date +%s)-t0)); tail -n 4 /out/loop.log; exit \$rc" || LRC=$?
cat $O/iters.tsv
# CLOCK-REACH-FAIL (apply (c)): acl flops with a launch clock > +300 ps after their neighbours; no cert, acl.odb stays uncertified
if [ -f $O/CLOCK-REACH-FAIL ]; then
  python3 -c "import json;print(json.dumps({'verdict':'CLOCK-REACH-FAIL','rc':5,'detail':'see ACL CLKOUTLIER lines in loop.log'}))" > $O/cert.json; cat $O/cert.json
  echo "CLOCK-REACH-FAIL: no acl.odb (acl.UNCERTIFIED.odb only)"; exit 1
fi
# T5: the cert is a gate.  final graph = dump of the FINAL (certifiable) DB; cert output as JSON.
LASTG=$(cat $O/final_graph.txt)
set +e
CT=$(python3 $O/autoclose.py cert $O/graph_0.json $O/$LASTG $O/state.json 2>&1); CRC=$?
set -e
VERDICT=$(echo "$CT" | head -n 1 | cut -d' ' -f1)
python3 -c "import json,sys;print(json.dumps({'verdict':sys.argv[1],'rc':int(sys.argv[2]),'detail':sys.argv[3]}))" "$VERDICT" $CRC "$CT" > $O/cert.json
python3 $O/autoclose.py classify $O/graph_0.json $O/paths_0.json --out $O/classes.tsv || echo "classify: failed/not available"
cat $O/cert.json
case "$VERDICT" in
  PASS|PASS-NOCHANGE) [ $CRC = 0 ] || { [ -f $O/acl.odb ] && mv -f $O/acl.odb $O/acl.UNCERTIFIED.odb; exit 1; } ;;
  *) [ -f $O/acl.odb ] && mv -f $O/acl.odb $O/acl.UNCERTIFIED.odb; echo "CERT $VERDICT: acl.odb renamed acl.UNCERTIFIED.odb"; exit 1 ;;
esac
# R34: PASS-NOCHANGE (rc 0) wrote no acl.odb: a step that writes no database is a failure, never a continuing loop
[ "${ACL_WRITE:-1}" = 0 ] || [ -s $O/acl.odb ] || { echo "AUTOCLOSE-NO-DB: the loop wrote no certified acl.odb in $O (verdict $VERDICT): FAILED"; exit 3; }
exit ${LRC:-0}
