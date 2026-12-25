#!/bin/bash
# KV-R5F-BENCH: compile the mixed R5f image with OT_KV_LD_PER_GROUP=1 on a patched copy of the KV-BOOT-R5F root, print word 3 per group
set -eu
S2=/srv/opentallas-scratch2/claude; D=$S2/KV-R5F-BENCH; R=$S2/KV-BOOT-R5F/root; R2=$D/root2
rm -rf $R2; mkdir -p $R2/physical/die_plan/qwen_kvsys
lnx(){ for e in $1/* $1/.[a-z]*; do [ -e "$e" ] || continue; n=$(basename $e); case " $2 " in *" $n "*) ;; *) ln -s $e $3/$n;; esac; done; }
lnx $R "tools physical" $R2
lnx $R/physical "die_plan" $R2/physical
lnx $R/physical/die_plan "qwen_kvsys" $R2/physical/die_plan
lnx $R/physical/die_plan/qwen_kvsys "boot_v36" $R2/physical/die_plan/qwen_kvsys
cp -a $R/tools $R2/tools
cp -a $R/physical/die_plan/qwen_kvsys/boot_v36 $R2/physical/die_plan/qwen_kvsys/boot_v36
python3 $D/patch_ld.py $R2/tools/qwen_kv_die/kv_static_programme.py
cd $R2
set -a; . $S2/KV-BOOT-R5F/img/compile.env; set +a
export OT_KV_CORE_SPLITS=$S2/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201/physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
KD=$S2/KV-BOOT-R5F; A="--ages $KD/img/prep/die_ages_bound_padded.json --rs $KD/img/prep/relay_stages_bound.json --mu --native-contract results/rtl/native_die_cfg_contract_1713/contract.json --capability 1"
for v in 0 1; do
  OT_KV_LD_PER_GROUP=$v python3 physical/die_plan/qwen_kvsys/boot_v36/kv_boot_v36.py compile $A --out $D/ld_out$v > $D/ld_out$v.log 2>&1 || { tail -5 $D/ld_out$v.log; exit 1; }
  python3 - <<PY
w=[int(x,16) for x in open('$D/ld_out$v/target4.hex').read().split()]
print('OT_KV_LD_PER_GROUP=$v word3 LD by group:', [ (g, (w[6*g+3]>>4)&15) for g in (0,1,2,8,9,16,17,24,25)])
PY
done
