#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
prior=$1
out=$PWD/retry
lane=$(dirname "$PWD")
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
known=$(sha256sum "$prior/macros_only.gds" | cut -d ' ' -f1)
checked=$(sha256sum "$out/merged/macros_only.gds" | cut -d ' ' -f1)
"$PWD/resume-tools/gds_compare" "$prior/macros_only.gds" "$out/merged/macros_only.gds"
cmp "$prior/parent_cells.json" "$out/merged/parent_cells.json"
cmp "$prior/beol.lydrc" "$out/merged/beol.lydrc"
cmp "$prior/win/macros_only_windows.json" "$out/merged/win/merged_windows.json"
cmp "$prior/win/macros_only_windows.json" "$out/merged/win/parent_only_windows.json"
printf '%s\n' "VERIFIED_MACRO_ONLY_BASELINE_SHA256=$known" "VERIFIED_MACRO_ONLY_CANDIDATE_SHA256=$checked"
docker run --rm --user "$(id -u):$(id -g)" --cpus 6 -e HOME=/tmp -e OT_MDRC_CORE_ODB_MAP=/out/witness_map.json \
    -v "$PWD/kit:/work:ro" -v "$lane/core-pack:/pack:ro" -v "$PWD/resume-tools:/tools:ro" -v "$out:/out" \
    openroad/orfs:asap7lock bash /tools/windows.sh > "$out/deck_and_witness.log" 2>&1
