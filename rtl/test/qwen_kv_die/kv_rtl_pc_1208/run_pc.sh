#!/bin/bash
# usage: run_pc.sh REPO_ROOT OUTDIR
R=$1; O=$2; mkdir -p $O; H=$R/rtl/qwen_sys/host_20261013; T=$(dirname $0)
run(){ n=$1; top=$2; shift 2; iverilog -g2012 -s $top "$@" -o $O/$n.vvp $H/qkd_host_static_pc_emback.sv $H/qkd_host_ingest_station.sv $T/$top.sv 2>$O/$n.cc && vvp -n $O/$n.vvp > $O/$n.log; echo "$n: $(grep -E 'TB_|errors' $O/$n.log | tr '\n' ' ')"; }
run rsel9 tb_qkd_host_pc_rsel
run rsel3 tb_qkd_host_pc_rsel -Ptb_qkd_host_pc_rsel.N=3
run rsel9_NEG tb_qkd_host_pc_rsel -Ptb_qkd_host_pc_rsel.MUT=2
run hop tb_qkd_host_pc_hop
run hop_NEG tb_qkd_host_pc_hop -Ptb_qkd_host_pc_hop.MUT=2
run hop_only tb_qkd_host_pc_hop -Ptb_qkd_host_pc_hop.HES=0
run hes_only tb_qkd_host_pc_hop -Ptb_qkd_host_pc_hop.HOP=0
run hop8 tb_qkd_host_pc_hop -Ptb_qkd_host_pc_hop.NPC=8 -Ptb_qkd_host_pc_hop.TOTAL=400
run sat_pc0 tb_qkd_host_pc_hop -Ptb_qkd_host_pc_hop.NPC=8 -Ptb_qkd_host_pc_hop.MODE=1
run sat_pc7 tb_qkd_host_pc_hop -Ptb_qkd_host_pc_hop.NPC=8 -Ptb_qkd_host_pc_hop.MODE=8
