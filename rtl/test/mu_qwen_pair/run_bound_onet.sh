#!/bin/bash
set -euo pipefail
out=${1:?scratch directory}
testcase=${2:?matched, old-kv, old-compute or wrong-period}
# PAIR-FDI 12-05: the same four cases on another pair (run_bound_m2.sh): BOUND_OLD / BOUND_NEW records, BOUND_OLD_VIA the old
# KV calendar ROM content, BOUND_EVENTS / BOUND_OLD_EVENTS the compiled KV programme event list of each record.
old=${BOUND_OLD:-results/rtl/kv_img_mu833_1203_onet}
new=${BOUND_NEW:-results/rtl/kv_bound_onet_1205}
events=${BOUND_EVENTS:-results/rtl/kv_period_1203/cosim_after/kvin/bench_events.txt.gz}
compute=$new
kv=$new
via=$new/kv_profile/kv_dcal_r0_c0.viamap.hex
args=(--bound-onet)
case $testcase in
 matched) [ -z "${BOUND_MATCHED_NCYC:-}" ] || args+=(--ncyc "$BOUND_MATCHED_NCYC");;
 old-kv) kv=$old; via=${BOUND_OLD_VIA:-physical/die_plan/qwen_kvsys/dcal_rom/profiles/cal_pair_onet_1203/kv_dcal_r0_c0.viamap.hex}; events=${BOUND_OLD_EVENTS:-$events}; args+=(--ncyc 12000);;
 old-compute) compute=$old; args+=(--ncyc 12000);;
 wrong-period) args+=(--ctl-compute-period 293376 --ncyc 310000);;
 *) exit 2;;
esac
export PATH="$HOME/.local/opentallas-tools/bin:$PATH"
bash rtl/test/mu_qwen_pair/run_rec.sh "$out" "$compute" "$compute/d2d_cal_image.svh" "$via" "$events" --kv-record "$kv" "${args[@]}"
python3 - "$out/rec.json" "$testcase" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
link=r['d2d_link']
if sys.argv[2]=='matched':
    assert r['rec']['verdict']=='PASS' and link['ok']
    # MCS traces admission and token-segment starts only (m_sg asserted).
    assert link['epb']==13 and link['kv_minus_compute_master_cal_start']==[[-10,12]]
    assert link['c_sent']==link['k_got'] and link['k_sent']==link['c_got']
else:
    assert r['rec']['bench_verdict']=='FAIL' and link['master_faults']
    if sys.argv[2]=='wrong-period':
        assert link['master_faults'][0][0] > 293376
PY
