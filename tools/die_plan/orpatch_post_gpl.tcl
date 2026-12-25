# TOOL-ORPATCH O2 11-29 (POST_GLOBAL_PLACE hook, written by gen_phys only when OT_EST_NET_LAYERS=1): apply the same per-net layer
# range rule as grt_pre.tcl (OT_GRT_NET_LAYERS "MIN_HPWL_UM Mlo-Mhi [MAX_NETS]", OT_GRT_NET_LAYERS_BUDGET) right after global
# placement, so the placement / resize / CTS estimates (estimate_parasitics -placement with OT_EST_NET_LAYERS=1, patch 50) use
# the layer RC of the range the router will be asked for.  grt_pre.tcl clears every range and re-decides on the final
# placement, so the router never inherits a stale range.  A previous POST_GLOBAL_PLACE hook of the kit runs first.
if {[info exists ::env(OT_ORPATCH_PREV_POST_GPL)] && $::env(OT_ORPATCH_PREV_POST_GPL) ne ""} {
  source $::env(OT_ORPATCH_PREV_POST_GPL)
}
if {[info commands set_net_routing_layers] eq ""} {
  error "OT_EST_NET_LAYERS=1 but this OpenROAD has no set_net_routing_layers (TOOL-ORPATCH image, K/orfs_image)"
}
if {![info exists ::env(OT_GRT_NET_LAYERS)] || $::env(OT_GRT_NET_LAYERS) eq ""} {
  error "OT_EST_NET_LAYERS=1 needs OT_GRT_NET_LAYERS: an estimate on a layer range the router is not given would be a false gain"
}
lassign $::env(OT_GRT_NET_LAYERS) ot_o2_um ot_o2_ly ot_o2_max
set ot_o2_args [list -min_hpwl_um $ot_o2_um -layers $ot_o2_ly]
if {$ot_o2_max ne ""} { lappend ot_o2_args -max_nets $ot_o2_max }
if {[info exists ::env(OT_GRT_NET_LAYERS_BUDGET)] && $::env(OT_GRT_NET_LAYERS_BUDGET) ne ""} { lappend ot_o2_args -budget $::env(OT_GRT_NET_LAYERS_BUDGET) }
set_net_routing_layers -clear
# TOOL-ORPATCH 72 11-29 (COORD: budget must respect each layer's residual capacity): OT_GRT_NET_LAYERS_RESIDUAL=1 runs a
# stock probe global route first; the -budget then limits each gcell to budget x the promoted layers' residual tracks
# (cap - usage) of that route (GRT-9125 logs per-layer use / overflow), so full or overflowed M6-M8 gcells take no
# promoted net.  The flow's own global_route clears the probe and routes from scratch.
if {[info exists ::env(OT_GRT_NET_LAYERS_RESIDUAL)] && [string trim $::env(OT_GRT_NET_LAYERS_RESIDUAL)] eq "1"} {
  if {![info exists ::env(OT_GRT_NET_LAYERS_BUDGET)] || [string trim $::env(OT_GRT_NET_LAYERS_BUDGET)] eq ""} {
    error "OT_GRT_NET_LAYERS_RESIDUAL=1 needs OT_GRT_NET_LAYERS_BUDGET (the fraction of residual capacity to use)"
  }
  set ot_res_t0 [clock seconds]
  global_route -allow_congestion -congestion_iterations 10
  puts "OT_GRT_NET_LAYERS_RESIDUAL stock probe route [expr {[clock seconds] - $ot_res_t0}] s"
}
puts "OT_EST_NET_LAYERS post-GPL promoted [set_net_routing_layers {*}$ot_o2_args] nets (HPWL >= $ot_o2_um um -> $ot_o2_ly); placement estimates use their layer RC"
