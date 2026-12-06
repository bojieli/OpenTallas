set -eu
cd /dev/shm/CODEX-Y/ring-parent
for def in ${2:-baseline candidate}; do
 if [ "$def" = baseline ]; then k=$1; else k=$PWD/physical; fi
 out=$PWD/coverage-$def; mkdir -p "$out"; cp clock_coverage.tcl "$out/"
 docker run --rm --memory=12g --memory-swap=12g --cpus=4 -v "$k:/work:ro" -v "$out:/out" -e HOME=/tmp -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock-ot6 bash -lc 'set -e; source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/out/run FLOW_VARIANT=base NUM_CORES=4 RUN_SCRIPT=/out/clock_coverage.tcl run' >"$out/result.log" 2>&1
done
