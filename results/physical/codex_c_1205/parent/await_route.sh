#!/bin/bash
set -eu
cd /dev/shm/CODEX-C/parent
while ! grep -q 'ot-run: RAN' parent3.otrun.log; do sleep 45; done
grep -q 'exit 0$' parent3.otrun.log || exit 1
launch() {
    local script=$1 memory=$2 threads=$3
    OT_LANE=CODEX-C ~/.local/bin/ot-run --hosts epyc9 --mem "$memory" --threads "$threads" --dir "$PWD" -- bash "$PWD/$script.sh" > "$script.otrun.log" 2>&1
}
launch finish 80 16
launch fresh 48 16 &
one=$!
launch timing 64 12 &
two=$!
launch merged 128 16 &
three=$!
rc=0
for pid in "$one" "$two" "$three"; do wait "$pid" || rc=1; done
exit "$rc"
