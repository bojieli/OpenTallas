set -eu
cd /dev/shm/CODEX-Y/ring-parent
if ! test -s physical/physical_audit.json; then python3 -I stage_parent.py "$1"; fi
cp "$1/adder_map_dontuse.v" physical/adder_map_dontuse.v
cd physical
exec docker run --rm --memory=112g --memory-swap=112g --cpus=16 -v "$PWD:/work" -e HOME=/tmp -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock-ot6 bash -lc '
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
python3 -I /work/orfs_hold_mm.py /OpenROAD-flow-scripts/flow/scripts --metrics-only
python3 -I /work/native_bb.py /OpenROAD-flow-scripts/flow/scripts/synth_preamble.tcl --physical-synth /OpenROAD-flow-scripts/flow/scripts/synth.tcl
cp /work/abc_kit.script /OpenROAD-flow-scripts/flow/scripts/abc_speed.script
python3 -I /work/port_bind_gate.py /work/run/results/asap7/dp_kv3_pv_v7/base/1_2_yosys.v /work
b=/work/run/results/asap7/dp_kv3_pv_v7/base
if ! test -s "$b/1_synth.sdc"; then /work/stage_make.sh do-1_synth; fi
common=(-o "$b/1_synth.odb" -o "$b/1_synth.sdc")
/work/stage_make.sh "${common[@]}" floorplan
/work/stage_make.sh "${common[@]}" place
/work/stage_make.sh "${common[@]}" cts
OT_VCLK_CORNER=ff /work/stage_make.sh "${common[@]}" DESIGN_CONFIG=/work/macro_ff_repair.mk grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=20
/work/stage_make.sh "${common[@]}" route'
