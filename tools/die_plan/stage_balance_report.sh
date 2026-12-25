#!/bin/bash
# stage_balance_report.sh KIT_GEN_DIR OUT_DIR   report-only stage balancer on the kit's place DB (TOOL-STAGEBAL).
# Read-only on the kit (mounted ro).  Output: OUT_DIR/stage_balance.json, stage_balance_moves.tsv, stage_balance_extract.tsv,
# run.log.  Every OT_STAGEBAL_* and SB_* variable of the caller is passed in.  Run under ot-run (heavy: loads the full DB).
set -euo pipefail
K=$(readlink -f "$1"); mkdir -p "$2"; O=$(readlink -f "$2"); here=$(cd "$(dirname "$0")" && pwd)
odb=$(ls "$K"/run/results/asap7/*/base/${SB_ODB:-3_place.odb} | head -1)
[ -s "$odb" ] || { echo "no ${SB_ODB:-3_place.odb} under $K" >&2; exit 2; }
cp "$here/stage_balance.tcl" "$here/stage_balance.py" "$here/stage_balance_report.tcl" "$O/"
envs=(-e SB_HERE=/out -e OT_STAGEBAL_OUT=/out)
while IFS='=' read -r n _; do envs+=(-e "$n"); done < <(env | grep -E '^(OT_STAGEBAL_|SB_)' | grep -v -E '^(OT_STAGEBAL_OUT|SB_HERE)=')
run="make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=${SB_CORES:-8} LOG_DIR=/out/logs OBJECTS_DIR=/out/objects CORNERS= RUN_SCRIPT=/out/stage_balance_report.tcl run"
docker run --rm --name "sbr-$$" --cpus="${SB_CORES:-8}" --memory="${SB_MEM:-80}g" "${envs[@]}" \
  -v "$K":/work:ro -v "$O":/out -w /OpenROAD-flow-scripts/flow "${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}" \
  bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; $run; rc=\$?; chown -R $(id -u):$(id -g) /out; exit \$rc" > "$O/run.log" 2>&1 || { tail -5 "$O/run.log"; exit 1; }
grep -a -E '^STAGEBAL' "$O/run.log"
grep -a -q STAGEBAL_REPORT_DONE "$O/run.log"
