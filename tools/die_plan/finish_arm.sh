#!/bin/bash
# finish_arm.sh ARM -- finish a private ECO route (arm dir with 5_2_route.odb) with the seed kit's own ORFS finish + sign-off.
# KIT-BIND 12-06: replaces the LEFTOVER copy.  What it fixes (measured 12-05, SERDES arm4 / arm2i):
#   * the kit copy no longer strips merged_gds_drc*.py (only the stale verdict dirs / log are excluded), so signoff.py can import the gate;
#   * output_net_identity runs after the finish (serdes_final_bind.sh bind: odb/v/def one database, netlist_alias PASS);
#   * the merged DRC kit step and serdes_final_bind post (short scan, fresh check_drc, sha verify) run on that same database;
#   * kit_signoff_bind.py (fail closed) runs BEFORE the finish and again before signoff.py: FF binding files, merged-DRC modules,
#     alias step, view shas.
# env: SEED (seed kit dir), R (arm dir with 5_2_route.odb/.json/route.log), D (work dir), TOOLS (tools/die_plan checkout), IMG,
#      OT_SERDES_FINAL_BIND_CORES="MASTER=/path/core.gds,...", OT_SERDES_FINAL_BIND_EMPTY="REGEX"
set -euo pipefail
A=$1
SEED=${SEED:?seed kit dir}
R=${R:-/dev/shm/CODEX-R/$A}
D=${D:-/srv/opentallas-scratch2/claude/LEFTOVER/serdes_$A}
TOOLS=${TOOLS:-$(cd "$(dirname "$0")" && pwd)}
K=$D/kit
IMG=${IMG:-openroad/orfs:asap7lock}
N=$(ls $SEED/run/results/asap7 | head -1)
S=run/results/asap7/$N/base
test -s $R/5_2_route.odb; test ! -s $R/unrouted.txt; test ! -e $K
mkdir -p $D
# keep the merged-DRC / bind MODULES; drop only stale results of the seed
rsync -a --exclude /run --exclude '/*.odb' --exclude '/signoff*' --exclude '/merged_gds_drc/' --exclude '/merged_gds_drc_final/' \
      --exclude '/merged_gds_drc.log' --exclude '/final_bind/' --exclude '/final_bind.json' --exclude '/lec*/' --exclude '/lec.json' $SEED/ $K/
cp $SEED/signoff.py $SEED/signoff_profile.py $K/
# stage the sign-off bind tools next to the kit's own copies (a seed older than this script lacks them)
for f in kit_signoff_bind.py merged_gds_drc.py merged_gds_drc_pya.py merged_net_witness.py merged_net_witness_odb.py abstract_exact.py \
         abstract_detail.py kvpc_exact_m45.py view_sources.py kit_views_per_corner.sh lib_corner_guard.py serdes_final_bind.sh serdes_final_bind.py serdes_final_bind.tcl odb_short_scan.py; do
  [ -f $TOOLS/$f ] && cp -f $TOOLS/$f $K/$f
done
cp -f $TOOLS/../../physical/die_plan/qwen_kvsys/cores/harden/corners.tcl $K/corners.tcl
[ -f $K/output_net_identity.tcl ] || cp $TOOLS/post_route_drv/output_net_identity.tcl $K/output_net_identity.tcl
{ echo "# serdes_final_bind marker (lines: core MASTER=GDS / allow-empty REGEX)"
  for c in ${OT_SERDES_FINAL_BIND_CORES//,/ }; do echo "core $c"; done
  [ -n "${OT_SERDES_FINAL_BIND_EMPTY:-}" ] && echo "allow-empty $OT_SERDES_FINAL_BIND_EMPTY"; true; } > $K/serdes_final_bind.on
python3 -I $K/kit_signoff_bind.py $K --script "$0" --out $D/kit_signoff_bind_pre.json    # fail closed before any expensive step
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
sha256sum $K/$S/5_2_route.odb $SEED/$S/5_2_route.odb > $D/inputs.sha256
M="make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run NUM_CORES=16"
X="source /OpenROAD-flow-scripts/env.sh >/dev/null"
cont() { docker run --rm --network none -e HOME=/tmp -v $K:/work -w /OpenROAD-flow-scripts/flow $IMG bash -c "$X; $1; rc=\$?; chown -R $(id -u):$(id -g) /work; exit \$rc"; }
cont "python3 -I /work/partition_ir.py patch /OpenROAD-flow-scripts/flow/scripts && export OT_DEFER_PARTITION_IR=1; $M do-5_3_fillcell do-5_route do-5_route.sdc do-6_1_fill do-6_1_fill.sdc do-6_report" > $D/finish.log 2>&1
test -s $K/$S/6_final.odb; test -s $K/$S/6_final.spef
rc=0
# one database: output_net_identity, then 6_final.odb/.v/.def rewritten from it, antenna count
cont "bash /work/serdes_final_bind.sh bind" > $D/bind.log 2>&1 || rc=1
cont "$M do-generate_abstract 'CORNERS=tc bc'" > $D/abstract.log 2>&1 || rc=1
# KIT-VIEWS-PER-CORNER 12-23: views/ TT and FF libs by corners.tcl, one process per corner (the bc scene above is a TT-like FF)
cont "M='$M' bash /work/kit_views_per_corner.sh" > $D/views.log 2>&1 || rc=1
# merged DRC kit step on that database (never NOT-REQUIRED for a hard core: see merged_gds_drc.is_hard_core), then short scan / fresh DRC / verify
cont "python3 -I /work/merged_gds_drc.py kit --kit /work --local" > $D/merged.log 2>&1 || rc=1
cont "bash /work/serdes_final_bind.sh post" > $D/post.log 2>&1 || rc=1
python3 -I $K/kit_signoff_bind.py $K --script "$0" --out $D/kit_signoff_bind_post.json || rc=1
python3 -I $K/signoff.py run --run-dir $K/run --kit $K --out $K/signoff --image $IMG --corners tt,ff --flow-tag "$(cat $K/flow_tag)" > $D/signoff.log 2>&1 || rc=1
grep -E '^SIGNOFF|^  - ' $D/signoff.log | head -20
echo "FRESH_DRC $(grep -c '^ *violation type' $K/final_bind/check_drc.rpt 2>/dev/null || echo NA)"
exit $rc
