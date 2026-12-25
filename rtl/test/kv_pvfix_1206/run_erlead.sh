#!/bin/bash
# KV-PVFIX: qkd_pv16_erlead lockstep bench.  usage: run_erlead.sh RTL_ROOT OUT   (RTL_ROOT holds rtl/ of the tree with qkd_pv16_vport_b)
set -u
rtl=$1; out=$2; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$out"
fix=${KVPF_RTL:-$rtl/qwen_sys/kv_pvfix_20261206}
src="$here/tb_kvpf_erlead.sv $fix/qkd_pv16_erlead.sv $fix/qkd_pv16_vport_be.sv $rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv"
DEF=""
fail=0
one() {  # name expect D R LEAD ADV MUT BADCFG
  local n=$1 exp=$2; shift 2
  iverilog -g2012 $DEF -s tb_kvpf_erlead -Ptb_kvpf_erlead.D=$1 -Ptb_kvpf_erlead.R=$2 -Ptb_kvpf_erlead.LEAD=$3 -Ptb_kvpf_erlead.ADV=$4 \
     -Ptb_kvpf_erlead.MUT=$5 -Ptb_kvpf_erlead.BADCFG=$6 -o "$out/$n.vvp" $src || { echo "$n COMPILE-FAIL"; fail=1; return; }
  local r; r=$(vvp "$out/$n.vvp" | grep KVPF_ERLEAD | tail -1)
  echo "$n expect=$exp :: $r"
  case "$r" in *"KVPF_ERLEAD $exp"*) ;; *) fail=1; echo "  UNEXPECTED";; esac
}
# the 16 m5 ports: name DQ RT LEAD ADV (ADV = max(0, LEAD - (DQ + RT + 2)))
while read -r vp dq rt lead; do
  adv=$(( lead - (dq + rt + 2) )); [ $adv -lt 0 ] && adv=0
  one "${vp}_good" PASS $dq $rt $lead $adv 0 0
  one "${vp}_mut1" FAIL $dq $rt $lead $adv 1 0
  one "${vp}_mut2" FAIL $dq $rt $lead $adv 2 0
done < "$here/ports_m5.txt"
# hub form: the lead cell sits at the request source (ADV = the landed pr depth), LEAD counted to the V port's out_valid
one hub_EN_3 PASS 15 87 169 93 0 0
one hub_EN_3_mut1 FAIL 15 87 169 93 1 0
one hub_EN_3_mut2 FAIL 15 87 169 93 2 0
one hub_ES_2 PASS 0 95 54 66 0 0
one min_lead PASS 0 1 1 0 0 0
one max_tap  PASS 15 95 1 0 0 0
one adv_only PASS 0 1 40 37 0 0
# the one-master form qkd_pv16_vport_be (ADV 0; a long lead needs the DQ word raised: DQ 40 for EN_3)
DEF="-DKVPF_USE_BE"
one be_EN_0 PASS 15 91 63 0 0 0
one be_EN_0_mut1 FAIL 15 91 63 0 1 0
one be_EN_0_mut2 FAIL 15 91 63 0 2 0
one be_ES_2 PASS 0 95 14 0 0 0
DEF="-DKVPF_USE_BE -Ptb_kvpf_erlead.DB=47"
one be_EN_3_dq40 PASS 40 87 129 0 0 0
one be_EN_3_dq39 FAIL 39 87 129 0 0 0     # DQ one short of LEAD - RT - 2: sticky fault
DEF=""
one badcfg_fault FAIL 15 87 100 0 0 1      # boot word {0,1}: tap out of range -> sticky fault, no rd
echo "RESULT fail=$fail"; exit $fail
