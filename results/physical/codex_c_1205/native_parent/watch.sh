#!/bin/bash
set -eu
k=$(realpath "$1")
host=${2:-epyc7}
dir="$k/measure"
r=$(echo "$k"/run/results/asap7/*/base)
launch() {
    local mem=$1 cores=$2 log=$3
    shift 3
    OT_LANE=CODEX-C ~/.local/bin/ot-run --hosts "$host" --mem "$mem" --threads "$cores" --dir "$dir" -- "$@" > "$dir/$log.otrun.log" 2>&1
}
for stage in 4_1_cts 5_1_grt; do
    until [ -s "$r/$stage.odb" ]; do
        if grep -q 'ot-run: RAN on' "$k/flow.log"; then exit 1; fi
        sleep 45
    done
    launch 32 8 "$stage" bash "$dir/measure.sh" "$k" "$dir" "$stage" &
done
while ! grep -q 'ot-run: RAN on' "$k/flow.log"; do sleep 45; done
grep -q 'exit 0$' "$k/flow.log"
launch 96 16 finish bash "$dir/finish.sh" "$k"
launch 48 12 fresh bash "$dir/fresh.sh" "$k" "$dir" &
launch 32 8 final_sta bash "$dir/measure.sh" "$k" "$dir" 6_final &
launch 128 16 merged bash /dev/shm/CODEX-C/hier_gds/merge_parent.sh "$k" "$r/6_final.def" "$k/merged" &
wait
