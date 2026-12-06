#!/bin/bash
# KV-PAIR 12-06: the cases of run_bound_pkg.sh in parallel (one work dir per case; the binary of each record is built once and
# shared through an obj symlink).   run_bound_pkg_par.sh OUT BUILT_NEW_WORK    FLEET only (ot-run).
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"
O=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd); BN=$(cd "${2:?work dir holding the built new-record binary}" && pwd)
export PATH="$HOME/.local/opentallas-tools/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 JOBS=${JOBS:-12}
NEW=results/rtl/kv_pair_apply_m3_1205; OLD=results/rtl/kv_pair_cobind_d2_1205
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
one() { # name record builtdir [args]
  local n=$1 rec=$2 b=$3; shift 3
  mkdir -p "$O/$n/src_nu4_rec"; ln -sfn "$b/src_nu4_rec/obj" "$O/$n/src_nu4_rec/obj"
  bash "$H/run_rec.sh" "$O/$n" "$rec" "$rec/d2d_cal_image.svh" "$rec/kv_profile/kv_dcal_r0_c0.viamap.hex" "$rec/kvin/bench_events.txt.gz" \
       --kv-record "$rec" --bound-onet --ncyc "$N" --skip-build "$@" > "$O/$n.run.log" 2>&1
  row "$O/$n/rec.json" "$n" $? > "$O/$n.row"
}
for e in 12 13 14 15 16 17; do one new_epb$e $NEW "$BN" --ctl-bound --epb $e & done
one new_nofdi $NEW "$BN" --ctl-bound --ctl-no-fdi &
# old record: build + matched-settings run, then its controls on the same binary
bash "$H/run_rec.sh" "$O/old" "$OLD" "$OLD/d2d_cal_image.svh" "$OLD/kv_profile/kv_dcal_r0_c0.viamap.hex" "$OLD/kvin/bench_events.txt.gz" \
     --kv-record "$OLD" --bound-onet --ncyc "$N" > "$O/old.run.log" 2>&1
row "$O/old/rec.json" old_rec $? > "$O/old.row"
for e in 10 11 12 14; do one old_epb$e $OLD "$O/old" --ctl-bound --epb $e & done
one old_nofdi11 $OLD "$O/old" --ctl-bound --ctl-no-fdi --epb 11 &
wait
cat "$O"/*.row > "$O/cases.tsv"; cat "$O/cases.tsv"
echo PAR-DONE
