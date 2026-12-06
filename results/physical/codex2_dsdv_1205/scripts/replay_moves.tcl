proc pin_geometry {master} {
  set shapes {}
  foreach term [$master getMTerms] {
    set rects {}
    foreach pin [$term getMPins] {
      foreach box [$pin getGeometry] {
        lappend rects [list [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
      }
    }
    lappend shapes [list [$term getName] [$term getIoType] [$term getSigType] [lsort $rects]]
  }
  return [list [$master getWidth] [$master getHeight] [lsort $shapes]]
}

proc bindings {inst} {
  set ans {}
  foreach term [$inst getITerms] {
    set net [$term getNet]
    lappend ans [list [[$term getMTerm] getName] [expr {$net eq "NULL" ? "-" : [$net getName]}]]
  }
  return [lsort $ans]
}
set block [ord::get_db_block]
foreach {name old new} {
rebuffer213437 BUFx3_ASAP7_75t_L BUFx3_ASAP7_75t_SL
clkbuf_leaf_34_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
wire128925 BUFx12f_ASAP7_75t_L BUFx12f_ASAP7_75t_SL
wire128926 BUFx12f_ASAP7_75t_L BUFx12f_ASAP7_75t_SL
max_length128927 BUFx12f_ASAP7_75t_L BUFx12f_ASAP7_75t_SL
clkbuf_3_2_1_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_3_2_0_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_2_1_1_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_2_1_0_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_1_0_2_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_1_0_1_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_1_0_0_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
clkbuf_0_clk_t24 BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
wire128908 BUFx6f_ASAP7_75t_SL BUFx6f_ASAP7_75t_R
max_length128909 BUFx6f_ASAP7_75t_SL BUFx6f_ASAP7_75t_R
wire128913 BUFx6f_ASAP7_75t_SL BUFx6f_ASAP7_75t_R
load_slew105181 BUFx6f_ASAP7_75t_L BUFx6f_ASAP7_75t_SL
wire200008 BUFx12f_ASAP7_75t_L BUFx12f_ASAP7_75t_SL
wire204755 BUFx12f_ASAP7_75t_L BUFx12f_ASAP7_75t_SL
wire206579 BUFx6f_ASAP7_75t_L BUFx6f_ASAP7_75t_SL
clk_c1_tb0_d5 BUFx4_ASAP7_75t_R BUFx4_ASAP7_75t_SL
clk_c1_tb0_d4 BUFx4_ASAP7_75t_R BUFx4_ASAP7_75t_SL
clk_c1_tb0_d3 BUFx4_ASAP7_75t_R BUFx4_ASAP7_75t_SL
clk_c1_tb0_d2 BUFx4_ASAP7_75t_R BUFx4_ASAP7_75t_SL
clk_c1_tb0_d1 BUFx4_ASAP7_75t_R BUFx4_ASAP7_75t_SL
clk_c1_tb0_d0 BUFx4_ASAP7_75t_R BUFx4_ASAP7_75t_SL
clkbuf_leaf_20_clk_t26_regs BUFx24_ASAP7_75t_R BUFx24_ASAP7_75t_SL
} {
  set inst [$block findInst $name]
  set previous [$inst getMaster]
  set next [[ord::get_db] findMaster $new]
  if {[$previous getName] ne $old || [pin_geometry $previous] ne [pin_geometry $next]} {error "physical footprint changed $name"}
  set before [bindings $inst]
  replace_cell [get_cells $name] [lindex [get_lib_cells */$new] 0]
  if {[[$inst getMaster] getName] ne $new || [bindings $inst] ne $before} {error "connectivity changed $name"}
}
if {![design_is_routed]} {error "replay has unrouted nets"}
puts "REPLAY27 identical terminal shapes and net bindings incl power; routed 1"
