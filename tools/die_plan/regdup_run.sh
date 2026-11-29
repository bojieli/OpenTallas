#!/bin/bash
# regdup_run.sh KITDIR ODB_IN_KIT OUTDIR TAG FLOP_GLOBS [RD env ...]: TOOL-REGDUP arm = regdup.tcl on the DB (read-only kit
# mount) -> OUTDIR/TAG_rd.odb + TAG_rd.merge.json, then run_paths.sh REPAIR=1 (stock r1 TT repair + placed path extract).
set -e
K=$1; ODB=$2; O=$3; TAG=$4; FL=$5; shift 5
T=${WP_TOOL_DIR:-$(cd "$(dirname "$0")" && pwd)}
R=${WP_TT_FRAME:-$T/tt_setup_repair.tcl}
mkdir -p $O
L=$(grep -n 'return \[list \$max_hop \$length \$span \$stages\]' $R | head -1 | cut -d: -f1); L=$((L+1))
sed -n "1,${L}p" $R > $O/rd_$TAG.tcl; cat $T/regdup.tcl >> $O/rd_$TAG.tcl
# OT_POSTPLACE_WORST=1 (a placed DB with no clock tree: ideal clocks) and RD_REPAIR=0 (skip the r1 repair) also steer
# the follow-on path extract
EX=""; POST=0; REP=1
for kv in "$@"; do EX="$EX -e $kv"; case $kv in OT_POSTPLACE_WORST=1) POST=1;; RD_REPAIR=0) REP=0;; esac; done
docker run --rm --name rd-$TAG-$$ --cpus=8 --memory=96g --memory-swap=96g -v $K:/work:ro -v $O:/out $EX -e RD_FLOPS="$FL" \
  -e RD_OUT=/out/${TAG}_rd.odb -e RD_RECORD=/out/${TAG}_rd.merge.json openroad/orfs:asap7lock \
  bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out; ODB=$ODB openroad -exit /out/rd_$TAG.tcl > /out/$TAG.rd.log 2>&1; echo rd_rc=\$?; grep '^REGDUP' /out/$TAG.rd.log | tail -8"
test -s $O/${TAG}_rd.odb || { echo "no regdup odb"; exit 4; }
exec bash $T/wire_pipe_run_paths.sh $K /out/${TAG}_rd.odb $O ${TAG} 4000 -42 $REP $POST
