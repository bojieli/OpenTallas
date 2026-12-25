#!/bin/bash
# usage: run.sh REPO_ROOT GENERATED_PARENT OUTDIR
R=$1; P=$2; O=$3; T=$(dirname $0); mkdir -p $O
python3 $T/mk.py $P $O
CH="$R/rtl/physical/ot_qwen_die_cdc_ch.sv $R/rtl/lib/ot_reset_sync.sv $R/rtl/qwen_sys/host_20261013/qkd_host_rx_pad5.sv $O/kvhw_mods.sv"
ch(){ n=$1; shift; iverilog -g2012 -i -s tb_kvhw_channel "$@" -o $O/$n.vvp $CH $T/tb_kvhw_channel.sv >$O/$n.cc 2>&1 && timeout 600 vvp -n $O/$n.vvp > $O/$n.log; echo "$n: $(grep -E 'TB_|errors=' $O/$n.log | tr '\n' ' ')"; }
ch chan
ch chan_NEG_valid -DNEG_VALID
ch chan_NEG_credit -DNEG_CREDIT
ch chan_sat -Ptb_kvhw_channel.SAT=1
ch chan_sat_G_only -Ptb_kvhw_channel.SAT=1 -Ptb_kvhw_channel.DB=0 -Ptb_kvhw_channel.DH=0
ch chan_sat_B_only -Ptb_kvhw_channel.SAT=1 -Ptb_kvhw_channel.DG=0 -Ptb_kvhw_channel.DH=0
ch chan_sat_H_only -Ptb_kvhw_channel.SAT=1 -Ptb_kvhw_channel.DG=0 -Ptb_kvhw_channel.DB=0
ff(){ n=$1; src=$2; shift 2; iverilog -g2012 -s tb_kvhw_fifo_chain "$@" -o $O/$n.vvp $O/kvhw_mods.sv $src $T/tb_kvhw_fifo_chain.sv >$O/$n.cc 2>&1 && timeout 900 vvp -n $O/$n.vvp > $O/$n.log; echo "$n: $(grep -E 'TB_|errors ' $O/$n.log | tr '\n' ' ')"; }
ff fifo $O/kvhw_chains.sv
ff fifo_sat $O/kvhw_chains.sv -Ptb_kvhw_fifo_chain.SAT=1
# control: the second ox read stage is fed without back-pressure from the third
sed 's/\.rd(!kvhw_fpr_ox_b_full), \.empty(kvhw_fpr_ox_a2_empty)/.rd(1'"'"'b1), .empty(kvhw_fpr_ox_a2_empty)/' $O/kvhw_chains.sv > $O/kvhw_chains_neg.sv
cmp -s $O/kvhw_chains.sv $O/kvhw_chains_neg.sv && echo "NEG not injected"
ff fifo_NEG $O/kvhw_chains_neg.sv
