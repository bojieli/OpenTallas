# same source port (ck_a -> ck_a) vs cross port (ck_a -> ck_b) under one clock with per-port source early/late windows
set plat /OpenROAD-flow-scripts/flow/platforms/asap7
foreach f [glob $plat/lib/NLDM/*RVT_TT*] { read_liberty $f }
read_lef $plat/lef/asap7_tech_1x_201209.lef
read_lef $plat/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_verilog /rev/repro.v
link_design repro
create_clock -name clk -period 833 [get_ports {ck_a ck_b}]
foreach p {ck_a ck_b} {
  set_clock_latency -source -early -clock clk -92.6 [get_ports $p]
  set_clock_latency -source -late -clock clk 2.0 [get_ports $p]
}
puts "R crpr enabled=[sta::crpr_enabled] mode=[sta::crpr_mode]"
foreach mode {ideal propagated} {
  if {$mode eq "propagated"} { set_propagated_clock [all_clocks] }
  foreach en {1 0} {
    set sta_crpr_enabled $en
    foreach cap {f_s f_x} {
      foreach d {max min} {
        puts "R CASE clock=$mode crpr=$en capture=$cap check=$d"
        report_checks -path_delay $d -from [get_cells f_l] -to [get_pins $cap/D] -format full_clock_expanded -digits 2
      }
    }
  }
}
