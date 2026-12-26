# grt_top_over_macro.tcl: keep the top routing layer open over a macro whose obstructions stop one layer below it.
# OpenROAD grt (GlobalRouter.cpp layerIsBlocked / extendObstructions, 6cb3f2b704) closes the highest routing layer over a
# macro that is blocked on the layer below.  With the router's maximum one layer up and that layer at zero capacity, the
# rule no longer meets the real top layer; real shapes and obstructions on it are still counted.
# Opt-in per kit (core_flow.apply grt_top_over_macro=True, recipe key "grt_top_over_macro"); default off, kit unchanged.
#   pre  global route, last line of the hook : ot_topopen_on   (after every layer setting of the kit)
#   post global route, last line of the hook: ot_topopen_off  (after every route of the step: a later full global route
#   with the real maximum would close the layer again); restores the maximum, error on any guide above it
# Only for the six S81 cores the owner named for a top layer of M5 (2026-12-25): exact module names, no patterns.  Another core
# needs its own yes from the owner first.  core_flow.py reads this list, so a kit is refused at generation as well.
set ::ot_topopen_cores {ot_s81sl_cap_ed ot_s81sl_cap_ld ot_s81sl_cap_tr ot_s81sl_cap_rt ot_s81ph_hq_pk2 ot_s81ph_native_sel_hist_bank}
proc ot_topopen_on {} {
  set core [expr {[info exists ::env(DESIGN_NAME)] ? $::env(DESIGN_NAME) : ""}]
  if {[lsearch -exact $::ot_topopen_cores $core] < 0} { error "OT_TOPOPEN: '$core' is not one of the approved cores" }
  set b [ord::get_db_block]; set t [ord::get_db_tech]
  set top $::env(MAX_ROUTING_LAYER); set min $::env(MIN_ROUTING_LAYER)
  set lv [[$t findLayer $top] getRoutingLevel]; set up [[$t findRoutingLayer [expr {$lv+1}]] getName]
  set_routing_layers -signal $min-$up -clock $min-$up
  set_global_routing_layer_adjustment $up 1.0   ;# only after set_routing_layers: ignored for a layer above the maximum
  if {abs([[$t findLayer $up] getLayerAdjustment] - 1.0) > 1e-6} { error "OT_TOPOPEN: $up is not closed" }
  puts "OT_TOPOPEN on: router maximum $up with zero capacity, real top layer $top"
}
proc ot_topopen_off {} {
  set b [ord::get_db_block]; set t [ord::get_db_tech]
  set top $::env(MAX_ROUTING_LAYER); set min $::env(MIN_ROUTING_LAYER); set lv [[$t findLayer $top] getRoutingLevel]
  set bad 0
  foreach n [$b getNets] { foreach g [$n getGuides] { if {[[$g getLayer] getRoutingLevel] > $lv} { incr bad; if {$bad<=5} { puts "OT_TOPOPEN guide above $top: [$n getName]" } } } }
  set_routing_layers -signal $min-$top -clock $min-$top
  if {$bad} { error "OT_TOPOPEN: $bad guides above $top" }
  if {[$b getMaxRoutingLayer] != $lv} { error "OT_TOPOPEN: maximum not restored" }
  puts "OT_TOPOPEN off: 0 guides above $top, maximum restored to $top"
}
