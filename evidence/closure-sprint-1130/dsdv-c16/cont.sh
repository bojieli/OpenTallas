#!/usr/bin/env bash
# S81-DSDVDENS continuation: after the 16-type XR reseat gate is READY, one private GRT probe per type (probe-only, candidate plan).
set -uo pipefail
D=/srv/opentallas-scratch2/claude; W=$D/S81-DSDVDENS-CL1130; cd $W
S=$D/S81-INT-R3/formG/source_s81_formG2_hp_1130; RT=11f6dea6835c; R=$D/rt/$RT
while systemctl --user is-active --quiet s81-dsdv-c16-xr-gate-1130; do sleep 60; done
python3 -I - <<'PY' || { echo "gate not READY"; exit 1; }
import json; r=json.load(open('gate/ROW-READY.json')); print(r['verdict'], r.get('why')); assert r['verdict']=='READY'
PY
# one launcher per type: the live config is fetched immediately before private-spec, then run-item at once (ENV-PROVENANCE)
cat > one.sh <<ONE
#!/usr/bin/env bash
set -uo pipefail
cd $W; T=\$1; mkdir -p pilot/\$T
ssh -n -o BatchMode=yes -o ControlPath=none intel2 'git -C ~/coord show HEAD:autopilot/kit_wave.json' > pilot/\$T/live.json
OT_LANE=S81-DSDVDENS python3 -I $R/tools/autopilot/kit_wave.py private-spec s81 \$T --config $W/pilot/\$T/live.json --tree $S --plan $W/gate/plan.json --no-plan-bundle --bind-out $W/gate/bind --src-manifest on --lane S81-DSDVDENS --rt $RT --goal grt --probe-only --priority die --host epyc8 --out $W/pilot/\$T > pilot/\$T/spec.log 2>&1 || { echo "\$T private-spec FAILED"; tail -5 pilot/\$T/spec.log; exit 1; }
OT_LANE=S81-DSDVDENS exec python3 -I $R/tools/autopilot/kit_wave.py run-item $W/pilot/\$T/spec.json > pilot/\$T/run.log 2>&1
ONE
for T in $(tr , ' ' < types.txt); do
  systemd-run --user --collect --unit=s81-dsdv-xr-grt-$T --working-directory=$W --setenv=PATH="$PATH" --setenv=HOME="$HOME" /usr/bin/bash $W/one.sh $T
  sleep 20
done
echo launched
