#!/bin/bash
set -eu
arm=$1
s=/dev/shm/CODEX-R
o=$s/$arm
k=/srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b/gen/serdes__t1__clb45db5be
export OT_LANE=CODEX-R
while ! grep -qs '^CAPSKEW_ROUTE_DONE' "$o/route.log"; do
    if grep -qsE '^\[ERROR|^Error:|^ot-run: RAN .*exit [1-9]' "$o/driver.log" "$o/route.log"; then exit 1; fi
    sleep 30
done
test -s "$o/5_2_route.odb"
test ! -s "$o/unrouted.txt"
~/.local/bin/ot-run --hosts intel2 --mem 96 --threads 8 --disk 12 --dir "$s" --stage "$k" --no-spill -- python3 "$s/extract.py" "$k" "$o" > "$o/extract.log" 2>&1
test -s "$o/6_final.spef"
for corner in tt ff; do
    ~/.local/bin/ot-run --hosts intel2 --mem 68 --threads 4 --disk 1 --dir "$s" --stage "$k" --no-spill -- python3 "$s/census.py" "$k" "$corner" "$o" "$o" > "$o/$corner.log" 2>&1 &
    pids+=("$!")
done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
exit "$rc"
