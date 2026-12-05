#!/bin/bash
# KV-PERIOD-C: pair control-plane co-simulation of the QC compute face and the KV die AS BOUND (run mode rec: no period,
# first-token, admission or image override; run_pair.py rec writes WORK/manifest.json and check_pair.py audits it).
# FLEET only (ot-run).   usage: run_rec.sh WORK RECORD CIMG KVIAMAP EVENTS [run_pair rec args]
#   RECORD   image record directory           CIMG     the D2D include the bound u_cseq reads (must match the RTL)
#   KVIAMAP  KV dcal profile ROM content      EVENTS   compiled KV programme event list of that record (.txt or .gz)
# CALIB (env) = committed checker offsets (face events relative to the compiled layer start); default the 2026-12-03
# aligned run's, so a run cannot calibrate its own misalignment away.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"
W=$(mkdir -p "${1:?WORK}" && cd "$1" && pwd); REC=${2:?RECORD}; CIMG=${3:?CIMG}; KVIA=${4:?KVIAMAP}; EV=${5:?EVENTS}; shift 5
CALIB=${CALIB:-results/rtl/kv_cosim_mu_1203/logs/aln.json}
export PYTHONDONTWRITEBYTECODE=1
python3 "$H/run_pair.py" --work "$W" --jobs "${JOBS:-12}" rec --record "$REC" --cimg "$CIMG" --kviamap "$KVIA" --events "$EV" "$@"
TAG=rec; a=("$@"); for ((i = 0; i < ${#a[@]}; i++)); do [ "${a[i]}" = --tag ] && TAG=${a[i+1]}; done
grep -q '^rc 0$' "$W/$TAG.out"
python3 "$H/check_pair.py" --log "$W/$TAG.log" --calib "$CALIB" --require-pass --manifest "$W/manifest.json" --out "$W/$TAG.json" | tail -1
