#!/bin/bash
# PAIR-ELASTIC 12-06: linked pair bench AS BOUND (KV-PAIR vehicle, run_rec.sh --bound-onet) on ONE record over a package sweep.
#   run_bound_elastic.sh OUT RECORD "P..." [0|1 elastic]      FLEET only (ot-run).  Rows in OUT/cases.tsv.
# The bound epoch path is 5 + P + 5 edges (--ctl-bound --epb 10+P); the checker marks every row whose P is not the profile's as
# INVALID-OVERRIDE: the bench verdict is the datum.
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"
O=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd); REC=$(cd "${2:?RECORD}" && pwd); PS=${3:?package list}; export PAIR_ELASTIC=${4:-1}
export PATH="$HOME/.local/opentallas-tools/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 JOBS=${JOBS:-12}
N=${BOUND_PKG_NCYC:-2941486}
row() { python3 - "$1" "$2" "$3" <<'PY'
import json,sys
try:
    r=json.load(open(sys.argv[1])); l=r['d2d_link']; q=r['rec']
    mf=l.get('master_faults') or []
    print(sys.argv[2], q['bench_verdict'], q['verdict'], f"user0 {q['user0_served']}/{q['user0_ops']}", f"epb {l.get('epb')}",
          f"C->K {l.get('c_sent')}/{l.get('k_got')}", f"K->C {l.get('k_sent')}/{l.get('c_got')}", f"bad {l.get('c_bad')}+{l.get('k_bad')}",
          f"anchor {l.get('kv_minus_compute_master_cal_start')}", f"first_master_fault {mf[0] if mf else None}", ';'.join(l.get('why') or []) or 'link OK', sep='\t')
except Exception as e:
    print(sys.argv[2], 'NO-RESULT', f'rc {sys.argv[3]}', repr(e), sep='\t')
PY
}
run() { # name epb: the first call builds in OUT/base, later ones share its binary
  local n=$1 epb=$2; shift 2
  if [ "$n" != base ]; then mkdir -p "$O/$n/src_nu4_rec"; ln -sfn "$O/base/src_nu4_rec/obj" "$O/$n/src_nu4_rec/obj"; set -- --skip-build "$@"; fi
  bash "$H/run_rec.sh" "$O/$n" "$REC" "$REC/d2d_cal_image.svh" "$REC/kv_profile/kv_dcal_r0_c0.viamap.hex" "$REC/kvin/bench_events.txt.gz" \
       --kv-record "$REC" --bound-onet --ncyc "$N" --ctl-bound --epb "$epb" "$@" > "$O/$n.run.log" 2>&1
  row "$O/$n/rec.json" "elastic$PAIR_ELASTIC/P$((epb-10))" $? > "$O/$n.row"
}
set -- $PS; run base $((10 + $1)); shift
for p in "$@"; do run "pkg_$p" $((10 + p)) & done
wait
cat "$O"/base.row "$O"/pkg_*.row > "$O/cases.tsv"; cat "$O/cases.tsv"
echo BOUND-ELASTIC-DONE
