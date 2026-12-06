#!/bin/bash
set -euo pipefail
route=$(pwd)
source "$route/require-fleet.sh"
test -s unkeyed/receipt.json
out="$route/synth"
kit="$out/kit"
rt=/srv/opentallas-scratch2/claude/rt/193e964c8e2d
base="$kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
grep -Fq 'unit oth-ubuntu-2023659-1796547048): exit 0' launch-synth.log
for file in 1_synth.odb 1_synth.sdc 1_2_yosys.v; do
    test -s "$base/$file"
done
test ! -e "$kit/resume.json"
mkdir -p "$out/provenance"
python3 -I - "$route" "$kit" "$base" <<'PY'
import hashlib,json,socket,sys
from pathlib import Path
route,kit,base=map(Path,sys.argv[1:])
def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()
gen=json.loads((route/"gen-evidence.json").read_text())
cfg=json.loads((route/"generation-inputs.json").read_text())
cfg["gen_env"]["OT_S81_SVC_SITE_PACK"]="1"
(route/"inputs-with-overlay.json").write_text(json.dumps(cfg,indent=2)+"\n")
assert digest(route/"inputs/candidate-plan.json")==gen["plan_sha256"]
assert digest(kit/"rtl/s81p_svc_hi_dsdv_svc_rs__t4_bound.sv")==gen["bound_wrapper"]
assert digest(kit/"constraint.sdc")==gen["sdc_sha256"]
record={
    "host": socket.gethostname(), "synth_unit": "oth-ubuntu-2023659-1796547048",
    "plan_sha256": gen["plan_sha256"], "rtl_sha256":gen["bound_wrapper"],
    "input_sdc_sha256":gen["sdc_sha256"],
    "checkpoints":{name:digest(base/name) for name in ["1_synth.odb","1_synth.sdc","1_2_yosys.v"]},
    "equivalence":"PENDING",
}
(kit.parent/"input.json").write_text(json.dumps(record,indent=2)+"\n")
PY
ln "$route/inputs/candidate-plan.json" "$kit/kit_plan.json"
ln "$route/bind_svc_arrival.json" "$kit/row_readiness.json"
cp -p "$rt/tools/autopilot/env_provenance.py" "$kit/env_provenance.py"
cp -p "$rt/tools/autopilot/kit_resume.py" "$kit/kit_resume.py"
for name in config.mk constraint.sdc pre_cts.tcl; do
    cp -p "$kit/$name" "$out/provenance/$name.generated"
    cp "$route/unkeyed/$name" "$kit/$name"
done
cp -p "$base/1_synth.sdc" "$out/provenance/1_synth.sdc.generated"
# ORFS floorplan consumes the synthesis-stage SDC. The corrected SDC is
# self-contained and loads against the same synthesized port/net inventory.
cp "$kit/constraint.sdc" "$base/1_synth.sdc"
cp -p "$route/unkeyed/receipt.json" "$out/provenance/clock-window.json"
python3 -I "$route/provenance.py" "$route/spec/spec.json" "$kit" "$route/inputs-with-overlay.json"
python3 -I "$kit/env_provenance.py" check "$kit"
python3 -I "$kit/kit_preflight.py" "$kit" --plan "$kit/kit_plan.json" --contract --out "$out/provenance/contract_preflight.json"
for core in dsdv_svc_sx_hrow ot_s81_su_smc ot_s81_su_smd_fold2 ot_s81_su_sml_fold2 ot_s81_su_smr; do
    python3 -I "$route/install-view.py" "$kit" "$core" >> "$out/provenance/logic-view-shas.txt"
done
printf '%s\n' '{"start":"floorplan","reused_steps":["synth"],"source":{"host":"epyc13","kit":"/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/synth/kit"},"same_corrected_kit":true,"synth_unit":"oth-ubuntu-2023659-1796547048"}' > "$kit/resume.json"
# Keep the synth copy of ORFS scripts as used. Use a distinct writable copy in route.
out="$route/synth"
SVC_ROUTE_SCRIPTS="$out/flow-scripts"
mv "$SVC_ROUTE_SCRIPTS" "$out/flow-scripts-synth"
cp -p "$kit/signoff.py" "$out/provenance/signoff-native.py"
python3 -I "$route/add-tap-witness.py" "$kit/signoff.py"
sha256sum "$out/provenance/signoff-native.py" "$kit/signoff.py" "$route/add-tap-witness.py" > "$out/provenance/signoff-scripts.sha256"
source "$route/flow-env.sh"
export OT_LEC_ASYNC=0
set +e
bash "$out/run_nonroot.sh" "$kit" route 48 8 > "$out/controller-route.log" 2>&1
native_rc=$?
bash "$route/audit.sh" "$out" "$img" 8 > "$out/postroute-audit.log" 2>&1
audit_rc=$?
set -e
printf 'NATIVE_ROUTE_RC=%d AUDIT_RC=%d\n' "$native_rc" "$audit_rc"
if [ "$native_rc" -ne 0 ]; then exit "$native_rc"; fi
exit "$audit_rc"
