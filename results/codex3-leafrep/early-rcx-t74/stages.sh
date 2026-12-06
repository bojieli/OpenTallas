#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 64 --threads 8 --hosts epyc10 --dir "$PWD" -- bash extract.sh > extract.otrun.log 2>&1
rc=0
ot-run --mem 64 --threads 8 --hosts epyc10 --dir "$PWD" -- env KIT="$PWD/kit" THREADS=8 bash "$PWD/evidence/job.sh" timing > timing.otrun.log 2>&1 || rc=$?
[[ $rc -le 1 ]]
ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$PWD" -- python3 "$PWD/stage2.py" "$PWD" > stage2.otrun.log 2>&1
