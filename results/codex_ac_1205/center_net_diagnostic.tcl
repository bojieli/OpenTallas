foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/aperture.odb
read_sdc /work/constraint.sdc
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set nets {}
set blk [ord::get_db_block]
foreach i [$blk getInsts] {
 if {![[$i getMaster] isBlock]} continue
 set b [$i getBBox]
 foreach it [$i getITerms] {
  if {![regexp {(__clk|__rst_n)\[} [[$it getMTerm] getName]]} continue
  if {[$it getNet] eq "NULL"} continue
  dict set nets [[$it getNet] getName] [$it getNet]
 }
}
puts "AC_DIAG selected=[dict size $nets] nets=[dict keys $nets]"
dict for {name net} $nets {grt::add_net_to_route $net}
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -resistance_aware -congestion_iterations 40 -verbose -allow_congestion -congestion_report_file /work/aperture-cap.rpt
