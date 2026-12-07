#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
main=$PWD/recovered.06vB47cX
while [[ ! -s "$main/merged/verdict.json" ]]; do
    left=$(find "$main/merged/win" -maxdepth 1 -name 'merged_*.lyrdb' -type f -size +0 | wc -l)
    if [[ $left -eq 25 ]]; then
        done_hosts=0
        for host in epyc8 epyc9; do
            if ssh -n -o ConnectTimeout=30 "$host" "grep -q '^ot-run: RAN on $host .*exit 0\$' '$lane/t74-parent-deck/parent-deck.otrun.log'"; then
                done_hosts=$((done_hosts+1))
            fi
        done
        [[ $done_hosts -eq 2 ]] && break
    fi
    sleep 45
done
[[ ! -s "$main/merged/verdict.json" ]] || exit 0
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
status=0
ot-run --mem 64 --threads 6 --hosts epyc10 --dir "$PWD" -- bash "$PWD/finish-with-parent.sh" > distributed.otrun.log 2>&1 || status=$?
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
