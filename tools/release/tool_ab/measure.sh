#!/bin/bash
# measure.sh KIT (tool_ab.py measure, on the kit host, under ot-run): the SAME read-only measurement of an arm's stage databases
# into KIT/tool_ab/.  TT setup by the kit's tt_setup_repair.tcl in measure mode with the RC-calibration overlay cleared (one basis
# for both arms), TT / FF estimates by postcts_gate.tcl, net-length census by hops.py (copied into KIT/tool_ab by the caller).
set -uo pipefail
K=$1
O=$K/tool_ab
IMG=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
[ -s "$K/grt_transition_mode" ] && IMG=${OT_GRT_IMAGE:-opentallas/orfs:asap7lock-grtoff}
[ -s "$K/orfs_image" ] && IMG=$(head -1 "$K/orfs_image")
RO=()
while IFS= read -r p; do [ -d "$p" ] && RO+=(-v "$p:$p:ro"); done < <(grep -ohE '/srv/[^ "{}]+' "$K/config.mk" 2>/dev/null | xargs -r -n1 dirname | sort -u)
docker run --rm --name "toolab-$(basename "$K")-$$" -v "$K":/work "${RO[@]}" -e HUID="$(id -u)" -e HGID="$(id -g)" -w /OpenROAD-flow-scripts/flow "$IMG" bash -lc '
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
export OT_RC_WIRE_CAL_TCL=
O=/work/tool_ab
R=$(ls -d /work/run/results/asap7/*/base | head -1)
tt() { env OT_TT_SETUP_MEASURE=1 ODB="$1" "${@:3}" openroad -exit /work/tt_setup_repair.tcl > $O/$2_tt.log 2>&1; echo "$2 tt rc $?"; }
gate() { for c in TT FF; do rm -f /work/postcts_gate_${c,,}.json.tabsave; [ ! -f /work/postcts_gate_${c,,}.json ] || cp /work/postcts_gate_${c,,}.json /work/postcts_gate_${c,,}.json.tabsave
    rm -f /work/postcts_gate_${c,,}.json
    env OT_CORNER=$c ODB="$1" "${@:3}" openroad -exit /work/postcts_gate.tcl > $O/$2_gate_$c.log 2>&1; echo "$2 gate $c rc $?"
    [ ! -f /work/postcts_gate_${c,,}.json ] || mv /work/postcts_gate_${c,,}.json $O/$2_gate_${c,,}.json
    [ ! -f /work/postcts_gate_${c,,}.json.tabsave ] || mv /work/postcts_gate_${c,,}.json.tabsave /work/postcts_gate_${c,,}.json; done; }
hop() { TAB_ODB="$1" TAB_OUT=$O/$2_hops.json openroad -python -exit $O/hops.py > $O/$2_hops.log 2>&1; echo "$2 hops rc $?"; }
if [ -f $R/3_place.odb ]; then tt $R/3_place.odb place OT_POSTPLACE_WORST=1; hop $R/3_place.odb place; fi
if [ -f $R/4_cts.odb ]; then tt $R/4_cts.odb cts; gate $R/4_cts.odb cts; hop $R/4_cts.odb cts; fi
if [ -f $R/5_1_grt.odb ]; then tt $R/5_1_grt.odb grt OT_TT_SETUP_RC=grt; gate $R/5_1_grt.odb grt OT_POSTCTS_GRT=1; fi
chown -R $HUID:$HGID $O
'
