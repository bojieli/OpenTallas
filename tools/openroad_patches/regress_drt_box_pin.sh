#!/bin/bash
# tools/openroad_patches/regress_drt_box_pin.sh IMAGE : seconds-long DRT-1231 work-box regression (patch 82).  On an image with
# series_ot8: the cut pin routes with the net still connected (FIXED and ROUTED wiring), DRT-9181 is printed, OT_DRT_BOX_PIN=0
# gives the stock DRT-1231 abort, and the uncut control routes either way.  On an image without patch 82 the script exits 1.
set -euo pipefail
IMG=${1:?image}; here=$(cd "$(dirname "$0")" && pwd); DK=${OT_DOCKER:-docker}; rc=0
run() { # def knob want(done|abort) want-witness(0|1)
  local all out w=0
  all=$($DK run --rm --network none --cpus=1 --memory=4g -v "$here":/in:ro -e SYN_DEF="$1" -e SYN_ITERS=0 -e OT_DRT_BOX_PIN="$2" "$IMG" bash -lc \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /tmp; openroad -no_init -exit /in/regress_drt_box_pin.tcl; if [ -s syn.odb ]; then openroad -python -no_init -exit /in/regress_drt_box_pin_open.py; fi' 2>&1) || true
  out=$(printf '%s\n' "$all" | grep -E '^SYN ' | tr '\n' ' ' | sed 's/ $//') || true
  if printf '%s\n' "$all" | grep -q 'DRT-9181'; then w=1; fi
  if [ "$3" = abort ]; then
    if [[ "$out" == "SYN abort DRT-1231" ]]; then echo "PASS $1 knob=${2:-unset}: $out"; else echo "FAIL $1 knob=${2:-unset}: got '$out' want abort DRT-1231"; rc=1; fi
  else
    if [[ "$out" =~ ^SYN\ done\ violations\ [0-9]+\ SYN\ open\ 0$ ]] && [ $w = "$4" ]; then echo "PASS $1 knob=${2:-unset}: $out witness=$w"
    else echo "FAIL $1 knob=${2:-unset}: got '$out' witness=$w want done, open 0, witness=$4"; rc=1; fi
  fi
}
run drt_box_pin_fixed  "" done 1
run drt_box_pin_routed "" done 1
run drt_box_pin_fixed  0  abort 0
run drt_box_pin_uncut  "" done 0
exit $rc
