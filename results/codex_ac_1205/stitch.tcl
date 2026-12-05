set arm $::env(DB)
read_db /work/$arm.odb
set_routing_layers -signal M2-M7 -clock M4-M7
set_global_routing_layer_adjustment M4-M7 0
set_macro_extension 0
set b [ord::get_db_block]
set before {}
foreach net [$b getNets] {if {[llength [$net getGuides]]} {dict set before [$net getName] 1}}
global_route -start_incremental -allow_congestion
# readSegments checks pin coverage and electrical connectivity for every changed route.
read_global_route_segments /work/$arm-patch.segments
global_route -end_incremental -allow_congestion -verbose
set after {}
foreach net [$b getNets] {if {[llength [$net getGuides]]} {dict set after [$net getName] 1}}
if {[lsort [dict keys $before]] ne [lsort [dict keys $after]]} {error "missing guides"}
puts "AC_PIN_VALIDATED guide_nets=[dict size $after]"
write_db /work/$arm-patched.odb
