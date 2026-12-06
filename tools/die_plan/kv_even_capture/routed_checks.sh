#!/usr/bin/env bash
# Run in the private detail kit after starting its admitted ORFS job.
set -euo pipefail
host=$1
case "$host" in epyc7|epyc8|epyc9|epyc10|epyc13) ;; *) exit 2 ;; esac
base=run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
final_ready() {
    [[ -s "$base/6_final.odb" && -s "$base/6_final.def" && -s "$base/6_final.spef" ]] || return 1
    grep -q 'RCX-0443.*nets finished' admission.log || return 1
    [[ $(tail -n 1 "$base/6_final.def") == 'END DESIGN' ]] || return 1
    [[ $(tail -n 1 "$base/6_final.spef") == '*END' ]] || return 1
    # Require a completed report or a full minute without a write to the SPEF.
    [[ -s fresh.log ]] || (( $(date +%s) - $(stat -c %Y "$base/6_final.spef") >= 60 ))
}
until final_ready; do
    if grep -Eq 'ot-run: (RAN|NOT COMPLETED|NOT RUN)' admission.log; then
        final_ready || { echo "Final database export stage did not complete"; exit 1; }
    fi
    sleep 45
done
if ! mkdir routed-checks-started 2>/dev/null; then
    [[ -d routed-checks-started ]] && exit 0
    exit 1
fi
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
