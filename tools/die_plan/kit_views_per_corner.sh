#!/bin/bash
# KIT-VIEWS-PER-CORNER 12-23: the ONE step that writes a kit's FF timing view.  ORFS `do-generate_abstract "CORNERS=tc bc"` writes the
# bc scene of its two-scene write_timing_model wrongly (a TT-like "FF": clock-to-output about +115..+240 ps above a real one), so every kit
# runner calls this AFTER do-generate_abstract: views/<module>_ff.lib comes from corners.tcl at the FF corner in its own openroad process, as
# run_kit_kv.sh does.  The TT view stays ORFS' own <module>_tc.lib (not touched: nothing counted moves; export_view takes views/<mod>_ff.lib
# for FF and the base <mod>_tc.lib for TT).  Inside the ORFS image, /work = kit.  env: M (the kit's `make DESIGN_CONFIG=...` prefix).
#   FF libs = print-BC_LIB_FILES.  A kit with no BC_LIB_FILES (TT-only implementation corner) has no FF view and the step does nothing.
#   The FF view must pass lib_corner_guard against ORFS' TT view; a TT-like FF exits 3, no TT view to compare exits 5, no corners.tcl 4.
# BY HAND for a kit K that already ran do-generate_abstract (IMG = its ORFS image, G = a checkout of main):
#   cp $G/tools/die_plan/kit_views_per_corner.sh $G/tools/die_plan/lib_corner_guard.py $G/physical/common_flow/corners.tcl $K/
#   docker run --rm -u $(id -u):$(id -g) -e HOME=/tmp -v $K:/work -w /OpenROAD-flow-scripts/flow $IMG bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; export M="make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base"; bash /work/kit_views_per_corner.sh'
set -u
K=${KIT:-/work}; : "${M:?M (make prefix) must be set}"
# make print-* needs the ORFS flow dir as cwd, whatever the caller did before
FLOW=${FLOW_DIR:-/OpenROAD-flow-scripts/flow}; [ -d "$FLOW" ] && cd "$FLOW"
HAND="by hand: see the header of tools/die_plan/kit_views_per_corner.sh"
R=$(ls -d "$K"/run/results/asap7/*/base 2>/dev/null | head -1)
[ -n "$R" ] && [ -f "$R/6_final.odb" ] || { echo "KIT_VIEWS skipped: no 6_final.odb"; exit 0; }
grep -q '^export BC_LIB_FILES' "$K/config.mk" || { echo "KIT_VIEWS skipped: TT-only kit (no BC_LIB_FILES), no FF view"; exit 0; }
[ -f "$K/corners.tcl" ] || { echo "KIT_VIEWS FAIL: $K/corners.tcl missing; copy physical/common_flow/corners.tcl from main into the kit ($HAND)"; exit 4; }
MOD=$(sed -n 's/^export DESIGN_NAME = //p' "$K/config.mk")
pv() { $M "print-$1" 2>/dev/null | sed -n "s/^$1: *//p"; }
LEFS="$(pv TECH_LEF) $(pv SC_LEF) $(pv ADDITIONAL_LEFS)"
LF=$(pv BC_LIB_FILES)
[ -n "$LF" ] || { echo "KIT_VIEWS FAIL: empty FF library list (print-BC_LIB_FILES)"; exit 102; }
mkdir -p "$K/views"; echo "LIBS_ff=$LF" > "$K/views/libs.txt"
OT_CORNER=ff OT_LIBS="$LF" OT_LEFS="$LEFS" RES=$R OT_MOD=$MOD OT_OUT="$K/views" openroad -exit "$K/corners.tcl" > "$K/views/corner_ff.log" 2>&1 \
  || { echo "KIT_VIEWS FAIL: corners.tcl at ff rc $? (views/corner_ff.log)"; exit 100; }
TT=""; for f in "$R/${MOD}_tc.lib" "$R/${MOD}_TC.lib"; do [ -f "$f" ] && { TT=$f; break; }; done
[ -n "$TT" ] || { echo "KIT_VIEWS FAIL: no ORFS TT view ${MOD}_tc.lib in $R to compare the FF with"; exit 5; }
python3 -I "$K/lib_corner_guard.py" "$TT" "$K/views/${MOD}_ff.lib" || { echo "KIT_VIEWS FAIL: the FF view is not an FF library ($HAND)"; rm -f "$K/views/${MOD}_ff.lib"; exit 3; }
echo "KIT_VIEWS rc 0 ($MOD)"
