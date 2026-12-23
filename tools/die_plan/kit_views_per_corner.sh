#!/bin/bash
# KIT-VIEWS-PER-CORNER 12-23: the ONE step that writes a kit's TT and FF timing views.  ORFS `do-generate_abstract "CORNERS=tc bc"`
# writes the bc scene of a two-scene write_timing_model wrongly (clock-to-output of a TT-like "FF", about +115..+240 ps above a real
# one), so every kit runner calls this AFTER do-generate_abstract and the views/ libs come from corners.tcl, one openroad process per
# corner, exactly as run_kit_kv.sh does.  Inside the ORFS image, /work = kit.  env: M (the kit's `make DESIGN_CONFIG=...` prefix).
#   TT libs = print-TC_LIB_FILES (MCMM kit: config CORNERS = tc bc) else print-LIB_FILES; FF libs = print-BC_LIB_FILES.  A kit with
#   no BC_LIB_FILES (TT-only implementation corner) gets a TT view only.  Result: /work/views/<module>_{tt,ff}.lib + corner_<c>.log;
#   the pair must pass lib_corner_guard (a TT-like FF refuses: exit 3).
set -u
K=${KIT:-/work}; : "${M:?M (make prefix) must be set}"
R=$(ls -d "$K"/run/results/asap7/*/base 2>/dev/null | head -1)
[ -n "$R" ] && [ -f "$R/6_final.odb" ] || { echo "KIT_VIEWS skipped: no 6_final.odb"; exit 0; }
[ -f "$K/corners.tcl" ] || { echo "KIT_VIEWS FAIL: $K/corners.tcl missing (the one shared per-corner step)"; exit 4; }
MOD=$(sed -n 's/^export DESIGN_NAME = //p' "$K/config.mk")
pv() { $M "print-$1" 2>/dev/null | sed -n "s/^$1: *//p"; }
LEFS="$(pv TECH_LEF) $(pv SC_LEF) $(pv ADDITIONAL_LEFS)"
if grep -q '^export BC_LIB_FILES' "$K/config.mk"; then LT=$(pv TC_LIB_FILES); LF=$(pv BC_LIB_FILES); else LT=$(pv LIB_FILES); LF=; fi
[ -n "$LT" ] || { echo "KIT_VIEWS FAIL: empty TT library list"; exit 102; }
mkdir -p "$K/views"; rc=0
echo "LIBS_tt=$LT" > "$K/views/libs.txt"; [ -z "$LF" ] || echo "LIBS_ff=$LF" >> "$K/views/libs.txt"
for c in tt ff; do
  if [ $c = tt ]; then L=$LT; else L=$LF; fi
  [ -n "$L" ] || continue
  OT_CORNER=$c OT_LIBS="$L" OT_LEFS="$LEFS" RES=$R OT_MOD=$MOD OT_OUT="$K/views" openroad -exit "$K/corners.tcl" > "$K/views/corner_$c.log" 2>&1 || rc=$((rc+100))
done
if [ $rc = 0 ] && [ -n "$LF" ]; then
  python3 -I "$K/lib_corner_guard.py" "$K/views/${MOD}_tt.lib" "$K/views/${MOD}_ff.lib" || { echo "KIT_VIEWS FAIL: FF view is not an FF library"; rc=3; }
fi
echo "KIT_VIEWS rc $rc ($MOD)"; exit $rc
