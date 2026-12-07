#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=/srv/opentallas-scratch2/claude/CODEX3-LEAFREP
source=epyc10:$lane
final=$source/merged-cache-proof/final.FVYlQzSu
base=asap7/dp_ot_s81sl_leaf__t74/base
out=$(mktemp -d "$PWD/judged.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
mkdir -p "$out/merged/win" "$out/receipt" "$out/original/merged" "kit/run/results/$base" core-pack tools
transfer() {
    rsync -a --partial --compress --compress-choice=zstd --compress-level=1 -e "ssh -o ConnectTimeout=90" "$@"
}
transfer "$final/" "$out/" \
    --include /witness_map.json --include /initial_owner_status.json --include /empty_hierarchy.json \
    --include /merged/ --include /merged/parent_cells.json --include /merged/run_meta.json \
    --include /merged/beol.lydrc --include /merged/win/ --include '/merged/win/*.json' \
    --include '/merged/win/*.lyrdb' --exclude '*'
transfer "$source/merged-cache-proof/tools/judge.py" "$source/merged-cache-proof/import-witness.py" "$PWD/tools/"
transfer "$source/frozen-t74/kit/" "$PWD/kit/" \
    --include '/merged*.py' --include /macros/ --include '/macros/***' --exclude '*'
transfer "$source/frozen-t74/kit/run/results/$base/6_final.def" "$PWD/kit/run/results/$base/"
transfer --link-dest "$PWD/pack" "$source/frozen-t74/core-pack/" "$PWD/core-pack/"
grep -q '^ot-run: RAN on epyc8 .*exit 0$' ownership.otrun.log
sha256sum -c input.sha256
sha256sum -c output.sha256
cmp image.txt <(docker image inspect openroad/orfs:asap7lock --format '{{.Id}}')
ln new_markers.jsonl "$out/original/merged/"
ln net_ownership.json "$out/receipt/"
ln input.sha256 output.sha256 ownership.otrun.log "$out/receipt/"
test "$(find "$out/merged/win" -name '*.lyrdb' | wc -l)" -eq 75
test "$(find "$out/merged/win" -name 'shorts_*.json' | wc -l)" -eq 25
uid=$(id -u)
test "$uid" -ne 0
docker run --rm --user "$uid:$(id -g)" --cpus 4 -e HOME=/tmp \
    -e OT_MDRC_CORE_ODB_MAP=/out/witness_map.json \
    -v "$PWD/kit:/work:ro" -v "$PWD/core-pack:/pack:ro" \
    -v "$PWD/tools:/tools:ro" -v "$out/original:/original:ro" -v "$out:/out" \
    openroad/orfs:asap7lock python3 -I /tools/import-witness.py > "$out/deck_and_witness.log" 2>&1
