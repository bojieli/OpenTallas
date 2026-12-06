#!/usr/bin/env bash
set -euo pipefail
test "$(id -u)" -ne 0
batch=${1:?batch number required}
mkdir -p dispatch
test -s core/merged.gds.json
case "$batch" in
    1) names=(61d58a29 1a4ecfd1 8cd17350) ;;
    2) names=(9d13c03e b353a1f9 a0a3c821) ;;
    3) names=(ec7b6d5a de788517 207cb033) ;;
    4) names=(94e09c2c baafcca6 fba3ac39 e8692919) ;;
    *) exit 2 ;;
esac
status=0
for sha in "${names[@]}"; do
    row=(inputs/*__"$sha")
    test "${#row[@]}" -eq 1
    if ! python3 -u run_row.py "${row[0]##*/}" >> "dispatch/batch-$batch.log" 2>&1; then status=1; fi
done
exit "$status"
