#!/bin/bash
set -euo pipefail
route=$(pwd)
source "$route/require-fleet.sh"
out="$route/synth"
kit="$out/kit"
base="$kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
replay_log=$(realpath "$1")
case "$replay_log" in "$route"/*) ;; *) exit 2;; esac
grep -Fxq 'SVCRT_REPLAYED_CTS_COMPLETE' "$replay_log"
grep -Fq 'OT_CLOCK_FAMILY: missing unique active clock edge' "$kit/run_route.log"
for file in 4_1_replayed_cts.odb 4_1_replayed_cts.sdc; do
    test -s "$base/$file"
    test "$base/$file" -nt "$base/4_1_before_tap_balance.odb"
done
for file in 4_1_cts.odb 4_cts.odb 4_cts.sdc 5_1_grt.odb; do
    test ! -e "$base/$file"
done
history=$(mktemp -d "$out/provenance/failed-native-cts.XXXXXX")
for artifact in "$kit/resume.json" "$kit/run_route.log" "$kit/FAIL_route" \
                "$out/audit" "$out/export" "$out/postroute-audit.log"; do
    if [[ -e "$artifact" ]]; then mv -T "$artifact" "$history/${artifact##*/}"; fi
done
ln "$base/4_1_replayed_cts.odb" "$base/4_1_cts.odb"
# GRT's FF prepass may replace this working checkpoint.
cp --reflink=auto "$base/4_1_cts.odb" "$base/4_cts.odb"
cp -p "$base/4_1_replayed_cts.sdc" "$base/4_cts.sdc"
sha256sum "$base/4_1_before_tap_balance.odb" "$base/4_1_before_tap_balance.sdc" \
          "$base/4_1_replayed_cts.odb" "$base/4_1_replayed_cts.sdc" "$replay_log" \
          > "$history/replay.sha256"
python3 -I - "$kit" "$history" <<'PY'
import json
import socket
import sys
from pathlib import Path

kit, history = map(Path, sys.argv[1:])
record = json.loads((history / "resume.json").read_text())
record.update({
    "start": "grt",
    "reused_steps": ["synth", "floorplan", "place", "cts"],
    "source": {"host": socket.gethostname(), "kit": str(kit)},
    "cts_replay_receipt": str(history / "replay.sha256"),
})
temporary = kit / ".resume-grt-replay.tmp"
temporary.write_text(json.dumps(record, indent=2) + "\n")
temporary.replace(kit / "resume.json")
PY

export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
export PATH="$route/bin:$PATH" SIGNOFF_DOCKER="$route/bin/docker"
export OT_LECUNIT=0 OT_LEC_ASYNC=0 OT_KEEP_STAGE_ODBS=1 OT_AUTO_EXPORT=0
img=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
if [[ -s "$kit/orfs_image" ]]; then img=$(head -1 "$kit/orfs_image"); fi
set +e
bash "$out/run_nonroot.sh" "$kit" route 48 8 > "$out/controller-route-replay.log" 2>&1
native_rc=$?
bash "$route/audit.sh" "$out" "$img" 8 > "$out/postroute-audit.log" 2>&1
audit_rc=$?
set -e
printf 'NATIVE_ROUTE_RC=%d AUDIT_RC=%d\n' "$native_rc" "$audit_rc"
if [[ "$native_rc" -ne 0 ]]; then exit "$native_rc"; fi
exit "$audit_rc"
