# ECO-GUARD 2026-12-06: guarded detailed_route for the ECO scripts that call the router directly (capskew_eco_route.tcl,
# fwd_reconnect_eco.tcl, hold_eco_internal_route.tcl, serdes_arm/route.tcl).  Self-contained (needs no clk_freeze.tcl): those
# scripts run from a read-only tool directory in a bare openroad session.  The ORFS detail_route.tcl stage has the same two
# guards through eco_drt_pre.tcl (ot_drt_fixed_end_iter, ECO-SHORT 12-05) and clk_freeze_check.sh.
#
#   ot_eco_detailed_route ARGS == detailed_route ARGS, except
#   (1) -droute_end_iter is capped at 22 (OT_ECO_DRT_MAX_ITER overrides, 0 = no cap, diagnosis only): DRT 6cb3f2b704 re-routes
#       every net near a marker from iteration 23 on (RipUpMode::NEARDRC; FlexDRWorker::initRipUpNetsFromMarkers has no isFixed
#       test) and io::Writer::updateDbConn never writes a FIXED net back, so late iterations change the router's copy of a frozen
#       clock net, not the database: its violation count then describes a layout nobody holds (ECO2 c72dabec9742: 6 real
#       clock/data M2 shorts under a recorded DRC 0).  An ECO routes a few nets; iterations 0..22 are enough, and what remains
#       is the database's own marker count.
#   (2) every FIXED-wired net's whole wire (opcode + data stream) is taken before the router and compared after: any change,
#       or a vanished wire, is an error (fail closed).  The same fixed-wire guard the ORFS stage has through clk_freeze.tcl.
#   (3) S81-LEAF-OVF F5: a block routed with the die pad keepout (block property OT_PAD_KEEPOUT_ROUTE, pad_keepout.tcl) gets the
#       keepout again around this detailed_route and loses it before the caller writes its database (ot_pad_eco_begin / _end); any
#       other block: no-op.  pad_keepout.tcl from OT_PAD_KEEPOUT_TCL, else the kit's /work copy, else beside this file or one up.
foreach c [list [expr {[info exists ::env(OT_PAD_KEEPOUT_TCL)] ? $::env(OT_PAD_KEEPOUT_TCL) : ""}] /work/pad_keepout.tcl \
               [file join [file dirname [info script]] pad_keepout.tcl] [file join [file dirname [info script]] .. pad_keepout.tcl]] {
  if {$c ne "" && [file exists $c]} { unset -nocomplain ::ot_pad_keepout_version; source $c
    if {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2} break }   ;# review-177 M1: an older copy -> next candidate
}
proc ot_edg_pad {step} {
  if {[ot_pad_eco_file_ok]} { return [ot_pad_eco_$step eco_drt] }
  return [ot_pad_eco_nofile $step eco_drt]
}
# review-177 M1: a pad_keepout.tcl counts only at ::ot_pad_keepout_version >= 2 (its ot_pad_eco_end drops tagged leftovers); an older copy
# (a kit's /work copy from #168: begin / end without the drop) is treated like a missing file, so the fallback below decides.
proc ot_pad_eco_file_ok {} {
  expr {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2 && [llength [info procs ot_pad_eco_begin]] && [llength [info procs ot_pad_eco_end]]}
}
# S81-LEAF-OVF N3 (same proc in hold_eco.tcl, eco2_session.tcl, eco_reroute.tcl): no pad_keepout.tcl reachable.  FAIL CLOSED: a block
# that wants the keepout (OT_PAD_KEEPOUT_ROUTE) or already holds tagged keepouts (a resume from hei_grt.odb) is refused at begin, before
# anything is routed or written.  OT_PAD_ECO=0 re-routes without it and removes the tagged leftovers by property (pure OpenDB), so no
# output carries them; at end any tagged leftover is removed the same way.  A block with neither: nothing happens.
proc ot_pad_eco_nofile {step tag} {
  if {[info commands odb::dbIntProperty_find] eq ""} { return 0 }
  set b [ord::get_db_block]
  set tagged {}
  foreach o [$b getObstructions] { if {[odb::dbIntProperty_find $o OT_PAD_KEEPOUT] ne "NULL"} { lappend tagged $o } }
  set off [expr {[info exists ::env(OT_PAD_ECO)] && $::env(OT_PAD_ECO) ne "" && !$::env(OT_PAD_ECO)}]
  if {$step eq "begin" && !$off && ([llength $tagged] || [odb::dbIntProperty_find $b OT_PAD_KEEPOUT_ROUTE] ne "NULL")} {
    error "OT_PAD_ECO REFUSED ($tag): the block wants the die pad keepout (OT_PAD_KEEPOUT_ROUTE, [llength $tagged] tagged obstructions) but no pad_keepout.tcl is reachable: nothing routed or written (OT_PAD_ECO=0 re-routes without it)"
  }
  foreach o $tagged { odb::dbObstruction_destroy $o }
  if {[llength $tagged]} { puts "OT_PAD_ECO $tag: [llength $tagged] tagged pad keepouts removed (no pad_keepout.tcl)" }
  return [llength $tagged]
}
proc ot_edg_wire_ops {w} {
  set l {}
  set n [$w length]
  for {set i 0} {$i < $n} {incr i} { lappend l [$w getOpcode $i] [$w getData $i] }
  return $l
}
proc ot_edg_fixed_snapshot {} {
  set snap [dict create]
  set dec [odb::dbWireDecoder]
  foreach net [[ord::get_db_block] getNets] {
    if {[$net isSpecial]} continue
    set w [$net getWire]
    if {$w eq "NULL" || $w eq ""} continue
    $dec begin $w
    $dec next
    if {[$dec getWireType] ne "FIXED"} continue
    dict set snap [$net getName] [ot_edg_wire_ops $w]
  }
  return $snap
}
proc ot_eco_detailed_route {args} {
  set want 64
  set i [lsearch -exact $args -droute_end_iter]
  if {$i >= 0} {
    set want [lindex $args [expr {$i + 1}]]
    set args [lreplace $args $i [expr {$i + 1}]]
  }
  set cap 22
  if {[info exists ::env(OT_ECO_DRT_MAX_ITER)] && $::env(OT_ECO_DRT_MAX_ITER) ne ""} { set cap $::env(OT_ECO_DRT_MAX_ITER) }
  set end $want
  if {$cap == 0} {
    puts "OT_ECO_DRT cap OFF (OT_ECO_DRT_MAX_ITER=0): diagnosis only, the router's late iterations are not a record of the database"
  } elseif {$end > $cap} {
    puts "OT_ECO_DRT cap: detailed_route ends at iteration $cap (asked $want)"
    set end $cap
  }
  set snap [ot_edg_fixed_snapshot]
  puts "OT_ECO_DRT guard: [dict size $snap] FIXED-wired nets snapshotted, droute_end_iter $end"
  if {[dict size $snap] == 0 && [info exists ::env(OT_HEI_FREEZE_UNRELATED)] && $::env(OT_HEI_FREEZE_UNRELATED) eq "1" && ![info exists ::env(OT_ECO_DRT_ALLOW_EMPTY_FREEZE)]} {
    set routed 0
    foreach net [[ord::get_db_block] getNets] {
      if {[$net isSpecial]} continue
      set w [$net getWire]
      if {$w ne "NULL" && $w ne ""} { incr routed }
    }
    if {$routed > 0} {
      error "OT_ECO_DRT FAIL: the freeze is on (OT_HEI_FREEZE_UNRELATED=1) but 0 FIXED-wired nets exist on a routed database ($routed nets with wire): the route would re-route the whole block; stop (set OT_ECO_DRT_ALLOW_EMPTY_FREEZE=1 only to diagnose)"
    }
  }
  ot_edg_pad begin
  uplevel 1 [list detailed_route -droute_end_iter $end {*}$args]
  ot_edg_pad end
  set bad {}
  set block [ord::get_db_block]
  dict for {nm ops} $snap {
    set n [$block findNet $nm]
    if {$n eq "NULL" || $n eq "" || [$n getWire] eq "NULL" || [$n getWire] eq "" || [ot_edg_wire_ops [$n getWire]] ne $ops} { lappend bad $nm }
  }
  if {[llength $bad]} {
    error "OT_ECO_DRT FAIL: [llength $bad] FIXED-wired nets changed in detailed_route: [lrange $bad 0 19]"
  }
  puts "OT_ECO_DRT guard OK: [dict size $snap] FIXED-wired nets carry their pre-route wire"
}
