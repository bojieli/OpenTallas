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
for shard in a b assembly_a assembly_b assembly_tail; do
    host=epyc8
    remote="$lane/t74-parent-deck"
    if [[ $shard == b ]]; then
        host=$1
        [[ $host == epyc8 ]] && remote="$remote-b"
    fi
    if [[ $shard == assembly_* ]]; then
        [[ ${2:-local} == distributed ]] || continue
        remote="$lane/t74-assembled-deck"
        if [[ $shard == assembly_b || $shard == assembly_tail ]]; then
            host=epyc9
        fi
        if [[ $shard == assembly_tail ]]; then
            [[ ${3:-local} == distributed ]] || continue
            remote="$remote-tail"
        fi
    fi
    staged="$cache/deck-receipts/${remote##*/}/$host"
    if [[ ${remote##*/} == t74-parent-deck ]]; then staged="$cache/parent-receipts/$host"; fi
    if [[ -s "$staged/output.sha256" ]] &&
       { [[ ${remote##*/} == t74-parent-deck ]] ||
         grep -q '^ot-run: RAN on .*exit 0$' "$staged/retain.otrun.log" 2>/dev/null; }; then
        cp -al "$staged" "$out/part-$shard"
    else
        mkdir -p "$out/part-$shard"
        rsync -a -e "ssh -o ConnectTimeout=90" "$host:$remote/" "$out/part-$shard/"             --include /input.sha256 --include /output.sha256 --include /image.txt             --include /parent-deck.otrun.log --include /assembled-deck.otrun.log --include /clip/ --include '/clip/*.lyrdb' --exclude '*'
    fi
    report_log=parent-deck.otrun.log
    [[ $shard == assembly_* ]] && report_log=assembled-deck.otrun.log
    grep -q "^ot-run: RAN on $host .*exit 0$" "$out/part-$shard/$report_log"
    cmp "$out/part-$shard/image.txt" <(docker image inspect openroad/orfs:asap7lock --format '{{.Id}}')
    (cd "$out/merged/win"; ln ../beol.lydrc .; sha256sum -c "$out/part-$shard/input.sha256")
    (cd "$out/part-$shard/clip"; sha256sum -c "$out/part-$shard/output.sha256")
    for report in "$out/part-$shard/clip/"*.lyrdb; do
        [[ -s "$out/merged/win/${report##*/}" ]] || ln "$report" "$out/merged/win/"
    done
    mv "$out/merged/win/beol.lydrc" "$out/part-$shard/beol.input.lydrc"
done
if [[ ! -s "$out/merged/win/merged_12.lyrdb" ]]; then
    old="$lane/merged-cache-proof"
    verifier='grep "  merged_12.gds$"'
    ssh -n -o ConnectTimeout=90 epyc9 "$verifier '$old/clips.exact.sha256'" |
        (cd "$out/merged/win"; sha256sum -c -)
    prior=/srv/opentallas-scratch2/claude/CODEX2-LEAF74/evidence/merged.bHCEdiLS/merged/win
    expected=$(ssh -n -o ConnectTimeout=90 epyc9 "sha256sum '$prior/merged_12.lyrdb'" | cut -d " " -f1)
    [[ $(sha256sum clip-reference/merged_12.lyrdb | cut -d " " -f1) == "$expected" ]]
    ln clip-reference/merged_12.lyrdb "$out/merged/win/"
fi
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
