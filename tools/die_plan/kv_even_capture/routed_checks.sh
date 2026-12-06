#!/usr/bin/env bash
# Run in the private detail kit after starting its admitted ORFS job.
set -euo pipefail
host=$1
case "$host" in epyc7|epyc8|epyc9|epyc10|epyc13) ;; *) exit 2 ;; esac
while [[ ! -s fresh.log ]]; do
    if grep -Eq 'ot-run: (RAN|NOT COMPLETED|NOT RUN)' admission.log; then
        [[ -s fresh.log ]] || { echo "Final database export stage did not complete"; exit 1; }
    fi
    sleep 45
done
mkdir routed-checks-started
run_check() {
    local tag=$1 mem=$2 threads=$3
    shift 3
    OT_LANE=CODEX2-KVEVEN ot-run --hosts "$host" --threads "$threads" --mem "$mem" \
       --dir "$PWD" -- "$@" > "routed-$tag.log" 2>&1 &
    local client=$! unit=""
    while kill -0 "$client" 2>/dev/null; do
        unit=$(sed -n 's/.*admitted on .* as \(oth-[^ ]*\) after.*/\1/p' "routed-$tag.log" | head -1)
        [[ -n $unit ]] && break
        sleep 10
    done
    if [[ -n $unit ]]; then
        printf '%s\t%s\t%s\n' "$host" "$unit" "$tag" >> routed-units.tsv
        local msg="RUN [CODEX2-KVEVEN -> COORD] $host $unit $PWD routed $tag."
        ssh -o ConnectTimeout=90 intel2 "bash ~/coord/bin/post.sh CODEX2-KVEVEN '$msg'" </dev/null
    fi
    wait "$client"
}
run_check timing 16 6 bash measure.sh final & timing=$!
run_check shorts 48 2 bash shorts.sh & shorts=$!
run_check merged 64 8 bash merged.sh & merged=$!
failed=0
for p in "$timing" "$shorts" "$merged"; do wait "$p" || failed=1; done
exit "$failed"
