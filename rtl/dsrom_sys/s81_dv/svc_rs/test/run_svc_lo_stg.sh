#!/bin/bash
# SVC-LO-STG proof (SVC-LO-RTL 12-22): the svc engine in the svc_lo kit configuration (-DOT_SVC_SRX=7 -DOT_SVC_ENG_XS
# -DOT_SVC_BCAST -DOT_SVC_NATIVE_RT2_CALENDAR, H8 head cores) with per-tile taps -DOT_SVC_SRXA=4951 against the SAME
# configuration without it (the form the kits build today).  Offset 0: every input accept and every score / P.V beat
# must match in value AND cycle, under 25 % random input bubbles, and again across mid-run resets held 64, 9 and 1
# cycles; the five SRXMUT controls must each break the lock-step.  Needs docker (verilator/verilator:v5.032); the
# seven builds take about 32 GB each when run together (give --mut '' first for a two-build pass).
# usage: run_svc_lo_stg.sh <repo root> <work dir> [extra svc_srx_lockstep.py arguments]
set -euo pipefail
ROOT=$(realpath "$1"); WORK=$2; shift 2
exec python3 "$ROOT/rtl/dsrom_sys/s81_dv/svc_rs/test/svc_srx_lockstep.py" --root "$ROOT" --work "$WORK" \
    --dut s81 --hcore --eng-xs --bcast --rt2-calendar --srx 7 --srxa 4951 --ref-current --bub 25 \
    --resets '0.37:64,0.61:64;0.43:9;0.52:1' --mut 1,2,3,4,5 "$@"
