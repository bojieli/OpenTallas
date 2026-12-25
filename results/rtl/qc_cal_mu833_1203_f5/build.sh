#!/bin/bash
# KV-CAL-B 12-03: compute-die calendar from the KV boot image of record + cross-die check + RTL playback + mutants
#   build.sh WORK      (from a checkout of this commit; Verilator 5.050; about 8 threads)
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"; W=$(mkdir -p "${1:?WORK}" && cd "$1" && pwd)
export PYTHONDONTWRITEBYTECODE=1 VERILATOR=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
export PATH=$(dirname "$VERILATOR"):$PATH
python3 -m tools.qwen_static_schedule.mu_qc_cal --out "$W/regen" > "$W/regen.log" 2>&1 || exit 2
for f in dv candidate_link; do diff -r "$H/$f" "$W/regen/$f" || exit 3; done
B="python3 -I rtl/test/mu_qwen_seq/mu_opseg_bench.py --work $W/opseg --verilator $VERILATOR --jobs 8"
rc=0
run() { want=$1; out=$2; shift 2; $B "$@" > "$W/$out.out" 2>&1; L=$(grep -m1 '^MU_OPSEG_' "$W/$out.out" | cut -c1-300); echo "$out: $L"
        case "$L" in "$want"*) ;; *) rc=1;; esac; }
run MU_OPSEG_PASS pass_record    --mut 0 --cases kvf5      --full-frames 2 --tag _rec
run MU_OPSEG_PASS pass_candidate --mut 0 --cases kvf5_cand --full-frames 2 --tag _cand
run MU_OPSEG_FAIL mut_rom_collide --mut 0 --cases kvf5_cand --rom-mut collide --tag _collide
run MU_OPSEG_FAIL mut_rom_late    --mut 0 --cases kvf5 --rom-mut late --tag _late
run MU_OPSEG_FAIL mut_leaf24      --mut 24 --cases kvf5 --tag _m24
[ $rc = 0 ] && echo "QC-CAL RTL PLAYBACK: PASS (3 mutants FAIL)" || echo "QC-CAL RTL PLAYBACK: FAIL"
exit $rc
