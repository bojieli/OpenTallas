#!/bin/bash
# finish.sh SEEDKIT OUTDIR ARMDIR : the LEFTOVER/PLATEAU-ECO finish_arm.sh recipe (CODEX-R arm4, 12-05), parametrised by SERDES-ECO 12-06.
# ARMDIR holds the routed ECO result (5_2_route.odb, 5_2_route.json, route.log, unrouted.txt).  Builds OUTDIR/kit = SEEDKIT with that route, runs the
# seed kit's own ORFS finish, generate_abstract, signoff.py.  Run under ot-run.  Exit 0 = every step ran (read OUTDIR/signoff.log for the verdict).
set -euo pipefail
SEED=$(realpath -e "${1:?seed kit}"); D=${2:?out dir}; R=$(realpath -e "${3:?arm dir}")
K=$D/kit
N=$(basename "$(dirname "$(ls -d $SEED/run/results/asap7/*/base | head -1)")")
S=run/results/asap7/$N/base
IMG=openroad/orfs:asap7lock
TOOLS=${TOOLS:-$(cd "$(dirname "$0")/.." && pwd)}
test -s $R/5_2_route.odb; test ! -s $R/unrouted.txt; test ! -e $K
mkdir -p $D
rsync -a --exclude /run --exclude '/*.odb' --exclude '/signoff*' --exclude '/merged_gds_drc*' --exclude '/lec*/' --exclude '/lec.json' $SEED/ $K/
cp $SEED/signoff.py $SEED/signoff_profile.py $K/
# SERDES-ECO 12-06: finish_arm.sh excluded /merged_gds_drc* and so lost merged_gds_drc.py (signoff.py: merged_gds_drc NOT RUN, ModuleNotFoundError)
for f in merged_gds_drc.py merged_gds_drc_pya.py merged_net_witness.py merged_net_witness_odb.py view_sources.py; do [ -f $SEED/$f ] && cp $SEED/$f $K/ || true; done
# KIT-VIEWS-PER-CORNER 12-23: the shared per-corner FF view step (ORFS' two-scene bc scene is a TT-like FF)
cp -f $TOOLS/kit_views_per_corner.sh $TOOLS/lib_corner_guard.py $K/; cp -f $TOOLS/../../physical/common_flow/corners.tcl $K/corners.tcl
mkdir -p $K/$S
for d in logs reports objects; do cp -a $SEED/run/$d $K/run/; done
for f in $SEED/$S/*; do
  b=$(basename $f)
  case $b in 5_2*|5_3*|5_route*|6_*|*.lef|*.lef.blanket|*.lib) continue;; esac
  case $b in *.odb|*.v|*.spef|*.def) ln $f $K/$S/$b;; *) cp -a $f $K/$S/$b;; esac
done
cp $R/5_2_route.odb $K/$S/5_2_route.odb
L=$K/run/logs/asap7/$N/base
rm -f $L/5_2_route* $L/5_3_* $L/6_*
cp $R/5_2_route.json $L/5_2_route.json
cp $R/route.log $L/5_2_route.log
M="make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run NUM_CORES=16"
docker run --rm --network none -e HOME=/tmp -v $K:/work -w /OpenROAD-flow-scripts/flow $IMG bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null; python3 -I /work/partition_ir.py patch /OpenROAD-flow-scripts/flow/scripts && export OT_DEFER_PARTITION_IR=1; $M do-5_3_fillcell do-5_route do-5_route; rc=\$?; chown -R $(id -u):$(id -g) /work; exit \$rc" > $D/finish.log 2>&1
test -s $K/$S/6_final.odb; test -s $K/$S/6_final.spef
rc=0
docker run --rm --network none -e HOME=/tmp -v $K:/work -w /OpenROAD-flow-scripts/flow $IMG bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null; $M do-generate_abstract 'CORNERS=tc bc'; rc=\$?; chown -R $(id -u):$(id -g) /work; exit \$rc" > $D/abstract.log 2>&1 || rc=1
docker run --rm --network none -e HOME=/tmp -v $K:/work -w /OpenROAD-flow-scripts/flow $IMG bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null; export M='$M'; bash /work/kit_views_per_corner.sh; rc=\$?; chown -R $(id -u):$(id -g) /work; exit \$rc" > $D/views.log 2>&1 || rc=1
python3 -I $K/signoff.py run --run-dir $K/run --kit $K --out $K/signoff --image $IMG --corners tt,ff --flow-tag "$(cat $K/flow_tag)" > $D/signoff.log 2>&1 || rc=1
grep -E '^SIGNOFF|^  - ' $D/signoff.log | head -20
exit $rc
