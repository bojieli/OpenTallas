#!/bin/bash
set -euo pipefail
h=/srv/opentallas-scratch2/claude/CODEX2-DSDV/nh
mode=$1
args=(-v "$h/qual/base:/base:ro" -v "$h/qual/$mode:/out" -v "$h/kit:/work:ro" -v "$h/kit/nomcap:/nomcap:ro" -e OT_NOMCAP_DIR=/nomcap)
run=(-threads 4 -no_init -exit /out/run.tcl)
case $mode in
 tt|ff) args+=(-v "$h/qual/$mode/sdcdir:/sdc:ro"); run=(-threads 4 -no_init -exit /out/session.tcl);;
 scan) args+=(-e SS_DB=/base/6_final.odb -e SS_OUT=/out/result.json); run=(-python -exit /out/short_scan.py);;
 rcx|pg|drc) ;;
 *) exit 2;;
esac
exec docker run --rm --user "$(id -u):$(id -g)" "${args[@]}" sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad "${run[@]}"
