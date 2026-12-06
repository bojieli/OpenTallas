#!/usr/bin/env bash
set -euo pipefail
python3 refloor.py
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=8 -e HOME=/tmp \
  -v "$PWD:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
export DN=hc_kv3_hgcol_ea__319_68x1520_64
base=/work/run/results/asap7/$DN/base
m=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8)
"${m[@]}" -o "$base/1_2_yosys.v" -o "$base/1_synth.sdc" cts > /work/floor-cts.log 2>&1
for var in TC_LIB_FILES BC_LIB_FILES; do
    raw=$("${m[@]}" -s "print-$var" | sed -n "s/^$var[:=] *//p")
    libs=""
    for lib in $raw; do
        if [[ $lib == *.gz ]]; then
            plain=/tmp/$(basename "$lib" .gz); gzip -dc "$lib" > "$plain"; lib=$plain
        fi
        libs="$libs $lib"
    done
    [[ -n $libs ]]
    if [[ $var == TC_LIB_FILES ]]; then TC=$libs; else BC=$libs; fi
done
export TC BC
openroad -threads 8 -exit /work/lockup4.tcl > /work/lockup.log 2>&1
openroad -threads 8 -exit /work/pg.tcl > /work/pg.log 2>&1
LIBS="$TC" openroad -threads 8 -exit /work/global.tcl > /work/global.log 2>&1
LIBS="$BC" openroad -threads 8 -exit /work/hold.tcl > /work/hold.log 2>&1
CONTAINER
