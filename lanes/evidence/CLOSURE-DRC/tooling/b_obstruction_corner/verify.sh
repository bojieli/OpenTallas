#!/bin/bash
# usage: verify.sh <odb> <outdir> <mem>   : drc_truth, short scan, PG connectivity on one database (read-only on <odb>)
odb=$1; o=$2; m=$3
T=/srv/opentallas-scratch2/claude/rt/current/tools/die_plan
IMG=openroad/orfs:asap7lock-ot6
mkdir -p $o/truth/work $o/ss $o/pg
ln -f $odb $o/truth/6_final.odb 2>/dev/null || cp $odb $o/truth/6_final.odb
python3 -I /srv/opentallas-scratch2/claude/QC-DRC-REPAIR2/drc_truth_all/drc_truth.py --odb $o/truth/6_final.odb --threads 8 --mem $((m*3/4)) --work $o/truth/work --out $o/truth/result.json > $o/truth.log 2>&1; echo "TRUTH rc $?" >> $o/verify.log; grep DRC_TRUTH $o/truth.log >> $o/verify.log
cp $T/odb_short_scan.py $o/ss/
docker run --rm --network none --memory ${m}g --user $(id -u):$(id -g) -v $odb:/input.odb:ro -v $o/ss:/out -e OT_SHORT_SCAN_ARGS="/input.odb --out /out/short_scan.json --min-wired-frac 0.5 --max-list 200" $IMG /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -python -exit /out/odb_short_scan.py > $o/ss/scan.log 2>&1; echo "SHORT rc $?" >> $o/verify.log; grep -iE "shorts|verdict" $o/ss/scan.log | tail -3 >> $o/verify.log
cd $T && ORFS_IMAGE=$IMG python3 -I $T/pg_connectivity.py $odb $o/pg $IMG > $o/pg/pg.json 2>$o/pg/pg.err; echo "PG rc $?" >> $o/verify.log; grep -E '"(verdict|finding_verdict|blocking)"' $o/pg/pg.json | head -5 >> $o/verify.log
echo VERIFY-END >> $o/verify.log
