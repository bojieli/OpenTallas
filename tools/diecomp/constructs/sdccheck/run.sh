#!/bin/bash
# SDC selection check on a synthesised netlist (yosys + OpenSTA, no P&R): the emitted exceptions must select cells/pins and
# time exactly the intended arcs.  Run from a tree holding the repo files plus m/ot_sram_1r1w_32x128_m1_tt.lib:
#   ot-run --mem 8 --threads 2 --dir $PWD -- bash tools/diecomp/constructs/sdccheck/docker.sh ; reports in out/*.rpt
set -e
export PATH=$PATH:/OpenROAD-flow-scripts/tools/install/OpenROAD/bin:/OpenROAD-flow-scripts/tools/install/yosys/bin
L=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
mkdir -p lib out; for f in $L/*RVT_TT*; do case $f in *FAKE*) ;; *.gz) gunzip -c $f > lib/$(basename ${f%.gz});; *.lib) cp $f lib/;; esac; done
MAC=m/ot_sram_1r1w_32x128_m1_tt.lib
python3 tools/diecomp/constructs/emit.py emit tools/diecomp/constructs/sdccheck/spec_mcp.json --out out
python3 tools/diecomp/constructs/emit.py emit tools/diecomp/constructs/sdccheck/spec_rate.json --out out
ABC=""; for f in lib/*AO* lib/*INVBUF* lib/*OA* lib/*SIMPLE*; do ABC="$ABC -liberty $f"; done
SEQ=$(ls lib/*SEQ*)
syn() { top=$1; shift
cat > out/$top.ys <<Y
read_liberty -lib $MAC
read_liberty -lib $SEQ
read_verilog -sv -DSYNTHESIS $*
synth -flatten -top $top
dfflibmap -liberty $SEQ
abc $ABC
opt_clean -purge
write_verilog -noattr -noexpr -nohex -nodec out/$top.v
Y
yosys -q -l out/$top.yslog out/$top.ys; }
syn dcw_s22 rtl/common/diecomp/ot_dc_mcp_port.sv out/dcw_s22.sv
syn rate_top rtl/common/diecomp/ot_dc_phase.sv rtl/physical/a0_core/ot_a0_icg_hop.sv out/dcw_sr2.sv tools/diecomp/constructs/sdccheck/rate_top.sv
sta_one() { top=$1; name=$2; body=$3
{ for f in lib/*.lib; do echo "read_liberty $f"; done; echo "read_liberty $MAC"
  echo "read_verilog out/$top.v"; echo "link_design $top"
  echo "create_clock -name ck -period 833 [get_ports ck]"
  echo "source out/$name.sdc"; echo "ot_dc_sdc_$name \"\""
  cat $body; echo exit; } > out/$top.tcl
sta -no_init -no_splash -exit out/$top.tcl > out/$top.rpt 2>&1 || { tail -20 out/$top.rpt; return 1; }; }
cat > out/q1.tcl <<'T'
puts "=== macro -> capture (expect required = 2 x 833)"; report_checks -from [get_cells u_mac] -path_delay max -group_count 1
puts "=== macro -> capture hold"; report_checks -from [get_cells u_mac] -path_delay min -group_count 1
puts "=== addr flop -> macro addr pin (expect 2 x 833)"; report_checks -to [get_pins u_mac/r_addr_in*] -path_delay max -group_count 1
puts "=== ce flop -> macro ce pin (expect 833)"; report_checks -to [get_pins u_mac/r_ce_in] -path_delay max -group_count 1
T
cat > out/q2.tcl <<'T'
set r [get_cells -quiet u_loop/*]; puts "region cells [llength $r]"
puts "=== inside loop (expect 2 x 833)"; report_checks -through [get_pins u_loop/u_mem/rd_out*] -path_delay max -group_count 1
puts "=== inside loop hold"; report_checks -through [get_pins u_loop/u_mem/rd_out*] -path_delay min -group_count 1
puts "=== phase flop -> loop (expect 833)"; report_checks -from [get_cells -hierarchical *u_ph*] -through [get_pins u_loop/u_mem/r_ce_in] -path_delay max -group_count 1
puts "=== r_ce"; report_checks -to [get_pins u_loop/u_mem/r_ce_in] -path_delay max -group_count 1
T
sta_one dcw_s22 dcw_s22 out/q1.tcl
sta_one rate_top dcw_sr2 out/q2.tcl
