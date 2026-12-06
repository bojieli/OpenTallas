#!/bin/bash
set -eu
D=/srv/opentallas-scratch2/claude/CODEX2-QCSEAM
A=$D/integrate/guarded
export PYTHONDONTWRITEBYTECODE=1 QCSEAM_FAST_READOUT=1
export QCSEAM_INPUTS=/srv/opentallas-scratch2/claude/PARENT-HOLD/qc TARGETS=$D/fast/integrated/targets.json ECO_SPEC=$A/spec.json
python3 "$D/fast/dual_sta.py" --top "$D/fast/integrated/top.v" --tree "$D/clock/fullrefine" --parts "$D/integrate/refined/parts" --out "$A/measure" --setup-uncertainty 0 --threads 4
python3 "$D/integrate/check_trial.py" "$A/measure/die_sta.json" "$TARGETS" "$A/verified.json"
