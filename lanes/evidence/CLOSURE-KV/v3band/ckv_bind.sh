#!/bin/bash
# CLOSURE-KV 12-19: private root finish / strict bind / plan_gate_pre / ADV of plan_row_CLOSUREKV_v3 on epyc8 (recipe of KV-PV-REBUILD bind_p17_priv.sh).
# usage: ckv_bind.sh root|bind|pre|adv
set -u
STEP=${1:?root, bind, pre or adv}
W=/srv/opentallas-scratch2/claude/CLOSURE-KV/v3band
R=$W/privroot
RT=$W/privlaunch
P=$W/plan_row_CLOSUREKV_v3.json
D=$W/bind
BASE=/srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_P16_c5_v2ne_padram/plan_row_KV-AREA-C5.p16_v2ne_padram.json
POR=$R/physical/die_plan/qwen_kvsys/plan_of_record
C5=$POR/plan_row_KV-AREA-C5.json
A=$W/asbuilt_C3_ROW6.closurekv.json
SRCL=/srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/privlaunch
if [ "$STEP" = root ]; then
  [ -f $W/privroot.copied ] || { echo "REFUSE: copy not finished"; exit 2; }
  # unsplit lineage: the two P17-staged files go back to the live originals (sha checked), their P17 receipts leave with them
  for f in sidecar_kvdie_row6_1201.json split_lane_reference_C3_K5_PREHIT_HGRR2.json; do
    cp --remove-destination $W/live/$f $POR/$f; [ -f $POR/$f.receipt.json ] && mv $POR/$f.receipt.json $W/removed_p17_$f.receipt.json
  done
  echo "sidecar $(sha256sum $POR/sidecar_kvdie_row6_1201.json | cut -c1-16) (want 3c1b7044a233133b) reference $(sha256sum $POR/split_lane_reference_C3_K5_PREHIT_HGRR2.json | cut -c1-16) (want 8b9a000b9a7ca21b) C5 $(sha256sum $C5 | cut -c1-16) (want 8357b39a47656d5b)"
  echo "nlink>1 files: $(find $R -type f -links +1 | wc -l)  symlinks: $(find $R -type l | wc -l)"
  [ -e $RT ] || { mkdir $RT && cp -a $SRCL/tools $RT/tools && cp -a $SRCL/TOOLS_D28.txt $SRCL/TOOLS_D29.txt $SRCL/.rt_launch_filled $RT/ && ln -s $R/physical $RT/physical && ln -s $R/rtl $RT/rtl && ln -s $R/results $RT/results \
      && sed "s#\"src\": \"[^\"]*\"#\"src\": \"$R\"#" $SRCL/.rt_launch_ok > $RT/.rt_launch_ok; }
  cat $RT/.rt_launch_ok; echo; ls -la $RT | cut -c28-
  sed "s#\"base\": \"[^\"]*\"#\"base\": \"$R\"#" $POR/asbuilt_C3_ROW6.json > $A; grep -o "\"base\": \"[^\"]*\"" $A
elif [ "$STEP" = bind ]; then
  [ -d $D ] && { echo "REFUSE: $D exists"; exit 2; }
  mkdir -p $D
  ot-run --mem 320 --threads 32 --disk 20 --dir $D --hosts epyc8 -- bash -c "export OT_PLAN_REMAP_BASE=$C5 OT_REPO_ROOT=$R; cd $RT && python3 -I -B tools/die_plan/bind.py elab $P --asbuilt $A --out $D/out --strict --mem 32 > $D/elab.log 2>&1 && python3 -I -B tools/die_plan/bind.py bind $P --asbuilt $A --out $D/out --strict > $D/bind.log 2>&1" > $D/ot-run.log 2>&1 < /dev/null &
  echo launched
elif [ "$STEP" = pre ]; then
  [ -f $D/out/provenance_bind.json ] || { echo "REFUSE: no finished bind at $D/out"; exit 2; }
  LOG=$W/pre_CLOSUREKV_v3.log
  export OT_PLAN_REMAP_BASE=$C5
  cd $RT && nice -n 5 python3 tools/die_plan/plan_gate_pre.py check --tree . --plan $P --asbuilt $A --baseline-plan $BASE \
      --elab-dir $D/out --sidecar $POR/sidecar_kvdie_row6_1201.json > $LOG 2>&1
  echo "rc=$?"
  grep -E "^(FAIL|PLAN-GATE-PRE)" $LOG | cut -c1-260 | tail -12
  grep -E "TAPREBIND types|GENDRY-SUMMARY|CABIND" $LOG | cut -c1-220 | head -6
  grep -cE "^WARN" $LOG
elif [ "$STEP" = adv ]; then
  cd /srv/opentallas-scratch2/claude/rt/current && python3 -I tools/die_plan/adv_stn_src_hop.py $P --tree=$RT --bind-out=$D/out > $W/adv_stn_src_hop_CLOSUREKV_v3.txt 2>&1
  echo "rc=$?"; grep -c "^FLAG" $W/adv_stn_src_hop_CLOSUREKV_v3.txt; grep "summary" $W/adv_stn_src_hop_CLOSUREKV_v3.txt | cut -c1-240
fi
