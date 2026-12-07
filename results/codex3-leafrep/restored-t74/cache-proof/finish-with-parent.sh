#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
cache=$PWD
lane=$(dirname "$PWD")
arm=$lane/frozen-t74
main=$cache/recovered.06vB47cX
out=$(mktemp -d "$cache/distributed.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
mkdir -p "$out/merged/win"
for f in merged.gds parent_only.gds macros_only.gds parent_cells.json run_meta.json beol.lydrc; do
    ln "$main/merged/$f" "$out/merged/"
done
ln "$main"/{witness_map,initial_owner_status}.json "$out/"
ln "$main/merged/win/"*.gds "$main/merged/win/"*_windows.json     "$main/merged/win/"merged_*.lyrdb "$main/merged/win/"macros_only_*.lyrdb "$out/merged/win/"
for host in epyc8 epyc9; do
    remote="$lane/t74-parent-deck"
    mkdir -p "$out/$host"
    rsync -a -e "ssh -o ConnectTimeout=90" "$host:$remote/" "$out/$host/"         --include /input.sha256 --include /output.sha256 --include /image.txt         --include /parent-deck.otrun.log --include /clip/ --include '/clip/*.lyrdb' --exclude '*'
    grep -q "^ot-run: RAN on $host .*exit 0$" "$out/$host/parent-deck.otrun.log"
    cmp "$out/$host/image.txt" <(docker image inspect openroad/orfs:asap7lock --format '{{.Id}}')
    (cd "$out/merged/win"; ln ../beol.lydrc .; sha256sum -c "$out/$host/input.sha256")
    (cd "$out/$host/clip"; sha256sum -c "$out/$host/output.sha256")
    ln "$out/$host/clip/"parent_only_*.lyrdb "$out/merged/win/"
    mv "$out/merged/win/beol.lydrc" "$out/$host/beol.input.lydrc"
done
python3 - "$out/merged/win" <<'PY'
import sys
from pathlib import Path
from xml.etree import ElementTree
p=Path(sys.argv[1])
for role in ("merged","macros_only","parent_only"):
    for i in range(25):
        ElementTree.parse(p / f"{role}_{i}.lyrdb")
PY
uid=$(id -u)
test "$uid" -ne 0
docker run --rm --user "$uid:$(id -g)" --cpus 6 -e HOME=/tmp     -e OT_MDRC_CORE_ODB_MAP=/out/witness_map.json     -v "$arm/kit:/work:ro" -v "$arm/core-pack:/pack:ro"     -v "$cache/tools:/tools:ro" -v "$out:/out" openroad/orfs:asap7lock     bash /tools/finish-deck.sh > "$out/deck_and_witness.log" 2>&1
