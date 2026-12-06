set -eu
cd /dev/shm/CODEX-Y/ring-parent
python3 -I synth_early.py "$1"
exec docker run --rm --memory=96g --memory-swap=96g --cpus=16 -v "$PWD/synth-early:/work" -w /OpenROAD-flow-scripts/flow -e HOME=/tmp openroad/orfs:asap7lock-ot6 bash -lc 'set -e; source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; python3 -I /work/native_bb.py /OpenROAD-flow-scripts/flow/scripts/synth_preamble.tcl --physical-synth /OpenROAD-flow-scripts/flow/scripts/synth.tcl; cp /work/abc_kit.script /OpenROAD-flow-scripts/flow/scripts/abc_speed.script; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 synth'
