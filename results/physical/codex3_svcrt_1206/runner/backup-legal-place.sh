#!/bin/bash
set -euo pipefail
test -n "${OT_HEAVY_UNIT:-}"
lane=$(pwd)
cd synth/kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base
files=(3_5_place_dp.odb 3_place.sdc)
for file in "${files[@]}"; do test -s "$file" && test ! -e "$file.1"; done
sha256sum "${files[@]}" > "$lane/legal-place.sha256"
dest=/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/checkpoint-backup/base
rsync -aH --protect-args -e 'ssh -o ConnectTimeout=90 -o BatchMode=yes' \
    -- "${files[@]}" "$lane/legal-place.sha256" "epyc8:$dest/"
ssh -o ConnectTimeout=90 -o BatchMode=yes epyc8 "cd '$dest' && sha256sum -c legal-place.sha256"
