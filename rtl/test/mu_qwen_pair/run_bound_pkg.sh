#!/bin/bash
# KV-PAIR 12-06: package-delay and station controls of the linked pair bench AS BOUND (run_bound_m3.sh vehicle, same records).
#   run_bound_pkg.sh OUT            FLEET only (ot-run).  Writes OUT/cases.tsv; exit 0 = every case ran (verdicts are data).
# new = results/rtl/kv_pair_apply_m3_1205 (link phy 6, CAL_OFS -10); old = results/rtl/kv_pair_cobind_d2_1205 (phy 5, CAL_OFS -8:
# byte-identical include to the image the m5 row gate installed, sha256 c4a857e65bbd).
# Cases (the bound vehicle = QC FDI glue station each way + epoch path KV relay 5 + package P + QC relay 5; EPB = 10 + P):
#   new/rec        matched, declared package P = 3 (EPB 13)                         expectation PASS
#   new/epbN       same binary, +EPB=N: package P = N - 10 edges, N = 9..17         measures the package window of the image
#   new/nofdi      same binary, station removed (+QCFDI=0), P = 3                   expectation link fault
#   old/rec        both dies on the phy-5 / -8 image, bound vehicle, P = 3          expectation link fault (debt 1)
#   old/epbN       phy-5 image over N = 10..13                                      is there ANY package that admits it as bound
#   old/nofdi11    phy-5 image, no station, EPB 11                                  the 12-03 PASS assumption (control of the vehicle)
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"
O=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd)
export PATH="$HOME/.local/opentallas-tools/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 JOBS=${JOBS:-12}
NEW=results/rtl/kv_pair_apply_m3_1205; OLD=results/rtl/kv_pair_cobind_d2_1205
N=${BOUND_PKG_NCYC:-2941486}
: > "$O/cases.tsv"
one() { # workdir record tag [args]
  local w=$1 rec=$2 tag=$3; shift 3
  bash "$H/run_rec.sh" "$O/$w" "$rec" "$rec/d2d_cal_image.svh" "$rec/kv_profile/kv_dcal_r0_c0.viamap.hex" "$rec/kvin/bench_events.txt.gz" \
       --kv-record "$rec" --bound-onet --ncyc "$N" --tag "$tag" "$@" > "$O/$w.$tag.run.log" 2>&1
  local rc=$?
  cp "$O/$w/manifest.json" "$O/$w/$tag.manifest.json" 2>/dev/null
  python3 - "$O/$w/$tag.json" "$w/$tag" "$rc" >> "$O/cases.tsv" <<'PY'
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
  tail -1 "$O/cases.tsv"
}
one new $NEW rec
for e in 9 10 11 12 14 15 16 17; do one new $NEW epb$e --skip-build --ctl-bound --epb $e; done
one new $NEW epb13 --skip-build --ctl-bound --epb 13
one new $NEW nofdi --skip-build --ctl-bound --ctl-no-fdi
one old $OLD rec
for e in 10 11 12 13 14; do one old $OLD epb$e --skip-build --ctl-bound --epb $e; done
one old $OLD nofdi11 --skip-build --ctl-bound --ctl-no-fdi --epb 11
echo PKG-DONE
