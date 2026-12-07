#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$PWD
base=asap7/dp_ot_s81sl_leaf__t60/base
terminal='^ot-run: (RAN on|NOT RUN|OT-RUN-CANCEL)'
failed='^ot-run: (RAN on .*exit [1-9][0-9]*|NOT RUN|OT-RUN-CANCEL)'
until grep -Eq "$terminal" stage2.otrun.log 2>/dev/null; do
    if grep -Eq "$failed" reroute.otrun.log finish.otrun.log clock_def.otrun.log 2>/dev/null; then exit 1; fi
    sleep 40
done
grep -q '^ot-run: RAN on .*exit 0$' stage2.otrun.log
grep -q '^  "timing_pass": true,' stage2.otrun.log || exit 0
grep -q '^  "router_drc": 0,' stage2.otrun.log || exit 0
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
submit() {
    local stage=$1 memory=$2 threads=$3 script=$4
    shift 4
    ot-run --mem "$memory" --threads "$threads" --hosts epyc10 --dir "$arm" -- \
        env JOB_BASE="$base" KIT="$arm/kit" THREADS="$threads" \
        bash "$arm/evidence/$script" "$@" > "$stage.otrun.log" 2>&1
}
submit fresh 96 8 job.sh fresh &
fresh=$!
submit short 32 4 packed_scan.sh &
short=$!
submit merged 64 8 job.sh merged &
merged=$!
passed=0
wait "$short" || passed=1
wait "$merged" || passed=1
if [[ $passed -eq 0 ]]; then
    ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$arm" -- \
        python3 "$arm/academic_export.py" "$arm" > export.otrun.log 2>&1
    grep '^SIGNED_EXPORT_MANIFEST=' export.otrun.log
fi
wait "$fresh"
