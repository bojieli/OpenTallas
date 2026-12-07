#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
arm=$lane/frozen-t74
standard=$arm/evidence/merged.xRXjtBkk/merged
while true; do
    if [[ -s "$standard/verdict.json" ]]; then
        exit 0
    fi
    if grep -Eq '^ot-run: (RAN on|NOT RUN)' "$arm/merged.otrun.log"; then
        break
    fi
    if cmp -s reference/macros_only_windows.json "$standard/win/merged_windows.json" &&
       cmp -s reference/macros_only_windows.json "$standard/win/parent_only_windows.json" &&
       [[ $(find "$standard/win" -maxdepth 1 -name 'merged_*.gds' -type f | wc -l) -eq 25 ]] &&
       [[ $(find "$standard/win" -maxdepth 1 -name 'parent_only_*.gds' -type f | wc -l) -eq 25 ]]; then
        break
    fi
    sleep 30
done
until grep -Eq '^ot-run: (RAN on|NOT RUN)' stage-reference.otrun.log; do sleep 30; done
grep -q '^ot-run: RAN on .*exit 0$' stage-reference.otrun.log
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
status=0
ot-run --mem 72 --threads 6 --hosts epyc10 --dir "$PWD" -- bash "$PWD/recover.sh" > recovered.otrun.log 2>&1 || status=$?
out=$(sed -n 's/^EVIDENCE_OUTPUT=//p' recovered.otrun.log)
if [[ $status -le 1 && -s "$out/merged/verdict.json" ]]; then
    reply=$(python3 - "$out/merged/verdict.json" <<'PY'
import json,sys
with open(sys.argv[1]) as f:
    d=json.load(f)
print(d["verdict"],d.get("new_hardcore"),d.get("new_parent"),d.get("new_unchecked"),d.get("parent_def_sha256"))
PY
)
    line="- $(date -u +%FT%TZ) MILESTONE CODEX3-LEAFREP | Standard restored t74 filled merged BEOL resumed with timestamp-normalized identical macro-only geometry and known deck. Verdict and counts $reply. Receipt epyc10:$out/merged/verdict.json."
    printf '%s\n' "$line" | ssh -o ConnectTimeout=90 intel2 'tee -a ~/coord/lanes/posts/CODEX3-LEAFREP.md >> ~/coord/lanes/posts/MILESTONES.md'
fi
exit "$status"
