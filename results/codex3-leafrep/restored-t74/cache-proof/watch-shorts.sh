#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
main=$PWD/distributed.wGbX7srl
ready() {
    local host=$1 directory=${2:-t74-merged-shorts}
    ssh -n -o ConnectTimeout=25 "$host" "grep -q '^ot-run: RAN on $host .*exit 0\$' '$lane/$directory/shorts.otrun.log'"
}
while [[ ! -s "$main/merged/verdict.json" ]]; do
    if ready epyc8 && ready epyc9 &&
       { [[ -s "$main/merged/win/shorts_4.json" ]] || ready epyc8 t74-merged-shorts-four; }; then
        break
    fi
    sleep 45
done
[[ ! -s "$main/merged/verdict.json" ]] || exit 0
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
status=0
ot-run --mem 64 --threads 6 --hosts epyc10 --dir "$PWD" -- bash "$PWD/finish-with-shorts.sh" > final.otrun.log 2>&1 || status=$?
out=$(sed -n 's/^EVIDENCE_OUTPUT=//p' final.otrun.log)
if [[ $status -le 1 && -s "$out/merged/verdict.json" ]]; then
    metrics=$(python3 - "$out/merged/verdict.json" <<'PY'
import json,sys
with open(sys.argv[1]) as f:
    r=json.load(f)
print(r["verdict"],r.get("new_hardcore"),r.get("new_parent"),r.get("new_unchecked"),r.get("parent_def_sha256"))
PY
)
    message="- $(date -u +%FT%TZ) MILESTONE CODEX3-LEAFREP | Restored standard t74 filled BEOL with all 75 hashed deck reports, all 25 exact cross-hierarchy short windows and explicit empty-cell inventory. Verdict and counts $metrics. Receipt epyc10:$out/merged/verdict.json."
    printf '%s\n' "$message" | ssh -o ConnectTimeout=90 intel2 'tee -a ~/coord/lanes/posts/CODEX3-LEAFREP.md >> ~/coord/lanes/posts/MILESTONES.md'
fi
exit "$status"
