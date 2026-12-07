#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
first=$1
last=$2
lane=/srv/opentallas-scratch2/claude/CODEX3-LEAFREP
source=$lane/merged-cache-proof/distributed.wGbX7srl/merged/win
mkdir -p clips result group_0 group_1
for i in $(seq "$first" "$last"); do
    printf 'parent_only_%d.gds\nmacros_only_%d.gds\n' "$i" "$i"
done > clips.list
printf '%s\n' merged_windows.json >> clips.list
rsync -a --compress --compress-choice=zstd --compress-level=1 -e "ssh -o ConnectTimeout=90"     --files-from clips.list "epyc10:$source/" "$PWD/clips/"
rsync -a -e "ssh -o ConnectTimeout=90"     "epyc10:$lane/frozen-t74/kit/merged_gds_drc_pya.py" "$PWD/"
(cd clips; while read -r name; do sha256sum "$name"; done < ../clips.list) > input.sha256
sha256sum merged_gds_drc_pya.py > tool.sha256
python3 - "$first" "$last" <<'PY'
import json,sys
from pathlib import Path
first,last=map(int,sys.argv[1:])
rows=json.loads(Path("clips/merged_windows.json").read_text())
select=[row for row in rows if first<=row["i"]<=last]
assert sorted(row["i"] for row in select)==list(range(first,last+1))
for j,group in enumerate((select[::2], select[1::2])):
    path=Path(f"group_{j}")
    (path/"merged_windows.json").write_text(json.dumps(group))
    for row in group:
        for role in ("parent_only","macros_only"):
            name=f'{role}_{row["i"]}.gds'
            (path/name).hardlink_to(Path("clips")/name)
PY
uid=$(id -u)
test "$uid" -ne 0
image=openroad/orfs:asap7lock
docker image inspect "$image" --format '{{.Id}}' > image.txt
run=(docker run --rm --user "$uid:$(id -g)" --cpus 4 -e HOME=/tmp -v "$PWD:/out" "$image")
"${run[@]}" bash -c '
    set -euo pipefail
    klayout -b -r /out/merged_gds_drc_pya.py -rd mode=shorts -rd win_dir=/out/group_0 > /out/group_0.log 2>&1 &
    first=$!
    klayout -b -r /out/merged_gds_drc_pya.py -rd mode=shorts -rd win_dir=/out/group_1 > /out/group_1.log 2>&1 &
    second=$!
    wait "$first"
    wait "$second"
'
ln group_*/shorts_*.json result/
(
    cd result
    for i in $(seq "$first" "$last"); do sha256sum "shorts_$i.json"; done
) > result.sha256
