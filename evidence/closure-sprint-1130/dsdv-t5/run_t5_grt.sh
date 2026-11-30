#!/usr/bin/env bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude
W=$D/S81-DSDVDENS-STRUCTURAL-1130
S=$D/S81-INT-R3/formG/source_s81_formG2_hp_1130
RTP=9cd17f1bc9fc
R=$D/rt/$RTP
B=$W/gate-t5-9cd/bind
T=dsdv_slice_c1x_C__t5
cd "$W"
guard() { [[ $(basename "$(readlink -f "$D/rt/current")") == "$RTP" ]]; }
while systemctl --user is-active --quiet s81-dsdv-t5-xr-reseat-gate-1130; do
  guard || { echo "Promoted runtime changed during scoped gate"; exit 1; }
  sleep 25
done
guard
test "$(cat "$S/.src-manifest.sha256")" = 47de5ed38927f97d2a50187815ed8c1ef2dc7e92bbc0eed9ccc3b8c815e8579c
test -s "$B/bind_tool.json"
ssh -n -o BatchMode=yes -o ControlPath=none intel2 'cat ~/coord/autopilot/kit_wave.json' > live_config.json
plan=$(python3 -I - "$S" "$B" "$RTP" "$T" <<'PY'
import hashlib
import json
from pathlib import Path
import sys

tree, bind, runtime, kind = sys.argv[1:]
receipt = json.loads(Path("gate-t5-9cd/ROW-READY.json").read_text())
assert receipt["verdict"] == "READY", receipt["why"]
assert receipt["types"] == [kind]
assert receipt["rt"]["sha"] == runtime
assert receipt["src_tree"]["path"] == tree
assert receipt["base"]["sha256"] == "1875caac14b77e2427c6a8048dca4dd97954d87b6952ee86c184f0fe41246aa4"
assert len(receipt["rows"]) == 1 and receipt["rows"][0]["sha256"] == "d2d282fcf71d4517bb482346dda4a631ff8058d4fa8ee99f742b3f072d41e9a6"
assert receipt["bind"]["rc"] == 0 and receipt["latency"]["fail"] == 0
candidate = Path(receipt["plan"]["copy"])
assert hashlib.sha256(candidate.read_bytes()).hexdigest() == receipt["plan"]["sha256"]
cfg = json.loads(Path("live_config.json").read_text())
wave = cfg["dies"]["s81"]
assert wave["plan_sha256"].startswith(("c085ccb76d2e", "1875caac14b7")), wave["plan_sha256"]
old = wave["src"]


def rebase(value):
    if isinstance(value, str) and value.startswith(old + "/"):
        return tree + value[len(old):]
    if isinstance(value, list):
        return [rebase(item) for item in value]
    if isinstance(value, dict):
        return {key: rebase(item) for key, item in value.items()}
    return value


wave = rebase(wave)
cfg["dies"]["s81"] = wave
bind_root = Path(tree) / "physical/die_plan/s81/plan_of_record/native_bind"
asbuilt = str(bind_root / "asbuilt_c10b_r11_rstreach2_1129landties.json")
sidecar = str(bind_root / "c10b_r11_rstreach2_landing_1128settle1245.json")
wave.update(src=tree, src_sha="", plan=str(candidate), plan_sha256=receipt["plan"]["sha256"],
            event="s81_formg2_dsdv_t5_xr_reseat_1130", tools_sha=runtime)
wave["kit_rtl"].update(bind_out=bind, asbuilt=asbuilt)
if "asbuilt" in wave:
    wave["asbuilt"] = asbuilt
gen = wave["gen_args"]
gen[gen.index("--clock-landing") + 1] = sidecar
Path("pilot_config.json").write_text(json.dumps(cfg) + "\n")
print(candidate)
PY
)
guard
python3 -I "$R/tools/autopilot/kit_wave.py" private-spec s81 "$T" --config "$W/pilot_config.json"   --tree "$S" --plan "$plan" --no-plan-bundle --bind-out "$B" --src-manifest on   --lane S81-DSDVDENS --rt "$RTP" --goal grt --probe-only --host epyc8 --out "$W/pilot" > physical_spec.log 2>&1
guard
exec python3 -I "$R/tools/autopilot/kit_wave.py" run-item "$W/pilot/spec.json" > physical_run.log 2>&1
