#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$(dirname "$PWD")
lane=$(dirname "$arm")
source=epyc8:$lane/t74-trim-window
original="$PWD/baseline"
native=$(sed -n 's/^EVIDENCE_OUTPUT=//p' "$arm/trimmed-merged.otrun.log")/merged
grep -q '^ot-run: RAN on .*exit 0$' stream-verify.otrun.log
cmp "$native/parent_cells.json" "$original/parent_cells.json"
cmp "$native/beol.lydrc" "$original/beol.lydrc"
out=$(mktemp -d "$PWD/judged-delta.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
mkdir -p "$out/merged" "$out/import"
cp -al "$original/win" "$out/merged/win"
ln "$native/"{beol.lydrc,run_meta.json,parent_cells.json} "$out/merged/"
ln "$PWD/"{merged,parent_only,macros_only}.gds "$out/merged/"
ln "$original/"{witness_map,initial_owner_status,empty_hierarchy}.json "$out/"
ln stream-delta.otrun.log stream-verify.otrun.log "$out/"
rsync -a -e "ssh -o ConnectTimeout=90" "$source/" "$out/import/" \
    --include /window-compare.otrun.log --include /parent-shorts.otrun.log \
    --include /run/ --include /run/window-verdict.json --include /run/trimmed_11.lyrdb \
    --include /parent-replay/ --include /parent-replay/results.sha256 --include /parent-replay/parent_delta.json \
    --include /parent-replay/win/ --include /parent-replay/win/parent_only_11.gds \
    --include /parent-replay/win/parent_only_11.lyrdb --include /parent-replay/win/shorts_11.json --exclude '*'
grep -q '^ot-run: RAN on epyc8 .*exit 0$' "$out/import/window-compare.otrun.log"
grep -q '^ot-run: RAN on epyc8 .*exit 0$' "$out/import/parent-shorts.otrun.log"
(cd "$out/import"; sha256sum -c parent-replay/results.sha256)
python3 - "$out" <<'PY'
import hashlib
import json
from pathlib import Path
import sys
out = Path(sys.argv[1])
def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()
r = json.loads((out / "import/run/window-verdict.json").read_text())
assert r["target_before"] == 6 and r["target_after"] == 0 and not r["all_added_by_category"]
assert r["before_sha256"] == sha(out / "merged/win/merged_11.lyrdb")
assert r["after_sha256"] == sha(out / "import/run/trimmed_11.lyrdb")
meta = json.loads((out / "merged/run_meta.json").read_text())
assert meta["parent_def_sha256"] == "bf2d38a320cae21e54f63ca6570064aded0ca2db09c34d800ce868a082b9da56"
receipt = {
    "reused": "All windows outside the two rectangle edits, plus the unchanged macro-only windows and hierarchy inventory",
    "new": "Window 11 merged and parent-only deck reports, and its cross-hierarchy short report",
    "proof": "Native streams independently equal the exact byte-preserving GDS rectangle edits after normalization. The only edited rectangles lie wholly inside window 11.",
    "trimmed_parent_def_sha256": meta["parent_def_sha256"],
}
(out / "reuse_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
PY
ln "$out/import/run/trimmed_11.lyrdb" "$out/merged/win/merged_11.lyrdb.new"
mv "$out/merged/win/merged_11.lyrdb.new" "$out/merged/win/merged_11.lyrdb"
for name in parent_only_11.lyrdb shorts_11.json; do
    ln "$out/import/parent-replay/win/$name" "$out/merged/win/$name.new"
    mv "$out/merged/win/$name.new" "$out/merged/win/$name"
done
uid=$(id -u)
test "$uid" -ne 0
entry=/tools/judge.py
mounts=()
if grep -q '^ot-run: RAN on .*exit 0$' prewitness.otrun.log 2>/dev/null; then
    (cd "$arm/kit"; sha256sum -c "$OLDPWD/prewitness/input.sha256")
    (cd prewitness; sha256sum -c output.sha256)
    cmp prewitness/image.txt <(docker image inspect openroad/orfs:asap7lock --format '{{.Id}}')
    mounts=(-v "$PWD/prewitness:/prewitness:ro" -v "$PWD/judge-from-prewitness.py:/prejudge.py:ro")
    entry=/prejudge.py
fi
docker run --rm --user "$uid:$(id -g)" --cpus 6 -e HOME=/tmp "${mounts[@]}" \
    -e OT_MDRC_CORE_ODB_MAP=/out/witness_map.json \
    -v "$arm/kit:/work:ro" -v "$arm/core-pack:/pack:ro" \
    -v "$lane/merged-cache-proof/tools:/tools:ro" -v "$out:/out" \
    openroad/orfs:asap7lock python3 -I "$entry" > "$out/deck_and_witness.log" 2>&1
