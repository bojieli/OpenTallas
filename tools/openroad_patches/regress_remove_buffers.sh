#!/bin/bash
# TOOL-ORPATCH patch 60 regression runner: regress_remove_buffers.sh IMAGE KIT_DIR ODB_IN_KIT
#   KIT_DIR = a kit with config.mk (TC_LIB_FILES), ODB_IN_KIT = placed DB path relative to KIT_DIR.  Exit 0 = list honoured.
set -euo pipefail
IMG=$1; K=$2; O=$3; H=$(cd "$(dirname "$0")" && pwd)
fail=0
for m in names namelist objs nomatch bare; do
  line=$(${OT_DOCKER:-docker} run --rm --cpus=1 -v "$K":/work:ro -v "$H/regress_remove_buffers.tcl":/r.tcl:ro "$IMG" bash -c \
    "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; L=\$(make --no-print-directory -s -C /OpenROAD-flow-scripts/flow DESIGN_CONFIG=/work/config.mk print-TC_LIB_FILES | sed -n 's/^TC_LIB_FILES *[:=] *//p'); MODE=$m ODB=/work/$O LIBS=\"\$L\" openroad -exit /r.tcl 2>&1 | grep '^RMBUF' | tr '\n' ' '")
  echo "$line"
  st=$(grep -o 'RMBUF mode .*' <<<"$line")
  read -r _ _ _ _ n0 _ n1 _ k _ <<<"$st"
  case $m in
    names|namelist|objs) [ $((n0 - n1)) -eq "$k" ] || { echo "FAIL $m removed $((n0 - n1)) of $k picked"; fail=1; } ;;
    nomatch) { [ "$n1" -eq "$n0" ] && grep -q 'RMBUF_ERR.*9321' <<<"$line"; } || { echo "FAIL nomatch removed $((n0 - n1)) or no RSZ-9321 error"; fail=1; } ;;
    bare) [ "$n1" -lt "$n0" ] || { echo "FAIL bare removed nothing"; fail=1; } ;;
  esac
done
[ $fail -eq 0 ] && echo "RMBUF PASS $IMG" || { echo "RMBUF FAIL $IMG"; exit 1; }
