#!/bin/bash
set -euo pipefail
here=$(dirname "$(readlink -f "$0")")
root=/srv/opentallas-scratch2/claude
base=physical/die_plan/s81/plan_s81_formG2f_col3pg_25fb_1201.json
ab=physical/die_plan/s81/plan_of_record/native_bind/asbuilt_formg2e_crs4_lgate_1201.json
receipt="$root/S81-FORMG2/formg2f_col3pg_25fb_gate/ROW-READY.json"
actual_digest=$1
current_rt=$2
source=$3
[[ "$source" == "$root/S81-INT-R3/formG/"* ]]
pinned="$root/rt/$current_rt"
[[ "$(readlink "$root/rt/current")" == "$current_rt" ]]
[[ "$actual_digest" =~ ^[a-f0-9]{64}$ && "$current_rt" =~ ^[a-f0-9]{12}$ ]]
[[ -s "$source/.src-manifest.sha256" && -f "$source/$base" && -f "$source/$ab" ]]
# Repeat the live guard after admission so a superseded waiter never binds.
active=$(bash "$here/current_base.sh")
[[ "$active" == "True $actual_digest $source/$base $source $current_rt" ]]
python3 -I - "$receipt" "$source/$base" "$actual_digest" "$base" "$current_rt" <<'PY'
import hashlib
import json
from pathlib import Path
import sys

receipt, plan, expected, rel, rt = sys.argv[1:]
gate = json.loads(Path(receipt).read_text())
assert gate["verdict"] == "READY"
assert gate["rt"]["sha"] == rt
assert gate["types"] == "all"
assert gate["plan"]["rel"] == rel
assert gate["plan"]["sha256"] == expected == hashlib.sha256(Path(plan).read_bytes()).hexdigest()
assert gate["bind"]["rc"] == gate["bind"]["errors"] == 0
assert gate["latency"]["fail"] == gate["latency"]["unobserved"] == 0
assert gate["g0"]["verdict"] == "PASS"
PY
digest_short=$(printf '%.12s' "$actual_digest")
ops="$here/calendar_ops_$digest_short.json"
if [[ ! -f "$ops" ]]; then
  python3 -I "$here/../stage_formg2f_calendar.py" "$source/$base" "$actual_digest"
fi
out="$here/private_stock_row_gate_$digest_short"_"$current_rt"
[[ ! -e "$out" ]]
wrapper="$root/S81-FORMG2/rows/row_applyops.py"
python3 -I "$pinned/tools/die_plan/row_gate.py" gate \
  --die s81 --src "$source" --base "$base" --asbuilt "$ab" \
  --row "script:$wrapper::{in} {out} {report} $ops" \
  --row-id TOKEN-FRAME-CALENDAR --lane TOKEN --out "$out" --rt "$pinned" \
  --types auto --mem 160 --bind-mem 128 --env OT_BIND_EMIT_JMAX=12 \
  --plan-name plan_s81_formg2f_token_frame_calendar_1201.json --local

# Bind directory is resolved from the exact live S81 receipt after the row
# gate finishes, then checked again against the stock gate's base digest.
baseline=$(ssh -o BatchMode=yes -o ConnectTimeout=5 intel2 python3 -I - <<'PY-BIND'
import json
from pathlib import Path
d = json.loads((Path.home() / "coord/autopilot/kit_wave.json").read_bytes())["dies"]["s81"]
print(d["kit_rtl"]["bind_out"])
PY-BIND
)
active=$(bash "$here/current_base.sh")
[[ "$active" == "True $actual_digest $source/$base $source $current_rt" ]]
mkdir "$out/calendar_readback"
pids=()
for spec in "col_h10 x" "col_h9 x" "col_h9 nx"; do
    read -r master variant <<<"$spec"
    python3 -I "$here/../check_stock_gate_calendar.py" "$master" "$variant" 0 1 "$source" "$baseline" "$out" \
        > "$out/calendar_readback/$master-$variant.log" 2>&1 &
    pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
(( status == 0 ))
python3 -I - "$out" "$here/../../frame_readback" <<'PY-FINAL'
from hashlib import sha256
import json
from pathlib import Path
import sys

out,prior=map(Path,sys.argv[1:])
def get_frames(directory):
    records={}
    for file in sorted(directory.glob("col_h*.json")):
        for frame,record in json.loads(file.read_bytes())["frames"].items():
            assert frame not in records
            records[frame]=record
    return records
actual=get_frames(out/"calendar_readback")
prior=get_frames(prior)
assert len(actual)==len(prior)==72 and actual.keys()==prior.keys()
assert all(v["status"]=="exact-source" and not v["q_skew"] and not v["bf_skew"] for v in actual.values())
diff=[f for f,v in actual.items() if any(v[k]!=prior[f][k] for k in ("Q","BF"))]
assert not diff,diff
q=sum(len(v["Q"]) for v in actual.values())
bf=sum(len(v["BF"]) for v in actual.values())
assert (q,bf)==(864,228),(q,bf)
record=dict(verdict="PASS",frames=72,q_groups=q,bf_groups=bf,previous_qualified_transfer_functions_identical=True,
            scope="exact current emitted native source; physical review and complete token runtime remain outside this gate",
            plan_sha256=sha256((out/"plan.json").read_bytes()).hexdigest())
(out/"calendar_readback/EXACT_SOURCE_CALENDAR.json").write_text(json.dumps(record,indent=2)+"\n")
print("CURRENT_FORMG2F_CALENDAR_PASS",record,flush=True)
PY-FINAL
python3 -I "$here/../price_stock_gate_pipe.py" "$source" "$baseline" "$out" "$pinned"
