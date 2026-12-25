#!/bin/bash
# full-design bare drct::check_drc + all-layer short scan: usage full.sh ODB NAME
W=/srv/opentallas-scratch2/claude/QC-NLCORE; O=$W/full_$2; mkdir -p $O
printf 'read_db /in.odb\nset_thread_count 8\ndrt::check_drc -output_file /out/check_drc.rpt\nputs QCNL_DONE\n' > $O/chk.tcl
docker run --rm --name qcnl-full-$2-$$ --cpus=8 --memory=70g --memory-swap=70g -u $(id -u):$(id -g) -v $(readlink -f $1):/in.odb:ro -v $O:/out -v $W/scripts:/scr:ro openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; OT_SHORT_SCAN_ARGS="/in.odb --out /out/short.json" openroad -no_init -python -exit /scr/odb_short_scan.py > /out/short.log 2>&1; echo SCAN_RC $?; openroad -no_init -exit /out/chk.tcl > /out/chk.log 2>&1; echo CHK_RC $?'
grep -h ODB_SHORT $O/short.log | tail -3; echo markers $(grep -c 'violation type' $O/check_drc.rpt); grep 'violation type' $O/check_drc.rpt | sort | uniq -c
python3 -I - $W/base/check_drc_orig.rpt $O/check_drc.rpt <<'P'
import sys,re
def m(p):
    return sorted(set(x.strip() for x in open(p).read().split("violation type: ")[1:]))
a,b=m(sys.argv[1]),m(sys.argv[2])
print("orig",len(a),"new",len(b),"removed",len(set(a)-set(b)),"added",len(set(b)-set(a)))
for x in sorted(set(a)-set(b))[:6]: print("REMOVED",x.replace("\n"," | "))
for x in sorted(set(b)-set(a))[:10]: print("ADDED",x.replace("\n"," | "))
P
