#!/bin/bash
set -euo pipefail
source ../require-fleet.sh
route=$(pwd -P)
out="$route/synth"
kit="$out/kit"
export PATH="$route/../stock-reset/bin:$PATH"
test -s "$kit/signoff/signoff.json"
test -s "$out/audit/geometry.sha256"
test ! -e "$kit/merged_gds_drc/verdict.json"
sha256sum --check "$out/provenance/stage2-inputs.sha256"
image=$(head -1 "$out/provenance/stage1-image")
mounts=(-v "$kit:/work")
for pack in /srv/opentallas-scratch2/claude/COREGDS-PACK /srv/opentallas-scratch/claude/COREGDS-PACK; do
    if [[ -d "$pack" ]]; then mounts+=(-v "$pack:$pack:ro"); fi
done
cp -p "$route/receipt.py" "$out/receipt.py"
set +e
docker run --rm --cpus=16 --memory=64g --memory-swap=64g \
    "${mounts[@]}" "$image" python3 -I /work/merged_gds_drc.py kit --kit /work --local \
    > "$route/merged.log" 2>&1
merged_rc=$?
set -e
echo "SVCRT_STAGE3_MERGED_RC=$merged_rc"
PATH="$out/bin:$PATH" bash "$out/audit.sh" "$out" "$image" 16 > "$route/receipt.log" 2>&1
