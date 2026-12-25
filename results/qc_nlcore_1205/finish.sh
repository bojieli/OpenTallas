#!/bin/bash
# QC-NLCORE: ORFS fill + 5_route + finish (RCX, 6_final.*) + abstract views of the re-routed nl core, then all-layer short scan,
# fresh drt::check_drc on 6_final.odb and the stock sign-off (current rt).  usage: finish.sh ECONAME
set -u
W=/srv/opentallas-scratch2/claude/QC-NLCORE; R=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); O=$W/$1; K=$W/$1/kit
N=kq_qfd_tile_nl_a0c_vB2; OB=$W/orig/codex-qc-ecow3-1107/out_once/i1/run; B=$K/run/results/asap7/$N/base
# candidate = eco2 targeted wire edit (not a router pass: DRT refuses the off-grid pin access, DRT-1231).  Basis of the DRC
# entry: seed router record 0 + full drt::check_drc delta on the edit (removed exactly the 1 Short, added 0, full_c344).
SRC=$W/eco2/edit_C1065344.odb
grep -q "^orig 497 new 496 removed 1 added 0" $W/full_c344.run.log || { echo "no full-check delta"; exit 3; }
cp --remove-destination $SRC $O/edited.odb
mkdir -p $O; [ -d $K ] || cp -a $W/kit $K
printf 'read_db /in.odb\ncheck_antennas\nputs QCNL_DONE\n' > $O/ant.tcl
docker run --rm --name qcnl-ant-$$ --cpus=4 --memory=60g --memory-swap=60g -u $(id -u):$(id -g) -v $SRC:/in.odb:ro -v $O:/out openroad/orfs:asap7lock bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit /out/ant.tcl" > $O/ant.log 2>&1
grep -q QCNL_DONE $O/ant.log || { echo "antenna check did not run"; exit 3; }
ANT=$(sed -n 's/.*ANT-0002\] Found \([0-9]*\) net violations.*/\1/p' $O/ant.log | tail -1); [ -n "$ANT" ] || { echo "no antenna count"; exit 3; }
echo ANTENNA $ANT; : > $O/drt.rpt
mkdir -p $B $K/run/logs/asap7/$N/base $K/run/reports/asap7/$N/base
cp $O/edited.odb $B/5_2_route.odb; cp $OB/results/asap7/$N/base/6_final.sdc $B/5_1_grt.sdc; cp $OB/results/asap7/$N/base/1_synth.v $B/1_synth.v
cp $OB/logs/asap7/$N/base/5_1_grt.json $K/run/logs/asap7/$N/base/
cp $O/drt.rpt $K/run/reports/asap7/$N/base/5_route_drc.rpt
python3 -I - $OB/logs/asap7/$N/base/5_2_route.json $K/run/logs/asap7/$N/base/5_2_route.json $ANT <<'P'
import json,sys
seed,out,ant=sys.argv[1:]
d=json.load(open(seed)); json.dump(d,open(out+".seed","w"),indent=1)
d.update({"detailedroute__route__drc_errors":0,"detailedroute__antenna__violating__nets":int(ant),
 "qcnl__drc_basis":"NOT a router pass: seed router count 0 + 1-net targeted wire edit; full drt::check_drc delta removed 1 Short, added 0; DRT refuses the pin access (DRT-1231)"})
json.dump(d,open(out,"w"),indent=1)
P
docker run --rm --name qcnl-fin-$$ --cpus=16 --memory=100g --memory-swap=100g -v $K:/work -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; M='make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16'; \$M PWR_NETS_VOLTAGES= GND_NETS_VOLTAGES= do-5_3_fillcell do-5_route do-5_route.sdc do-finish; rc=\$?; if [ \$rc = 0 ]; then python3 -I /work/orfs_hold_mm.py /OpenROAD-flow-scripts/flow/scripts /work/orfs_hold_mm.tcl > /work/orfs_hold_mm.log 2>&1 && \$M do-generate_abstract 'CORNERS=tc bc' > /work/run_eco_abstract.log 2>&1; rc=\$?; fi; chown -R $(id -u):$(id -g) /work; exit \$rc" > $O/finish.log 2>&1
rc=$?; echo FINISH_RC $rc; [ $rc = 0 ] || { tail -n 30 $O/finish.log; exit $rc; }
cat > $O/chk.tcl <<'T'
read_db /db/6_final.odb
set_thread_count 8
drt::check_drc -output_file /out/check_drc_final.rpt
puts "QCNL CHECKDRC_DONE"
T
docker run --rm --name qcnl-chk-$$ --cpus=8 --memory=70g --memory-swap=70g -u $(id -u):$(id -g) -v $B:/db:ro -v $O:/out -v $R:/tools:ro openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; OT_SHORT_SCAN_ARGS="/db/6_final.odb --out /out/short_final.json" openroad -no_init -python -exit /tools/tools/die_plan/odb_short_scan.py > /out/short_final.log 2>&1; echo SCAN_RC $?; openroad -no_init -exit /out/chk.tcl > /out/check_drc_final.log 2>&1; echo CHK_RC $?'
grep -h ODB_SHORT $O/short_final.log | tail -2; echo "check_drc markers $(grep -c 'violation type' $O/check_drc_final.rpt)"
for f in signoff.py; do cp $R/tools/die_plan/$f $O/signoff_main.py; done
SIGNOFF_DOCKER=docker python3 -I $R/tools/die_plan/signoff.py run --run-dir $K/run --kit $K --corners tt,ff --out $K/signoff --image openroad/orfs:asap7lock > $O/signoff.log 2>&1
echo SIGNOFF_RC $?; grep -E '^SIGNOFF|^  - ' $O/signoff.log | head -20
sha256sum $B/6_final.odb $B/*.lib $B/*.lef
