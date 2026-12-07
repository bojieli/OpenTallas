#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
cache=$PWD
lane=$(dirname "$PWD")
arm=$lane/frozen-t74
seed=$arm/evidence/merged.xRXjtBkk
standard=$seed/merged
[[ $(cut -d ' ' -f1 macros.normalized.sha256) == c43dca13f01ada1e7731ece3bb16157039e6198aacebf732df0b700ea65712ac ]]
ssh -n -o ConnectTimeout=90 epyc9 "cat /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/merged-cache-proof/macros.normalized.sha256" | cmp - macros.normalized.sha256
ssh -n -o ConnectTimeout=90 epyc9 "awk '{print \$1}' /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/merged-cache-proof/placement_deck.sha256" | cmp - <(awk '{print $1}' placement_deck.sha256)
./normalize_gds "$standard/macros_only.gds" | sha256sum | cmp - macros.normalized.sha256
sha256sum -c placement_deck.sha256
[[ $(find reference -maxdepth 1 -name 'macros_only_*.gds' -type f | wc -l) -eq 25 ]]
[[ $(find reference -maxdepth 1 -name 'macros_only_*.lyrdb' -type f | wc -l) -eq 25 ]]
out=$(mktemp -d "$cache/recovered.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
mkdir -p "$out/merged/win"
for f in merged.gds parent_only.gds macros_only.gds parent_cells.json run_meta.json beol.lydrc; do
    ln "$standard/$f" "$out/merged/"
done
cp "$seed/owner_status.json" "$out/initial_owner_status.json"
ln "$seed/witness_map.json" "$out/"
ln reference/macros_only_* "$out/merged/win/"
for role in merged parent_only; do
    if [[ $(find "$standard/win" -maxdepth 1 -name "${role}_*.gds" -type f | wc -l) -eq 25 ]]         && cmp -s "reference/macros_only_windows.json" "$standard/win/${role}_windows.json"; then
        ln "$standard"/win/"${role}_"*.gds "$standard/win/${role}_windows.json" "$out/merged/win/"
    fi
done
uid=$(id -u)
test "$uid" -ne 0
run=(docker run --rm --user "$uid:$(id -g)" --cpus 6 -e HOME=/tmp     -e OT_MDRC_CORE_ODB_MAP=/out/witness_map.json     -v "$arm/kit:/work:ro" -v "$arm/core-pack:/pack:ro"     -v "$cache/tools:/tools:ro" -v "$out:/out" openroad/orfs:asap7lock)
for role in merged parent_only; do
    if [[ ! -s "$out/merged/win/${role}_windows.json" ]]; then
        "${run[@]}" klayout -b -r /work/merged_gds_drc_pya.py -rd mode=window             -rd "in_gds=/out/merged/$role.gds" -rd cells_json=/out/merged/parent_cells.json             -rd margin_um=5 -rd "out_prefix=/out/merged/win/$role" > "$out/$role.clip.log" 2>&1
    fi
    cmp "$out/merged/win/${role}_windows.json" reference/macros_only_windows.json
done
"${run[@]}" bash /tools/windows.sh > "$out/deck_and_witness.log" 2>&1
