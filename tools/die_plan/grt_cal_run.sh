#!/bin/bash
# grt_cal_run.sh KIT_DIR GRT_ODB SPEF OUT_PREFIX [SETUP_PS] -- one grt_cal_probe.tcl session in the kit container (docker openroad/orfs:asap7lock, kit dir mounted as /work).
# KIT_DIR = a kit dir with config.mk / constraint.sdc / setRC_rcx.tcl (+ its run/ results for the libs print).  Run through ot-run (heavy).
set -eo pipefail
K=$1; ODB=$2; SPEF=$3; OUT=$4; UNC=${5:-0}
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$(dirname "$OUT")"
docker run --rm --user "$(id -u):$(id -g)" --cpus=8 --memory=64g -e HOME=/tmp -v "$K:/work:ro" -v "$HERE:/tools:ro" -v "$(dirname "$ODB"):/odb:ro" -v "$(dirname "$SPEF"):/spef:ro" -v "$(dirname "$OUT"):/out" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -lc "
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M='make -s DESIGN_CONFIG=/work/config.mk WORK_HOME=/tmp/wh FLOW_VARIANT=base'
TC=\$(\$M print-TC_LIB_FILES 2>/dev/null | sed -n 's/^TC_LIB_FILES[:=] *//p')
mkdir -p /tmp/lib; o=''; for f in \$TC; do case \$f in *.gz) gunzip -c \$f > /tmp/lib/\$(basename \$f .gz); o=\"\$o /tmp/lib/\$(basename \$f .gz)\";; *) o=\"\$o \$f\";; esac; done
export LIBS=\"\$o\" DB=/odb/$(basename "$ODB") SPEF=/spef/$(basename "$SPEF") OT_OUT=/out/$(basename "$OUT") SETUP_PS=$UNC OT_PATH_DUMP=/tools/tt_path_dump.tcl
openroad -threads 8 -exit /tools/grt_cal_probe.tcl"
