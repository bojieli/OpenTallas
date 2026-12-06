#!/bin/bash
# Resume the same legal t4 with native reset taps and without the optional T2 search.
set -euo pipefail
route=$(pwd)
source "$route/../require-fleet.sh"
out="$route/synth"
kit="$out/kit"
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base="$kit/run/results/$rel"
source_root=/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4
remote="epyc13:$source_root"
backup="$route/../checkpoint-backup/base"
copy=(rsync -aH --protect-args -e 'ssh -o ConnectTimeout=90 -o BatchMode=yes')
test ! -e "$kit/resume.json"
mkdir -p "$base" "$out/provenance" "$backup"
"${copy[@]}" -- "epyc8:$source_root/checkpoint-backup/base/" "$backup/"
(cd "$backup" && sha256sum -c placement-seed.sha256 && sha256sum -c legal-place.sha256)
"${copy[@]}" --exclude /run/ --exclude /run_route.log --exclude '/.kwrs_done.*' \
    --exclude '/lec_async.*' --include /lec_async.sh --exclude /lec_equiv/ \
    --exclude /cell_census.jsonl --exclude /resume.json --exclude '/FAIL_*' \
    "$remote/synth/kit/" "$kit/"
"${copy[@]}" -- "$remote/synth/kit/lec_async.sh" "$kit/"
"${copy[@]}" --recursive -- "$remote/synth/kit/run/objects" "$kit/run/"
"${copy[@]}" --include '/1*' --exclude '*' "$remote/synth/kit/run/results/$rel/" "$base/"
"${copy[@]}" -- "$remote/synth/run_nonroot.sh" "$remote/synth/input.json" "$remote/synth/flow-scripts" "$out/"
"${copy[@]}" -- "$remote/synth/provenance/clock-window.json" "$remote/synth/provenance/signoff-active-sha256.txt" "$out/provenance/"
for name in bin audit.sh audit-geometry.sh coverage.py fresh.tcl short_scan.py receipt.py clock_period.py tap_sink_receipt.py; do
    "${copy[@]}" -- "$remote/$name" "$route/"
done
ln "$backup/3_5_place_dp.odb" "$base/3_place.odb"
ln "$backup/3_place.sdc" "$base/3_place.sdc"
ln "$backup/2_floorplan.odb" "$base/2_floorplan.odb"
ln "$backup/2_floorplan.sdc" "$base/2_floorplan.sdc"
cp -p "$kit/pre_cts.tcl" "$out/provenance/pre_cts.tcl.primary"
python3 -I - "$out" <<'PY'
import hashlib
import json
from pathlib import Path
import sys

out = Path(sys.argv[1])
kit = out / "kit"
hook = kit / "pre_cts.tcl"
program = hook.read_text()
before = "uplevel #0 {source /work/rst_tree.tcl}"
assert program.count(before) == 1
hook.write_text(program.replace(before, 'puts "SVCRT_STOCK_RESET preserve registered reset taps; optional T2 topology search disabled"'))
base = next((kit / "run/results/asap7").glob("*/base"))
def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()
record = {
    "start": "cts",
    "reused_steps": ["synth", "floorplan", "place"],
    "source": {"host": "epyc13", "kit": "/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/synth/kit"},
    "candidate": "stock reset with native reset taps and native post-CTS removal repair",
    "checkpoint_sha256": {f: digest(base/f) for f in ("3_place.odb", "3_place.sdc")},
    "pre_cts_primary_sha256": digest(out/"provenance/pre_cts.tcl.primary"),
    "pre_cts_candidate_sha256": digest(hook),
}
(kit/"resume.json").write_text(json.dumps(record, indent=2)+"\n")
PY
python3 -I "$kit/env_provenance.py" check "$kit"
export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
export PATH="$route/bin:$PATH" SIGNOFF_DOCKER="$route/bin/docker"
export OT_LECUNIT=0 OT_LEC_ASYNC=0 OT_KEEP_STAGE_ODBS=1 OT_AUTO_EXPORT=0
img=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
if [[ -s "$kit/orfs_image" ]]; then img=$(head -1 "$kit/orfs_image"); fi
set +e
bash "$out/run_nonroot.sh" "$kit" route 48 8 > "$out/controller-route.log" 2>&1
native_rc=$?
bash "$route/audit.sh" "$out" "$img" 8 > "$out/postroute-audit.log" 2>&1
audit_rc=$?
set -e
printf 'NATIVE_ROUTE_RC=%d AUDIT_RC=%d\n' "$native_rc" "$audit_rc"
if [[ "$native_rc" -ne 0 ]]; then exit "$native_rc"; fi
exit "$audit_rc"
