#!/bin/bash
# usage: dplneg.sh TAG UNIT KITDIR   (copy of one unit's 3_4_place_resized.odb; DEFAULT negotiation legalizer; live job untouched)
tag=$1; unit=$2; kit=$3
S=/srv/opentallas-scratch2/claude/S81-SVC-OWNER/dplneg/$tag
src=$kit/gen/$unit
mkdir -p $S/run/results/asap7/dp_$unit/base
cp $src/run/results/asap7/dp_$unit/base/3_4_place_resized.odb $S/run/results/asap7/dp_$unit/base/
cp $src/dpl_unstick.tcl $src/face_flops_release.tcl $S/
for f in $(grep -ho "source /work/[A-Za-z0-9_./-]*" $src/dpl_unstick.tcl $src/face_flops_release.tcl 2>/dev/null | sed 's#source /work/##' | sort -u); do [ -f $src/$f ] && cp $src/$f $S/; done
sed "s/UNIT/$unit/" /tmp/dplrun.tcl.tpl > $S/dplrun.tcl
echo "$S"
docker run -d --name dplneg-$tag --memory 40g --cpus 4 -e DPLH_CAP=full -e DPLH_MODE= -e DPLH_UNSTICK=dpl_unstick.tcl -v $S:/work openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /work; openroad -exit -no_init -threads 4 -no_splash /work/dplrun.tcl > /work/neg.log 2>&1' >/dev/null && echo launched dplneg-$tag
