#!/bin/bash
# reseatrun.sh KIT : reseat the global-placed db, then resize..CTS, route at the kit's MAX layer, export
kit=$1; D=$(dirname $kit); W=/srv/opentallas-scratch2/claude/KV-DISPATCH; export OT_LANE=KV-DISPATCH
img=$(cat $D/orfs_image); rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
R=$(ls -d $kit/run/results/asap7/*/base | head -1); B=${R#$kit/}
if ! ls $kit/run/results/asap7/*/base/3_3_place_gp.odb >/dev/null 2>&1; then
  # run synth .. global place, stopping at the resize step (PRE_RESIZE hook) so the reseat can edit the placed database
  h=$kit/gp_noconverge_gate.tcl
  grep -q OT_STOP_AT_GP $h || { cp -p $h $h.prestop; { echo 'if {[file exists /work/STOP_AT_GP]} { error "OT_STOP_AT_GP (reseat pass next)" }'; cat $h.prestop; } > $h; touch -r $h.prestop $h; }
  touch $kit/STOP_AT_GP
  /usr/local/bin/ot-heavy --mem 64 -- env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash $D/run_kit.sh $kit cts 64 16
  rm -f $kit/STOP_AT_GP
  ls $kit/run/results/asap7/*/base/3_3_place_gp.odb >/dev/null 2>&1 || { echo "RESEAT: no global-placed database"; exit 1; }
  rm -f $kit/FAIL_* $kit/resume.json
  R=$(ls -d $kit/run/results/asap7/*/base | head -1); B=${R#$kit/}
fi
if [ ! -f $kit/legreseat.done ]; then
  [ -f $R/3_3_place_gp.odb.orig ] || cp -p $R/3_3_place_gp.odb $R/3_3_place_gp.odb.orig
  cp $W/S14c/legreseat.py $kit/legreseat.py
  /usr/local/bin/ot-heavy --mem 48 -- docker run --rm --user $(id -u):$(id -g) -e HOME=/work -v $kit:/work -e IN=/work/$B/3_3_place_gp.odb.orig -e OUT=/work/$B/3_3_place_gp.odb $img bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit -python /work/legreseat.py" > $kit/legreseat.log 2>&1 || { echo "RESEAT FAILED"; tail -5 $kit/legreseat.log; exit 1; }
  grep -a LEGRESEAT $kit/legreseat.log || { echo "RESEAT no result"; exit 1; }
  touch $kit/legreseat.done
fi
/usr/local/bin/ot-heavy --mem 64 -- env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash $D/run_kit.sh $kit cts 64 16
find $R -name 4_cts.odb -size +1M | grep -q . || { echo "no 4_cts.odb"; exit 1; }
python3 -I "$rt/tools/autopilot/stage1_resume.py" "$kit" --from grt --runner "$D/run_kit.sh" --mem 160 --threads 16
/usr/local/bin/ot-heavy --mem 160 -- env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash $D/run_kit_stage1.sh $kit route 160 16
echo "RESEAT chain ended rc=$?"
