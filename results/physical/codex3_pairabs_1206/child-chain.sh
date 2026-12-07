#!/bin/bash
# Keep the expensive access stage on disk before admitting detail-route memory.
set -euo pipefail
lane=$PWD
suffix=$1
source_arm=hg-reharden
if [[ $suffix != e0 ]]; then source_arm=hg-reharden-$suffix; fi
out=$source_arm-retry
mkdir -p "$out"
if [[ ! -s $out/5_1_pin_access.odb ]]; then
  ot-run --hosts localhost --mem 15 --threads 4 --dir "$lane" -- bash child-split.sh "resume-seeds/$source_arm" "$out" "$suffix" access >"$out/access.job.log" 2>&1
fi
ot-run --hosts localhost --mem 40 --threads 4 --dir "$lane" -- bash child-split.sh "resume-seeds/$source_arm" "$out" "$suffix" route >"$out/job.log" 2>&1
ot-run --hosts localhost --mem 24 --threads 4 --dir "$lane" -- bash child-export.sh "$out" >"$out/export.job.log" 2>&1
