# GENERATED-COPY of tools/die_plan/grt_pre.tcl (PRE_GLOBAL_ROUTE hook, FLOW 2026-10-25): FF-only GRT step binds the IO
# virtual clock to the FF insertion (vclk_corner.tcl, OT_VCLK_CORNER=ff from run_kit.sh) before the hold repair;
# optional repeater pitch (grt_maxwire.tcl, OT_MAXWIRE_UM).
set gp_dir [file dirname [file normalize [info script]]]
# KW-FIX-16 11-05: a GRT resumed from 4_cts.odb takes the signal layer range from MIN/MAX_ROUTING_LAYER (grt_layers.tcl)
if {[file exists [file join $gp_dir grt_layers.tcl]]} { source [file join $gp_dir grt_layers.tcl] }
# QC-DRTMASS 12-06: packed-cluster prediction from the placed database (pack_check.tcl; advisory, OT_PACK_CHECK_STOP=1 / _STOP_HOT=n / _STOP_VERT=n stop, PACKED-SEVERE log line,
# OT_PACK_CHECK=0 off).  GRT rates these clusters routable; detail route opens at 100k+ violations on them.
if {[file exists [file join $gp_dir pack_check.tcl]]} {
  # the source itself is guarded too: a syntax error in pack_check.tcl (unbalanced brace) must not stop the flow
  if {[catch {source [file join $gp_dir pack_check.tcl]} ot_pc_err]} {
    puts "OT_PACK_CHECK skipped: $ot_pc_err"
  } else {
    ot_pack_check_guarded grt   ;# a failure inside the check never stops the flow; only its own OT_PACK_CHECK: stop is rethrown
  }
}
source [file join $gp_dir vclk_corner.tcl]
# TOOL-ORPATCH P3 11-28 (gen env OT_GRT_NET_LAYERS = "MIN_HPWL_UM Mlo-Mhi [MAX_NETS]", patched image K/orfs_image): every signal
# net whose pin-bbox HPWL >= MIN_HPWL_UM is routed on Mlo-Mhi only (per-net range stored on the dbNet, so DRT and later
# stages keep it).  Stock OpenROAD has no per-net layer range; a stock image fails here instead of silently ignoring it.
if {[info exists ::env(OT_GRT_NET_LAYERS)] && $::env(OT_GRT_NET_LAYERS) ne ""} {
  if {[info commands set_net_routing_layers] eq ""} {
    error "OT_GRT_NET_LAYERS=$::env(OT_GRT_NET_LAYERS) but this OpenROAD has no set_net_routing_layers (TOOL-ORPATCH P3 image, K/orfs_image)"
  }
  lassign $::env(OT_GRT_NET_LAYERS) ot_p3_um ot_p3_ly ot_p3_max
  set ot_p3_args [list -min_hpwl_um $ot_p3_um -layers $ot_p3_ly]
  if {$ot_p3_max ne ""} { lappend ot_p3_args -max_nets $ot_p3_max }
  # O1b: OT_GRT_NET_LAYERS_BUDGET = fraction of the promoted layers' tracks per 20 um bin (soft mode: OT_GRT_NET_LAYERS_SOFT=1)
  if {[info exists ::env(OT_GRT_NET_LAYERS_BUDGET)] && $::env(OT_GRT_NET_LAYERS_BUDGET) ne ""} { lappend ot_p3_args -budget $::env(OT_GRT_NET_LAYERS_BUDGET) }
  # O2 11-29: ranges set after GPL for the estimate (orpatch_post_gpl.tcl) are re-decided here on the final placement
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
  puts "OT_GRT_NET_LAYERS promoted [set_net_routing_layers {*}$ot_p3_args] nets (HPWL >= $ot_p3_um um -> $ot_p3_ly)"
}
if {[info exists ::env(OT_MAXWIRE_UM)] && $::env(OT_MAXWIRE_UM) ne ""} { source [file join $gp_dir grt_maxwire.tcl] }
# FT-HOP-M2-WIRE 11-12: repeater pitch on the ft-station hop nets only (ft_hop_maxwire.tcl, OT_FT_MAXWIRE_UM)
if {[info exists ::env(OT_FT_MAXWIRE_UM)] && $::env(OT_FT_MAXWIRE_UM) ne "" && [file exists [file join $gp_dir ft_hop_maxwire.tcl]]} { source [file join $gp_dir ft_hop_maxwire.tcl] }
# FLOW-23 11-02 HOLD-GUARD-GRT: progress/time bound for the single-mode GRT hold repair (hold_guard_grt.tcl; OT_HOLD_GUARD=0 off)
if {[file exists [file join $gp_dir hold_guard_grt.tcl]]} { source [file join $gp_dir hold_guard_grt.tcl] }
# DIE-HBM-97 11-09 HOPLATCH-HOLD (COORD; qmca_vSR3: 85 hop latches re-hung on their capture tap, setup 0 viol, but FF hold
# -22.62 / 33 on u_rrl_* -> u_fl_rst_*: GRT hold repair closed to +0.27 at margin 0, routed RC took 22.6 ps): a hop latch
# matched by OT_HOP_LATCH_CAPTURE_TAP may sit on its CAPTURE tap, so its launch -> latch hop crosses the tap boundary.
# Safe by construction: its clock pin gets -hold uncertainty OT_HOP_LATCH_HOLD_PS (default 30) for the GRT hold repair
# only, so the repair pads that hop past the GRT -> routed RC shift.  grt_post.tcl removes it before 5_1_grt.sdc is
# written: sign-off constraints, margins and acceptance are unchanged.  OT_HOP_LATCH_HOLD_PS=0 = off.
proc ot_hop_latch_hold_pins {blk res} {
  set out {}
  foreach i [$blk getInsts] {
    set nm [$i getName]
    if {![regexp {(^|[./])u_fl_} $nm]} continue
    set hit 0
    foreach re $res { if {[regexp -- $re $nm]} { set hit 1; break } }
    if {!$hit} continue
    foreach it [$i getITerms] {
      if {[[$it getMTerm] getName] eq "CLK" && [$it getNet] ne "NULL"} { lappend out "$nm/CLK"; break }
    }
  }
  return $out
}
set ::ot_hlh_pins {}
if {[info exists ::env(OT_HOP_LATCH_CAPTURE_TAP)] && [string trim $::env(OT_HOP_LATCH_CAPTURE_TAP)] ne ""} {
  set ot_hlh_ps [expr {[info exists ::env(OT_HOP_LATCH_HOLD_PS)] && $::env(OT_HOP_LATCH_HOLD_PS) ne "" ? $::env(OT_HOP_LATCH_HOLD_PS) : 30}]
  if {$ot_hlh_ps > 0} {
    set ot_hlh_u $ot_hlh_ps   ;# SDC / liberty time unit = 1 ps (gen_phys LIB_TIME_UNIT_PS)
    foreach ot_hlh_n [ot_hop_latch_hold_pins [ord::get_db_block] $::env(OT_HOP_LATCH_CAPTURE_TAP)] {
      set ot_hlh_p [sta::find_pin $ot_hlh_n]
      if {$ot_hlh_p eq "NULL" || $ot_hlh_p eq ""} continue
      set_clock_uncertainty -hold $ot_hlh_u $ot_hlh_p
      lappend ::ot_hlh_pins $ot_hlh_p
    }
    puts "OT_HOP_LATCH_HOLD [llength $::ot_hlh_pins] hop latch clock pins carry -hold uncertainty $ot_hlh_ps ps for the GRT hold repair"
  }
}
# PG-AWARE-1 11-14 PG-CELL-KEEPOUT (OT_PG_CELL_KEEPOUT=1): placement blockages over the M5 x M6 PG crossings and a
# detailed_placement that moves the cells under them, before global_route and every GRT repair; grt_post.tcl removes them.
if {[info exists ::env(OT_PG_CELL_KEEPOUT)] && $::env(OT_PG_CELL_KEEPOUT) eq "1" && [file exists [file join $gp_dir pg_cell_keepout.tcl]]} {
  source [file join $gp_dir pg_cell_keepout.tcl]; ot_pgcko_add
}
# FLOW-PGCAP-1 11-13 PG-TRACK-TRUTH (default on for the R-FLOW kit classes, OT_PG_TRACK_TRUTH=1): temporary GRT
# obstructions over the spacing-illegal tracks of every PG stripe, so GRT capacity = DRT-legal tracks (DRT-0255 class);
# grt_post.tcl removes them before 5_1_grt.odb is written.  Last, so every earlier hook sees the kit unchanged.
if {[info exists ::env(OT_PG_TRACK_TRUTH)] && $::env(OT_PG_TRACK_TRUTH) eq "1"} {
  source [file join [file dirname [file normalize [info script]]] pg_track_truth.tcl]; ot_pgtt_add
}
# FLOW-OBS-GCELL-1121 (DRT-0255 on a partly obstructed gcell, HEAD hd_host_e / hd_serdes sdr2c): GRT capacity 0 on every
# gcell a routing obstruction or block-master OBS (M2-M7) cuts across its tracks to fewer than 3 DRT-legal tracks (wide-metal
# spacing; PG wires and the PG-track-truth guards above count as blockers).  obs_gcell_cap.tcl, GRT-only region adjustment,
# no DB change, replayed by grt_pg_replay.tcl in fresh incremental-GRT sessions; OT_OBS_GCELL_CAP=0 off.
if {[file exists [file join $gp_dir obs_gcell_cap.tcl]]} { source [file join $gp_dir obs_gcell_cap.tcl]; ot_obsgc_add }
