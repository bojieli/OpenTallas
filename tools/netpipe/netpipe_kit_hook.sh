#!/bin/bash
# netpipe_kit_hook.sh: the NETPIPE step of a kit flow (logic: netpipe_kit.py beside it).  Called by a patched run_kit.sh
# only when the kit carries netpipe.conf (opt-in OT_NETPIPE; without it neither the kit nor the runner differs by one byte).
# Host side throughout: netpipe_run.sh and the timing measure start their own ORFS containers.
#   netpipe_kit_hook.sh pre-run KIT GOAL MEM CPUS RUNNER   before the runner's work: place if needed, pre / post insertion; exit 100 = restart
#                                                          101 = netpiped DB without a rendered-review verdict: stop after GRT
#   netpipe_kit_hook.sh end KIT GOAL RC [SIGNOFF]          after sign-off: records, measured stage; 100 = run the route, 102 = WAIT-VISUAL
#   netpipe_kit_hook.sh enable KIT RUNNER [--mode M ..]    opt a PRIVATE copy of an existing kit in (writes KIT/run_kit_netpipe.sh)
exec python3 -I "$(dirname "$(readlink -f "$0")")/netpipe_kit.py" "$@"
