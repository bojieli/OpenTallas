#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
cache=$PWD
lane=$(dirname "$PWD")
arm=$lane/frozen-t74
main=$cache/distributed.wGbX7srl
out=$(mktemp -d "$cache/final.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
mkdir -p "$out/merged/win"
for name in merged.gds parent_only.gds macros_only.gds parent_cells.json run_meta.json beol.lydrc; do
    ln "$main/merged/$name" "$out/merged/"
done
ln "$main"/{witness_map,initial_owner_status}.json "$out/"
ln "$main/merged/win/"*.gds "$main/merged/win/"*.lyrdb "$main/merged/win/"*_windows.json "$out/merged/win/"
for i in $(seq 0 3); do ln "$main/merged/win/shorts_$i.json" "$out/merged/win/"; done
if [[ -s "$main/merged/win/shorts_4.json" ]]; then
    ln "$main/merged/win/shorts_4.json" "$out/merged/win/"
fi
for part in epyc8 epyc9 four; do
    host=$part
    src="$lane/t74-merged-shorts"
    if [[ $part == four ]]; then
        [[ ! -s "$out/merged/win/shorts_4.json" ]] || continue
        host=epyc8
        src="$src-four"
    fi
    mkdir -p "$out/$part"
    rsync -a -e "ssh -o ConnectTimeout=90" "$host:$src/" "$out/$part/"         --include /input.sha256 --include /result.sha256 --include /tool.sha256 --include /image.txt         --include /shorts.otrun.log --include /result/ --include '/result/shorts_*.json' --exclude '*'
    grep -q "^ot-run: RAN on $host .*exit 0$" "$out/$part/shorts.otrun.log"
    cmp "$out/$part/image.txt" <(docker image inspect openroad/orfs:asap7lock --format '{{.Id}}')
    (cd "$arm/kit"; sha256sum -c "$out/$part/tool.sha256")
    (cd "$out/merged/win"; sha256sum -c "$out/$part/input.sha256")
    (cd "$out/$part/result"; sha256sum -c "$out/$part/result.sha256")
    ln "$out/$part/result/"shorts_*.json "$out/merged/win/"
done
python3 - "$out/merged/win" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
for i in range(25):
    result=json.loads((p/f"shorts_{i}.json").read_text())
    if not isinstance(result,dict):
        raise ValueError(f"Unexpected short report in window {i}")
PY
if grep -q '^ot-run: RAN on .*exit 0$' inventory.otrun.log 2>/dev/null; then
    inventory=$(sed -n 's/^EVIDENCE_OUTPUT=//p' inventory.otrun.log)
    test "$inventory/merged.gds" -ef "$out/merged/merged.gds"
    test "$inventory/initial_owner_status.json" -ef "$out/initial_owner_status.json"
    sha256sum -c "$inventory/output.sha256"
    ln "$inventory/empty_hierarchy.json" "$out/"
fi
uid=$(id -u)
test "$uid" -ne 0
docker run --rm --user "$uid:$(id -g)" --cpus 6 -e HOME=/tmp     -e OT_MDRC_CORE_ODB_MAP=/out/witness_map.json     -v "$arm/kit:/work:ro" -v "$arm/core-pack:/pack:ro" -v "$cache/tools:/tools:ro" -v "$out:/out"     openroad/orfs:asap7lock bash -c '
        set -euo pipefail
        if [[ ! -s /out/empty_hierarchy.json ]]; then
            klayout -b -r /tools/inventory_pya.py -rd gds_path=/out/merged/merged.gds                 -rd design_name=s81p_ot_s81sl_leaf__t74 -rd policy_path=/out/initial_owner_status.json                 -rd count_path=/out/empty_hierarchy.json
        fi
        exec python3 -I /tools/judge.py
    ' > "$out/deck_and_witness.log" 2>&1
