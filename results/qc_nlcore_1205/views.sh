#!/bin/bash
# QC-NLCORE view derivation from one core ODB + its signed (bloat) abstract LEF:
#  exact detail abstracts (abstract_detail.py tcl, bloat 0 and 1) -> M6/M7 splice variants (the qcviews_1112 form) and
#  PG dump (abstract_pg_top.py) -> PG-TOP splice (qcviews_1203_pgtop form).   usage: views.sh ODB BASELEF OUTNAME
set -u
W=/srv/opentallas-scratch2/claude/QC-NLCORE; R=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); T=$R/tools/die_plan
O=$W/views/$3; mkdir -p $O; cp $2 $O/base.lef; ODB=$(readlink -f $1)
for f in 0 1; do python3 -I $T/abstract_detail.py tcl --odb /db/$(basename $ODB) --out /out/detail_b$f.lef --bloat-factor $f > $O/detail_b$f.tcl; done
python3 -I $T/abstract_pg_top.py tcl > $O/pg.tcl
docker run --rm --name qcnl-view-$3-$$ --cpus=4 --memory=50g --memory-swap=50g -u $(id -u):$(id -g) -v $(dirname $ODB):/db:ro -v $O:/out openroad/orfs:asap7lock bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit /out/detail_b0.tcl > /out/detail_b0.log 2>&1; echo B0 \$?; openroad -no_init -exit /out/detail_b1.tcl > /out/detail_b1.log 2>&1; echo B1 \$?; PG_ODB=/db/$(basename $ODB) PG_OUT=/out/dump_nl.tsv openroad -no_init -exit /out/pg.tcl > /out/pg.log 2>&1; echo PG \$?"
cd $O
python3 -I $T/abstract_detail.py splice --base base.lef --detail detail_b0.lef --out s_b0.lef > s_b0.json 2>&1
python3 -I $T/abstract_detail.py splice --base base.lef --detail detail_b1.lef --out s_b1.lef > s_b1.json 2>&1
python3 -I $T/abstract_detail.py splice --base base.lef --detail detail_b0.lef --out s_b0w.lef --pin-window-um 1.0 --window-detail detail_b0.lef > s_b0w.json 2>&1
python3 -I $T/abstract_detail.py splice --base base.lef --detail detail_b1.lef --out s_b1w.lef --pin-window-um 1.0 --window-detail detail_b0.lef > s_b1w.json 2>&1
python3 -I $T/abstract_detail.py splice --base base.lef --detail detail_b1.lef --out s_b1c.lef --pin-clear-um 0.048 --pin-clear-layers M4 > s_b1c.json 2>&1
for f in s_*.lef; do python3 -I $T/abstract_pg_top.py splice --base $f --pg dump_nl.tsv --out pgtop_${f#s_} > pgtop_${f#s_}.json 2>&1; done
sha256sum base.lef s_*.lef pgtop_*.lef dump_nl.tsv 2>/dev/null
