#!/usr/bin/env bash
set -euo pipefail
if [[ $(id -u) == 0 ]]; then exit 1; fi
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=8 \
  -e HOME=/tmp -e BUILD_ONLY="${BUILD_ONLY:-0}" -e ROUTE_ONLY="${ROUTE_ONLY:-0}" -v "$PWD:/work" -w /OpenROAD-flow-scripts/flow \
  openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
if [[ $ROUTE_ONLY != 1 ]]; then
    openroad -threads 8 -exit /work/retime.tcl > /work/retime.log 2>&1
fi
test -s /work/cor.odb
if [[ $BUILD_ONLY == 1 ]]; then exit 0; fi
for corner in TC BC; do
  variable=${corner}_LIB_FILES
  paths=$(make -s DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base "print-$variable" | sed -n "s/^$variable[:=] *//p")
  LIBS=""
  for lib in $paths; do
    if [[ $lib == *.gz ]]; then
      plain=/tmp/$(basename "$lib" .gz)
      gzip -dc "$lib" > "$plain"
      lib=$plain
    fi
    LIBS="$LIBS $lib"
  done
  [[ -n $LIBS ]]
  export LIBS
  stage=global
  if [[ $corner == BC ]]; then stage=hold; fi
  openroad -threads 8 -exit "/work/$stage.tcl" > "/work/$stage.log" 2>&1
done
CONTAINER
