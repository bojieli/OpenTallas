#!/usr/bin/env bash
# measure.sh placement|grt|final|profile|rankclock|residual
set -euo pipefail
setup_ps=${2:-0}
case "$setup_ps" in 0|60) ;; *) exit 2 ;; esac
case "$1" in
  placement) db=/work/cor.odb; args=() ;;
  two) db=/work/input.odb; args=() ;;
  residual) db=/work/source.odb; args=() ;;
  rankclock) db=/work/rank.odb; args=() ;;
  grt|profile|hybrid) db=/work/cor-grt.odb; args=() ;;
  extractedprofile) db=/work/native.odb; args=(-e SPEF=/work/native.spef) ;;
  final) base=/work/run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
         db=$base/6_final.odb; args=(-e SPEF="$base/6_final.spef") ;;
  *) exit 2 ;;
esac
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=6 -e HOME=/tmp -e PREFIX="$1-u$setup_ps" -e SETUP_PS="$setup_ps" \
  -e DB="$db" "${args[@]}" -v "$PWD:/work" -w /OpenROAD-flow-scripts/flow \
  openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
for CORNER in tt ff; do
  variable=TC_LIB_FILES
  if [[ $CORNER == ff ]]; then variable=BC_LIB_FILES; fi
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
  export LIBS CORNER
  if [[ $PREFIX == two-* ]]; then exec openroad -threads 6 -exit /work/retime.tcl; fi
  if [[ $PREFIX == residual-* ]]; then
    exec openroad -threads 6 -exit /work/residual.tcl
  fi
  if [[ $PREFIX == rankclock-* ]]; then
    exec openroad -threads 6 -exit /work/rank_clock.tcl
  fi
  if [[ $PREFIX == profile-* || $PREFIX == extractedprofile-* ]]; then
    exec openroad -threads 6 -exit /work/profile.tcl
  fi
  openroad -threads 6 -exit /work/measure.tcl > "/work/$PREFIX-$CORNER.log" 2>&1
  grep '^TIMING ' "/work/$PREFIX-$CORNER.log"
done
CONTAINER
