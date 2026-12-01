#!/bin/bash
# ta_dump.sh GEN_DIR ODB OUT_TSV [split|nosplit]   (TOOL-TAPASSIGN lane runner; docker openroad/orfs:asap7lock)
# GEN_DIR is mounted as /work (the kit hook paths); the kit's OT_* exports from config.mk are passed as env.
# split (default) = REPLAY: clock_taps.tcl runs to its tap-assign hook and OUT_TSV is the kit's own dump at that point (stage hook), with
# the kit's verdict on it in OUT_TSV.log and tap_assign.json / .assign.tsv beside it.  nosplit = the unsplit placement (grid study).
set -euo pipefail
G=$(readlink -f "$1"); ODB=$(readlink -f "$2"); OUT=$3; MODE=${4:-split}
T=$(dirname "$(readlink -f "$0")")
OD=$(dirname "$(readlink -f "$OUT")"); mkdir -p "$OD"
ENVF=$(mktemp -p "$OD" ta_env.XXXX)
grep -E '^export (OT_[A-Z0-9_]+)[[:space:]]*=' "$G/config.mk" | sed -E 's/^export ([A-Z0-9_]+)[[:space:]]*=[[:space:]]*(.*)$/\1=\2/' > "$ENVF"
SPLIT=""; [ "$MODE" = split ] && SPLIT=/work/clock_taps.tcl
# the kit's TT liberty set (config.mk TC_LIB_FILES, make variables expanded) and the placed SDC beside the ODB, for the passes that use STA
cfgv() { grep -E "^export $1[[:space:]]*=" "$G/config.mk" | head -1 | sed -E 's/^[^=]*=[[:space:]]*//'; }
LIBS=$(cfgv TC_LIB_FILES); NL=$(cfgv TC_NLDM_LIB_FILES)
LIBS=${LIBS//\$(TC_NLDM_LIB_FILES)/$NL}; LIBS=${LIBS//\$(PLATFORM_DIR)//OpenROAD-flow-scripts/flow/platforms/asap7}
SDC=${ODB%.odb}.sdc; SDCM=(); SDCE=""
[ -f "$SDC" ] && { SDCM=(-v "$SDC:/in/db.sdc:ro"); SDCE=/in/db.sdc; }
docker run --rm --env-file "$ENVF" -e OT_TA_ODB=/in/db.odb -e OT_TA_OUT=/out/$(basename "$OUT") -e OT_TA_CLOCK_TAPS=$SPLIT -e "OT_TA_LIBS=$LIBS" -e OT_TA_SDC=$SDCE \
  -v "$ODB:/in/db.odb:ro" "${SDCM[@]}" -v "$G:/work:ro" -v "$T:/ta:ro" -v "$OD:/out" openroad/orfs:asap7lock bash -lc \
  "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit /ta/tap_assign_dump.tcl > /out/$(basename "$OUT").log 2>&1; rc=\$?; chown -R $(id -u):$(id -g) /out; exit \$rc"
rm -f "$ENVF"
grep -a 'OT_TAP_ASSIGN' "$OUT.log" | tail -4
