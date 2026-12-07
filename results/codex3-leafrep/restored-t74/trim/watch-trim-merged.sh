#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$PWD
source=$(dirname "$PWD")/frozen-t74
base=asap7/dp_ot_s81sl_leaf__t74/base
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' native-trim.otrun.log; do sleep 30; done
grep -q '^ot-run: RAN on .*exit 0$' native-trim.otrun.log
grep -Eq 'MATCHED_TRIMS 3 UNEXPECTED 0$' native-trim.otrun.log
test -s "$arm/trim-clock-audit.json"
mkdir -p "kit/run/results/$base"
rsync -a --link-dest "$source/kit" --exclude /run "$source/kit/" "$PWD/kit/"
ln "$PWD/native/trimmed.def" "kit/run/results/$base/6_final.def"
ln "$PWD/native/trimmed.odb" "kit/run/results/$base/6_final.odb"
cp -al "$source/evidence" "$PWD/evidence"
cp -al "$source/core-pack" "$PWD/core-pack"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 96 --threads 6 --hosts epyc10 --dir "$arm" -- env KIT="$arm/kit" THREADS=6 bash "$arm/evidence/job.sh" merged > trimmed-merged.otrun.log 2>&1
