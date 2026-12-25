#!/bin/bash
# c6_arm_stage_core.sh ROOT BASE_PLAN OUTDIR   (KV-AREA-SYSIO 12-08, COORD decision)
# C6 arm rows in order: reset staging row (rows_kv_hostrst_stages) -> clock bays (check_spine_clock --add-bays)
# -> core_tx settle row (rows_kv_coretx_settle: pins file + LEF / LIB of the re-hardened qkd_hr_core_tx) -> G0 with --band-base.
#   ROOT       writable OT_REPO_ROOT tree holding every file BASE_PLAN references and, after the new files are merged to main,
#              plan_of_record/pins/qkd_hr_core_tx_pins_sa.json + kvd24_hr_views_1209/qkd_hr_core_tx
#   BASE_PLAN  composed C6 plan inside ROOT/physical/die_plan/qwen_kvsys/plan_of_record
# Bind side (not a plan row): hub_Wi parent from bind/kv_host_wi/parent_stations_spec_c6_sa.json (wrappers_sa), die_rst_n -> settled.
# Env: OT_TOOLS (default: this script's dir), OT_KV_RECORD (REFLOOR plan), OT_OLD_ROOT (tree with the plan's current pins file).
set -e
ROOT=$(readlink -f $1); IN=$(readlink -f $2); mkdir -p $3; O=$(readlink -f $3)
T=${OT_TOOLS:-$(cd $(dirname $0) && pwd)}
P=$ROOT/physical/die_plan/qwen_kvsys/plan_of_record; REC=${OT_KV_RECORD:-$P/plan_row_REFLOOR-KV.json}
export PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT=$ROOT; cd $ROOT
python3 -B $T/rows_kv_hostrst_stages.py $IN $O/a.json $O/rep_hostrst.json --base $REC | cut -c1-200
python3 -B $T/check_spine_clock.py $O/a.json --add-bays $O/b.json --report $O/rep_clock.json | tail -1
python3 -B $T/rows_kv_coretx_settle.py $O/b.json $O/plan_c6_stage_core.json $O/rep_coretx.json --repo-root $ROOT ${OT_OLD_ROOT:+--old-root $OT_OLD_ROOT}
python3 -B $T/check.py $O/plan_c6_stage_core.json --quiet --out $O/g0 --repo-root $ROOT --band-base $IN || true
sha256sum $O/plan_c6_stage_core.json | cut -c1-12
