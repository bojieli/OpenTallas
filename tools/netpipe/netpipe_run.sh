#!/bin/bash
# netpipe_run.sh KITDIR MODE OUTDIR      MODE = pre | post | iter   (heavy: run through ot-run)
# env: NP_TARGET_PS (-42) NP_GUARD_PS NP_REPORT (iter) NP_REQUEST NP_MEM (48 GB) NP_THREADS (8) NP_MAXITER NP_DB NP_STATE
#      NP_LANE_MODE (auto|off) NP_REACH_UM (405) NP_WIN_PS (120).  KITDIR is read only.  Exit 0 done / nothing to do, 3 residue left.
[ $# -eq 3 ] || { echo "usage: netpipe_run.sh KITDIR pre|post|iter OUTDIR" >&2; exit 2; }
exec python3 -B "$(cd "$(dirname "$0")" && pwd)/netpipe.py" run "$1" "$2" "$3"
