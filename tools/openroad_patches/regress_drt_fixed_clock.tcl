# Reduced from the routed DEF of QC sle_hc0, record c72dabec9742.
if {$::env(STAGE) eq "check"} {
  read_db $::env(OUT)/routed.odb
  drt::check_drc -output_file $::env(OUT)/final.rpt
  exit
}
set lef /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $lef/asap7_tech_1x_201209.lef
foreach v {R L SL} {
  read_lef $lef/asap7sc7p5t_28_${v}_1x_220121a.lef
}
read_def /fixture/drt_fixed_clock.def
set b [ord::get_db_block]
# Control for the specific conflict between the B pin access and frozen clock.
# The adjacent row in this fixture is empty at the target site.
if {[info exists ::env(RESEAT)] && $::env(RESEAT) eq "1"} {
  set inst [$b findInst u_bound.u_r8b_strap_r8pad_u_xh0_a_d/_7838_]
  $inst setOrient MX
  $inst setLocation 195750 15930
  set box [$inst getBBox]
  foreach other [$b getInsts] {
    if {$other eq $inst} continue
    set candidate [$other getBBox]
    if {[$box xMin] < [$candidate xMax] && [$candidate xMin] < [$box xMax]
        && [$box yMin] < [$candidate yMax] && [$candidate yMin] < [$box yMax]} {
      error "control placement overlaps [$other getName]"
    }
  }
}
proc clock_wires {block} {
  set result [dict create]
  foreach net [$block getNets] {
    if {[$net getSigType] ne "CLOCK"} continue
    set w [$net getWire]
    set tokens {}
    for {set i 0} {$i < [$w length]} {incr i} {
      lappend tokens [$w getOpcode $i] [$w getData $i]
    }
    dict set result [$net getName] $tokens
  }
  return $result
}
set before [clock_wires $b]
if {[dict size $before] != 5} { error "expected the five FIXED clock nets" }
set dirty {net1706 net107931 net103568 u_bound.u_r8b_strap_r8pad_u_xh0_a_d/net62258 u_bound.u_r8b_strap_r8pad_u_xh0_a_d/_6271_ net868}
foreach name $dirty { odb::dbWire_destroy [[$b findNet $name] getWire] }
set_routing_layers -signal M2-M7 -clock M2-M7
set_nets_to_route $dirty
global_route -allow_congestion
detailed_route -droute_end_iter 64 -verbose 1 -output_drc $::env(OUT)/router.rpt
if {$before ne [clock_wires $b]} { error "changed FIXED clock wires" }
foreach name $dirty {
  if {[[$b findNet $name] getWire] eq "NULL"} { error "unrouted net $name" }
}
puts "ROUTE_DRVS [drt::detailed_route_num_drvs]"
write_db $::env(OUT)/routed.odb
