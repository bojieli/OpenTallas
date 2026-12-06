#!/usr/bin/env bash
set -euo pipefail
test "$(id -u)" -ne 0
sha256sum -c --quiet source-placement.sha256
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=8 -e HOME=/tmp \
    -v "$PWD:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
paths=$(make -s DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base print-TC_LIB_FILES |
    sed -n 's/^TC_LIB_FILES[:=] *//p')
LIBS=""
for lib in $paths; do
    if [[ $lib == *.gz ]]; then
        plain=/tmp/$(basename "$lib" .gz)
        gzip -dc "$lib" > "$plain"
        lib=$plain
    fi
    LIBS="$LIBS $lib"
done
export LIBS
test -n "$LIBS"
openroad -threads 8 -exit /work/widen_channel.tcl
CONTAINER
python3 audit_east_signal_ports.py
base=run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
ln channel-grt.odb "$base/5_1_grt.odb"
cp constraint.sdc "$base/5_1_grt.sdc"
sha256sum source-placement.sha256 widen_channel.tcl east_rows.tcl channel-grt.odb pre-move.v post-move.v > channel-build.sha256
