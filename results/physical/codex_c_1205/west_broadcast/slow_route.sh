#!/bin/bash
set -euo pipefail
d=$(dirname "$(readlink -f "$0")")
source_kit=$1
kit=$2
test -s "$(echo "$source_kit"/run/results/asap7/*/base/3_place.sdc)"
python3 "$d/slow_stage.py" "$source_kit" "$kit"
cp "$d/slow_pad.tcl" "$kit/slow_pad.tcl"
cp "$d/output_pad.tcl" "$kit/output_pad.tcl"
reuse=0
if [ -n "${PADDED_CTS_KIT:-}" ]; then
    from=$(echo "$PADDED_CTS_KIT"/run/results/asap7/*/base)
    dest=$(echo "$kit"/run/results/asap7/*/base)
    cmp "$PADDED_CTS_KIT/slow_input.json" "$kit/slow_input.json"
    cp "$from/4_cts.sdc" "$dest/4_cts.sdc"
    if ! ln "$from/4_cts.odb" "$dest/west_pad2.odb" 2>/dev/null; then
        cp "$from/4_cts.odb" "$dest/west_pad2.odb"
    fi
    sha256sum "$from/4_cts.odb" > "$kit/padded_input.sha256"
    reuse=1
fi
docker run -i --rm -e REUSE_PADDED="$reuse" -e PAD_OUTPUTS="${PAD_OUTPUTS:-0}" --network none --memory=64g --cpus=16 -v "$kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -s <<'INNER'
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -uo pipefail
M=(make -s DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16)
python3 -I /work/orfs_hold_mm.py /OpenROAD-flow-scripts/flow/scripts /work/orfs_hold_mm.tcl > /work/orfs_hold_mm.log
bc_files=$("${M[@]}" print-BC_LIB_FILES | sed -n 's/^BC_LIB_FILES[:=] *//p')
test -n "$bc_files"
mkdir -p /tmp/ff_libs
libs=()
for f in $bc_files; do
    if [[ "$f" == *.gz ]]; then
        o=/tmp/ff_libs/$(basename "$f" .gz)
        gunzip -c "$f" > "$o"
        libs+=("$o")
    else
        libs+=("$f")
    fi
done
export BC="${libs[*]}"
if [ "$REUSE_PADDED" = 0 ]; then
    bash /work/grt183_make.sh "${M[@]}" do-4_1_cts
    INPUT=4_1_cts.odb OUTPUT=west_pad1.odb PASS=1 DIVISOR=22 openroad -threads 12 -exit /work/slow_pad.tcl | tee /work/pad1.log
    INPUT=west_pad1.odb OUTPUT=west_pad2.odb PASS=2 DIVISOR=16 openroad -threads 12 -exit /work/slow_pad.tcl | tee /work/pad2.log
fi
base=$(echo /work/run/results/asap7/*/base)
if [ "$PAD_OUTPUTS" = 1 ]; then
    INPUT=west_pad2.odb OUTPUT=west_out1.odb PASS=1 DIVISOR=20 openroad -threads 12 -exit /work/output_pad.tcl | tee /work/out1.log
    INPUT=west_out1.odb OUTPUT=4_cts.odb PASS=2 DIVISOR=15 openroad -threads 12 -exit /work/output_pad.tcl | tee /work/out2.log
else
    mv "$base/west_pad2.odb" "$base/4_cts.odb"
fi
python3 -I /work/kit_modes.py check /work --step grt --session 'tc bc' --hold-repair
for stage in do-5_1_grt do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc do-finish do-generate_abstract; do
    bash /work/grt183_make.sh "${M[@]}" "$stage" HOLD_SLACK_MARGIN=15
done
INNER
test -s "$(echo "$kit"/run/results/asap7/*/base/6_final.odb)"
python3 -I "$kit/signoff.py" run --run-dir "$kit/run" --kit "$kit" --out "$kit/signoff" --image openroad/orfs:asap7lock
