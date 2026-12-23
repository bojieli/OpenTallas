#!/bin/bash
# usage: chk.sh ODB OUTDIR THREADS MEM_GB   -> OUTDIR/c.rpt check.log done.txt (standalone drt::check_drc, image ot6); exit status = the checker's (nonzero also for a disk-full trace or a busy folder)
# One run per folder (flock on OUTDIR/.lock; a second run exits 75 and touches nothing). A leftover report is never judged: the result files of an earlier run
# are removed first, so a run that dies leaves NO done.txt.
# done.txt = "rc=<openroad exit, 28 if the log shows disk full> markers=<entries in c.rpt> sha=<db> threads=.. peak=.. image=<id> own=<the tool's own marker count> rpt_md5=<md5 of c.rpt as written>"; passes_verdict.py re-checks it.
P=$(readlink -f $1); D=$2; T=${3:-8}; M=${4:-44}; mkdir -p $D; D=$(readlink -f $D); N=seamrev_$(echo $D | md5sum | cut -c1-10)
exec 9>$D/.lock; flock -n 9 || { echo "chk.sh: $D is in use by another run" >&2; exit 75; }
rm -f $D/c.rpt $D/done.txt $D/check.log $D/mem.samples
# the checker's own count: after check_drc the block holds the marker category "DRC" (counted in memory by the tool, not from c.rpt); -1 = no such category
printf 'read_db /d/%s\ndrt::check_drc -output_file /w/c.rpt\nset own -1\nforeach c [[ord::get_db_block] getMarkerCategories] { if {[$c getName] eq "DRC"} { set own [$c getMarkerCount] } }\nputs "DRC_OWN_COUNT $own"\n' $(basename $P) > $D/c.tcl
( while sleep 20; do docker stats --no-stream --format '{{.MemUsage}}' $N 2>/dev/null | cut -d/ -f1 >> $D/mem.samples || break; done ) 9>&- >/dev/null 2>&1 & S=$!
docker run --rm --name $N --network none --memory ${M}g -u $(id -u):$(id -g) -v $(dirname $P):/d:ro -v $D:/w openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads $T -no_init -exit /w/c.tcl > $D/check.log 2>&1; rc=$?
kill $S 2>/dev/null; sync
[ $rc = 0 ] && grep -qiE 'no space left|enospc|disk full|disk quota|write error' $D/check.log && rc=28
echo "rc=$rc markers=$(grep -c 'violation type' $D/c.rpt 2>/dev/null) sha=$(sha256sum $P | cut -c1-12) threads=$T peak=$(sort -h $D/mem.samples 2>/dev/null | tail -1) image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock-ot6 2>/dev/null | cut -c8-19) own=$(sed -n 's/^DRC_OWN_COUNT //p' $D/check.log | tail -1) rpt_md5=$(md5sum < $D/c.rpt 2>/dev/null | cut -c1-32)" > $D/done.txt
exit $rc
