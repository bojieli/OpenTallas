#!/bin/bash
# usage: syn.sh DEPTH CRCREG   -> out_D_C/{net.v,yosys.log,sta.log}
set -u
D=$1; C=$2; O=out_${D}_${C}; mkdir -p $O; L=/srv/opentallas-scratch2/claude/PAIR-ELASTIC/syn/libs; W=/srv/opentallas-scratch2/claude/PAIR-ELASTIC/wt/rtl/qwen_sys/split_20261014
LIBS=$(ls $L/asap7sc7p5t_{AO,OA,SIMPLE,INVBUF}_RVT_TT_nldm_*.lib)
cat $LIBS > $O/comb.lib 2>/dev/null
Y=$HOME/.local/opentallas-tools/bin/yosys
$Y -q -l $O/yosys.log -p "read_verilog -sv -DSYNTHESIS -DOT_PAIR_ELASTIC_DEPTH=$D $W/ot_qwen_crc_parallel.sv $W/ot_qwen_slot_land.sv wrap.sv; chparam -set CRCREG $C pe_land_wrap; hierarchy -top pe_land_wrap; synth -flatten -top pe_land_wrap; memory_map; opt -fast; dfflibmap -liberty $L/asap7sc7p5t_SEQ_RVT_TT_nldm_220123.lib; abc -D 833 $(for l in $LIBS; do echo -n "-liberty $l "; done); opt_clean; stat $(for l in $LIBS $L/asap7sc7p5t_SEQ_RVT_TT_nldm_220123.lib; do echo -n "-liberty $l "; done); write_verilog -noattr -noexpr $O/net.v" > $O/yosys.out 2>&1
grep -E "Chip area|Number of cells|DFF|cells$" $O/yosys.log | tail -8
cat > $O/sta.tcl <<TCL
foreach l [glob $L/asap7sc7p5t_*_RVT_TT_nldm_*.lib] { read_liberty \$l }
read_verilog $O/net.v
link_design pe_land_wrap
create_clock -name ck -period 833 [get_ports clk]
set_input_delay 0 -clock ck [all_inputs]
set_output_delay 0 -clock ck [all_outputs]
report_checks -path_delay max -group_count 1 -fields {fanout} -digits 1
report_wns
report_tns
TCL
$HOME/.local/opentallas-tools/bin/sta -no_init -exit $O/sta.tcl > $O/sta.log 2>&1
grep -E "^Startpoint|^Endpoint|slack|wns|tns" $O/sta.log | head -8
