#!/bin/bash
# wire_pipe_run_paths.sh KITDIR ODB_IN_KIT OUTDIR TAG [N] [SLACK_MAX] [REPAIR] [POSTPLACE]: placed path extract (read-only kit mount).
# POSTPLACE=1 (a placed DB with no clock tree): ideal clocks, as detailed place times them (OT_POSTPLACE_WORST).
# REPAIR=1: first the FABLE-TOOLING 3.1 stock TT repair (PILOT-TOOLPLACE r1 recipe, rt tt_setup_repair.tcl with
# repair_design -slew_margin 50 -cap_margin 20, repair_timing -setup_margin 20 -repair_tns 100 -max_buffer_percent 100,
# no -skip_last_gasp) into OUTDIR/TAG_r1.odb, then the extract reads that DB: the count is what stock repair leaves.
set -e
K=$1; ODB=$2; O=$3; TAG=$4; N=${5:-2000}; SM=${6:--42}; REP=${7:-0}; POST=${8:-${WP_POSTPLACE:-0}}
T=${WP_TOOL_DIR:-$(cd "$(dirname "$0")" && pwd)}
R=${WP_TT_FRAME:-$T/tt_setup_repair.tcl}
mkdir -p $O
L=$(grep -n 'return \[list \$max_hop \$length \$span \$stages\]' $R | head -1 | cut -d: -f1); L=$((L+1))
sed -n "1,${L}p" $R > $O/wp_$TAG.tcl; cat $T/wire_pipe_paths.tcl >> $O/wp_$TAG.tcl
C=""
if [ "$REP" = 1 ]; then
  sed -e 's/repair_timing -setup -setup_margin \$mg -repair_tns 100 -skip_last_gasp -verbose/repair_timing -setup -setup_margin $mg -repair_tns 100 -max_buffer_percent 100 -verbose/' \
      -e 's/^    repair_design -verbose$/    repair_design -slew_margin 50 -cap_margin 20 -verbose/' $R > $O/rep_$TAG.tcl
  grep -q "max_buffer_percent 100 -verbose" $O/rep_$TAG.tcl || { echo "repair recipe sed failed"; exit 3; }
  C="ODB=$ODB OUT=/out/${TAG}_r1.odb OT_TT_SETUP_MARGIN=20 openroad -exit /out/rep_$TAG.tcl > /out/$TAG.repair.log 2>&1; echo repair_rc=\$?; "
  ODB=/out/${TAG}_r1.odb
fi
exec docker run --rm --name wp-$TAG-$$ --cpus=8 --memory=96g --memory-swap=96g -v $K:/work:ro -v $O:/out openroad/orfs:asap7lock \
  bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out; export OT_POSTPLACE_WORST=$POST; t0=\$(date +%s); $C ODB=$ODB WP_OUT=/out/$TAG WP_N=$N WP_SLACK_MAX=$SM openroad -exit /out/wp_$TAG.tcl > /out/$TAG.log 2>&1; echo rc=\$? wall=\$((\$(date +%s)-t0)); tail -n 3 /out/$TAG.log"
