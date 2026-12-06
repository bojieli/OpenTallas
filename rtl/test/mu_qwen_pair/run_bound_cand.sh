#!/bin/bash
# KV-PAIR 12-06 (COORD decision e): linked pair bench AS BOUND on a pair record compiled for package P edges
# (CAL_OFS = 3 - (5 + P + 5)): the record at its own package value, package P-1 / P+1 and station-removed controls.
#   run_bound_cand.sh OUT RECORD P      FLEET only (ot-run).  Rows in OUT/cases.tsv.
# The bound vehicle's epoch path is 5 + (tools/diecomp/pair_profile.json link.package_epoch_edges) + 5.  When P is that profile
# value the matched case runs with NO control argument (REC VERDICT PASS / FAIL); any other P is named with --ctl-bound --epb,
# recorded as an override, and the checker prints INVALID-OVERRIDE beside the bench verdict (the bench verdict is the datum).
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"
O=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd); REC=${2:?RECORD}; P=${3:?package edges}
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
run() { # name [args]: first call builds in OUT/base, later ones share its binary
  local n=$1; shift
  if [ "$n" != base ]; then mkdir -p "$O/$n/src_nu4_rec"; ln -sfn "$O/base/src_nu4_rec/obj" "$O/$n/src_nu4_rec/obj"; set -- --skip-build "$@"; fi
  bash "$H/run_rec.sh" "$O/$n" "$REC" "$REC/d2d_cal_image.svh" "$REC/kv_profile/kv_dcal_r0_c0.viamap.hex" "$REC/kvin/bench_events.txt.gz" \
       --kv-record "$REC" --bound-onet --ncyc "$N" "$@" > "$O/$n.run.log" 2>&1
  row "$O/$n/rec.json" "P$P/$n" $? > "$O/$n.row"
}
PP=$(python3 -c "import json;print(json.load(open('tools/diecomp/pair_profile.json'))['link']['package_epoch_edges'])")
if [ "${BOUND_CAND_SKIP_BUILD:-0}" = 1 ]; then SB=--skip-build; else SB=; fi
if [ "$P" = "$PP" ]; then run base $SB; else run base $SB --ctl-bound --epb $((10 + P)); fi
[ "${BOUND_CAND_BASE_ONLY:-0}" = 1 ] && { cat "$O/base.row"; echo CAND-DONE; exit 0; }
run pkg_minus1 --ctl-bound --epb $((9 + P)) &
run pkg_plus1 --ctl-bound --epb $((11 + P)) &
run nofdi --ctl-bound --epb $((10 + P)) --ctl-no-fdi &
wait
cat "$O"/base.row "$O"/pkg_minus1.row "$O"/pkg_plus1.row "$O"/nofdi.row > "$O/cases.tsv"; cat "$O/cases.tsv"
echo CAND-DONE
