# TAPBAL-CLOCKS known answer: ot_cf_path_clocks must give what `get_property $pin clocks` gives, on every instance pin.
set P /OpenROAD-flow-scripts/flow/platforms/asap7
foreach f [glob $P/lef/asap7_tech_1x_201209.lef $P/lef/asap7sc7p5t_28_R_1x_220121a.lef] { read_lef $f }
foreach f [glob $P/lib/NLDM/asap7sc7p5t_*_RVT_FF_nldm_*.lib*] { read_liberty $f }
read_verilog /ct/tc_known.v
link_design tc_known
source /common/clock_family.tcl
create_clock -name clk -period 500 [get_ports {clk clk_t1}]
create_clock -name other -period 700 [get_ports clk2]
create_generated_clock -name half -source [get_ports clk2] -divide_by 2 [get_pins fdiv/QN]
set_propagated_clock [all_clocks]
set first 1
foreach i {b0 i1 m fa fb fc fm fdiv fg fn} {
  foreach pin [get_pins $i/*] {
    set want [lsort [lmap c [get_property $pin clocks] {get_full_name $c}]]
    set got [lsort [ot_cf_path_clocks $pin]]
    puts "TC [get_full_name $pin] want {$want} got {$got} [expr {$want eq $got ? "SAME" : "DIFF"}]"
  }
}
puts "TC_DONE"
