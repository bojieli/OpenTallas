#!/bin/bash
# tools/openroad_patches/regress_drt_top_wrongway.sh IMAGE : seconds-long DRT-0255 regression (patch 80).  Expected on an image with
# series_ot6: M2-M8 knob unset -> abort DRT-0255 (the stock code path), OT_DRT_TOP_WRONGWAY=1 -> 0 violations, M2-M9 unset -> 0.
set -euo pipefail
IMG=${1:?image}; here=$(cd "$(dirname "$0")" && pwd); DK=${OT_DOCKER:-docker}; rc=0
run() { # layers knob expected-line
  local out
  out=$($DK run --rm --cpus=1 --memory=4g -v "$here":/in:ro -e SYN_LAYERS="$1" -e OT_DRT_TOP_WRONGWAY="$2" "$IMG" bash -lc \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /tmp; openroad -no_init -exit /in/regress_drt_top_wrongway.tcl' 2>&1 | grep -E '^SYN ' | tail -n 1) || true
  if [ "$out" = "$3" ]; then echo "PASS layers=$1 knob=${2:-unset}: $out"; else echo "FAIL layers=$1 knob=${2:-unset}: got '$out' want '$3'"; rc=1; fi
}
run M2-M8 "" "SYN abort DRT-0255"
run M2-M8 1 "SYN violations 0"
run M2-M9 "" "SYN violations 0"
exit $rc
