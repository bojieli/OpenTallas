#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
src=/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/frozen-t74
base=asap7/dp_ot_s81sl_leaf__t74/base
out=$(mktemp -d "$PWD/report.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
rsync -e "ssh -o ConnectTimeout=90" --relative "epyc10:$src/./kit/run/results/$base/6_final.odb" "epyc10:$src/./kit/run/logs/$base/5_2_route.json" "epyc10:$src/./evidence/fresh.tcl" "epyc10:$src/./evidence/count_drc.py" "$PWD/"
uid=$(id -u)
test "$uid" -ne 0
docker run --rm --user "$uid:$(id -g)" --cpus 8 --memory 50g -e HOME=/tmp -v "$PWD/evidence:/audit:ro" -v "$PWD/kit:/work:ro" -v "$out:/out" openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 8 -no_init -exit /audit/fresh.tcl' > "$out/fresh.log" 2>&1
python3 "$PWD/evidence/count_drc.py" "$PWD/kit/run/results/$base/6_final.odb" "$PWD/kit/run/logs/$base/5_2_route.json" "$out"
