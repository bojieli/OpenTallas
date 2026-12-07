#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
main=$PWD/recovered.06vB47cX
finished() {
    local host=$1 dir=$2 job=$3
    if [[ $dir == t74-parent-deck ]] && [[ -s "$PWD/parent-receipts/$host/output.sha256" ]]; then
        return 0
    fi
    if grep -q '^ot-run: RAN on .*exit 0$' "$PWD/deck-receipts/$dir/$host/retain.otrun.log" 2>/dev/null; then
        return 0
    fi
    ssh -n -o ConnectTimeout=30 "$host" "grep -q '^ot-run: RAN on $host .*exit 0\$' '$lane/$dir/$job.otrun.log'"
}
while [[ ! -s "$main/merged/verdict.json" ]]; do
    local_count=$(find "$main/merged/win" -maxdepth 1 -name 'merged_*.lyrdb' -type f -size +0 | wc -l)
    assembly=local
    tail_source=local
    if [[ $local_count -ne 25 ]]; then
        assembly=waiting
        if [[ -s "$main/merged/win/merged_10.lyrdb" && -s "$main/merged/win/merged_11.lyrdb" ]] &&
           finished epyc8 t74-assembled-deck assembled-deck && finished epyc9 t74-assembled-deck assembled-deck; then
            if [[ -s "$main/merged/win/merged_0.lyrdb" && -s "$main/merged/win/merged_1.lyrdb" ]]; then
                assembly=distributed
            elif finished epyc9 t74-assembled-deck-tail assembled-deck; then
                assembly=distributed
                tail_source=distributed
            fi
        fi
    fi
    if [[ $assembly != waiting ]] && finished epyc8 t74-parent-deck parent-deck; then
        if finished epyc8 t74-parent-deck-b parent-deck; then
            shard_b=epyc8
            break
        fi
        if finished epyc9 t74-parent-deck parent-deck; then
            shard_b=epyc9
            break
        fi
    fi
    sleep 45
done
[[ ! -s "$main/merged/verdict.json" ]] || exit 0
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
status=0
ot-run --mem 64 --threads 6 --hosts epyc10 --dir "$PWD" -- bash "$PWD/finish-with-parent.sh" "$shard_b" "$assembly" "$tail_source" > distributed.otrun.log 2>&1 || status=$?
out=$(sed -n 's/^EVIDENCE_OUTPUT=//p' distributed.otrun.log)
if [[ $status -le 1 && -s "$out/merged/verdict.json" ]]; then
    reply=$(python3 - "$out/merged/verdict.json" <<'PY'
import json,sys
with open(sys.argv[1]) as fh:
    d=json.load(fh)
print(d["verdict"],d.get("new_hardcore"),d.get("new_parent"),d.get("new_unchecked"),d.get("parent_def_sha256"))
PY
)
    line="- $(date -u +%FT%TZ) MILESTONE CODEX3-LEAFREP | Standard restored t74 filled merged BEOL verified on exact standard DEF with checked distributed parent-window receipts. Verdict and counts $reply. Receipt epyc10:$out/merged/verdict.json."
    printf '%s\n' "$line" | ssh -o ConnectTimeout=90 intel2 'tee -a ~/coord/lanes/posts/CODEX3-LEAFREP.md >> ~/coord/lanes/posts/MILESTONES.md'
fi
exit "$status"
