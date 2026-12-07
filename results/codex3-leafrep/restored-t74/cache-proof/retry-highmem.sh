#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
out=$PWD/clip
(cd "$out"; sha256sum -c ../input.sha256)
python3 - "$out" <<'PY' > "$out/missing.list"
from pathlib import Path
from xml.etree import ElementTree
import sys
p=Path(sys.argv[1])
for clip in (p/"clips.list").read_text().splitlines():
    try:
        ElementTree.parse(p / Path(clip).with_suffix(".lyrdb"))
    except (OSError, ElementTree.ParseError):
        print(clip)
PY
if [[ -s "$out/missing.list" ]]; then
    uid=$(id -u)
    test "$uid" -ne 0
    docker run --rm --user "$uid:$(id -g)" --cpus 4 --memory 116g -e HOME=/tmp -v "$out:/out" openroad/orfs:asap7lock         bash -c '
            set -euo pipefail
            cd /out
            while read -r clip; do
                klayout -b -r /out/beol.lydrc -rd in_gds="/out/$clip" -rd report_file="/out/${clip%.gds}.lyrdb" > "/out/${clip%.gds}.retry.log" 2>&1
                test -s "/out/${clip%.gds}.lyrdb"
            done < missing.list
        ' > deck-retry.log 2>&1
fi
(
    cd "$out"
    while read -r clip; do sha256sum "${clip%.gds}.lyrdb"; done < clips.list
) > output.sha256
cat input.sha256 output.sha256
