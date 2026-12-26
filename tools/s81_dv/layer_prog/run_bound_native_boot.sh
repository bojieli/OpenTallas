#!/bin/bash
# Current bound die + explicit measured local stages; emits an unsealed prototype.
set -euo pipefail
W=$(cd "$(dirname "$0")/../../.." && pwd)
: "${BOUND:?current strict bind out/ required}"
: "${INVENTORY:?current extended source inventory required}"
: "${ENTRY_PROGRAM:?actual native entry norm programme required}"
: "${ENTRY_ROWS:?actual native entry writes required}"
: "${LEAF_ROUTES:?emitted_leaf_routes report of this bind required (layer_prog/emitted_leaf_routes.py)}"
: "${OUT:?fresh output directory required}"
: "${RESET_AFTER_FAULT:?JSON with the reset length after a fault required (layer_prog/reset_after_fault.py)}"
SOURCE_ROOT=${SOURCE_ROOT:-$W}
MANIFEST=${MANIFEST:-physical/die_plan/s81/bind/asbuilt_b178_coll.json}
case $MANIFEST in /*) M=$MANIFEST;; *) M=$SOURCE_ROOT/$MANIFEST;; esac
. "$W/tools/s81_dv/selected_defines.sh"; ot_s81_manifest_defines "$M" || exit 2
export OT_S81_SELECTED_CHILD_FILES=rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs.sv,rtl/dsrom_sys/s81_dv/slice/ot_s81sl_rstop.sv
python3 "$W/tools/s81_dv/dv_layer_compile.py" --layer L14 --out "$OUT" \
 --bound-control-only --bound "$BOUND" --bound-inventory "$INVENTORY" \
 --bound-source-root "$SOURCE_ROOT" --bound-asbuilt-manifest "$MANIFEST" \
 --bound-local-timing "$W/results/token_pass/bound_control_1026/timing_all_v2.json" \
 --native-entry-program "$ENTRY_PROGRAM" --retime-native-entry --leaf-routes "$LEAF_ROUTES" --compose-native-boot \
 --native-entry-rows "$ENTRY_ROWS" \
 --native-reset-after-fault "$RESET_AFTER_FAULT" \
 --native-boot-cadence "$W/results/token_pass/seqhost_local_1026/host_csr_cadence.json" \
 --native-boot-seqhost-timing "$W/results/token_pass/bound_control_1026/seqhost_bk_timing.json"
