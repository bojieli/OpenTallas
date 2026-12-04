#!/bin/bash
# KV-PERIOD: reproduce the image of record (kv_img_mu833_1203_f5link) in this lane's own dir, flow of its build.sh
set -eu
S2=/srv/opentallas-scratch2/claude; w=$S2/KV-PERIOD/work; W=$S2/KV-PERIOD/B; src=$S2/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201
R=$w/root; q=physical/die_plan/qwen_kvsys
if [ ! -d $R ]; then
  mkdir -p $R/$q
  for e in $src/*; do case $(basename $e) in physical|tools|results) ;; *) ln -sfn $e $R/ ;; esac; done
  ln -sfn $src/results $R/results
  for e in $src/physical/*; do [ "$(basename $e)" = die_plan ] || ln -sfn $e $R/physical/; done
  for e in $src/physical/die_plan/*; do [ "$(basename $e)" = qwen_kvsys ] || ln -sfn $e $R/physical/die_plan/; done
  for e in $src/$q/*; do [ "$(basename $e)" = boot_v36 ] || ln -sfn $e $R/$q/; done
  cp -r $src/$q/boot_v36 $R/$q/boot_v36; cp -r $src/tools $R/tools
  chmod -R u+w $R/$q/boot_v36 $R/tools; cp $W/$q/boot_v36/kv_boot_v36.py $R/$q/boot_v36/
  (cd $W; git diff 06a174ff64a^ 06a174ff64a -- tools/qwen_kv_die/kv_static_programme.py) > $w/ksp.patch
  (cd $R && patch -p1 < $w/ksp.patch)
fi
for f in mu_calendar mu_opcal mu_qc_cal mu_frame_brute mu_kv_link_check; do rm -f $R/tools/qwen_static_schedule/$f.py; cp $W/tools/qwen_static_schedule/$f.py $R/tools/qwen_static_schedule/$f.py; done
export OT_KV_CORE_SPLITS=$src/$q/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json OT_KV_MU_FRAME_F=5
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
cd $R
OT_KV_MU_LINK_WINDOWS=1 bash $q/boot_v36/run_mu833.sh $w/bind $w/img_repro
I=$W/results/rtl/kv_img_mu833_1203_f5link
if diff <(cat $I/targets.sha256) <(cat $w/img_repro/targets.sha256); then echo REPRO-IDENTICAL-TO-RECORD; else echo REPRO-DIFFERS; fi
cat $w/img_repro/RECIPE; grep -h -i -E 'token_period|pad' $w/img_repro/img_bnd/program.log | head; echo BUILD-DONE
