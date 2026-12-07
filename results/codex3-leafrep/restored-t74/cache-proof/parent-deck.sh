#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
first=$1
last=$2
source=/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/merged-cache-proof/recovered.06vB47cX/merged
out=$PWD/clip
mkdir -p "$out"
for index in $(seq "$first" "$last"); do printf 'parent_only_%d.gds\n' "$index"; done > clips.list
ssh_args=(ssh -o ConnectTimeout=90)
rsync -a --compress --compress-choice=zstd --compress-level=1 -e "${ssh_args[*]}"     --files-from clips.list "epyc10:$source/win/" "$out/"
rsync -a -e "${ssh_args[*]}" "epyc10:$source/beol.lydrc" "$out/"
test "$(sha256sum "$out/beol.lydrc" | cut -d ' ' -f1)" = d8b963c69872510159604162dd0c0585d97ea58e51940b2cabffed20fdd50ea9
cp clips.list "$out/"
(
    cd "$out"
    sha256sum beol.lydrc
    while read -r clip; do sha256sum "$clip"; done < clips.list
) > input.sha256
uid=$(id -u)
test "$uid" -ne 0
image=openroad/orfs:asap7lock
docker image inspect "$image" --format '{{.Id}}' > image.txt
docker run --rm --user "$uid:$(id -g)" --cpus 6 -e HOME=/tmp -v "$out:/out" "$image" bash -c '
    set -euo pipefail
    cd /out
    xargs -P 3 -I{} bash -c '"'"'
       clip=$1
       klayout -b -r /out/beol.lydrc -rd in_gds="/out/$clip" -rd report_file="/out/${clip%.gds}.lyrdb" > "/out/${clip%.gds}.log" 2>&1
       test -s "/out/${clip%.gds}.lyrdb"
    '"'"' _ {} < clips.list
' > deck.log 2>&1
(
    cd "$out"
    while read -r clip; do sha256sum "${clip%.gds}.lyrdb"; done < clips.list
) > output.sha256
cat input.sha256 output.sha256
