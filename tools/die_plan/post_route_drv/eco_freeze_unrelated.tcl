# STAGE2-FREEZE 2026-12-17: hold every net the ECO does not have to change FIXED while the ECO route runs, then give it back.
#
# Root cause (EXTRACTED, hd_lep0N_w clock ECO, SIGN-QC-HEAD-R2 / HEAD-DRC-REPAIR): hold_eco_internal_route.tcl selected 7 nets, but
# detailed_route is not told to keep the other ~150,000: every non-FIXED net with guides takes part in track assignment, iteration 0
# and every DRC-mode rip-up (FlexDRWorker::canRipup refuses only FIXED nets).  The route changed 2,215 nets (61 DRC + 8 shorts added
# to a DRC-0 base).  The lock below makes the rip scope exact:
#   frozen   = every non-special net that has a wire and is neither selected (nets of the inserted cells, extra nets) nor stale
#   stale    = a net whose wire still names an iterm that is no longer on the net (a pin moved off it): it cannot keep its wire, it is
#              ripped and routed like a selected net
#   thaw     = after the route every frozen net gets its ORIGINAL wire-type bytes back; the raw opcode/data stream (crc32 per net) of
#              every unrelated net must be identical to the input, or the route fails (fail closed)
# LIMITS: a net is stale only when its wire has an ITERM op naming a pin that is no longer on the net; a pin moved off a net whose wire has
# no iterm op for it, and a pin moved ONTO an unselected net, are not detected (the old route did not touch such nets either); BTerm moves
# are not checked.  The input's pre-existing open pins (840 on hd_lep0N_w) forbid a plain pin-set comparison.
# Needs clk_freeze.tcl procs (ot_clk_wire_ops, ot_clk_wire_tokens, ot_clk_wire_types, ot_clk_encode_wire).
# Env: OT_HEI_FREEZE_UNRELATED=1 turns the lock on in hold_eco_internal_route.tcl (default off: behaviour unchanged);
#      OT_HEI_FZ_DIRTY=restore|release (default restore): a frozen net whose wire GlobalRouter::updateDirtyNets destroyed (it destroys
#      the wire of every dirty net, FIXED or not) gets its wire back byte-identically, or is released to the router (counted, capped by
#      OT_HEI_FZ_MAX_RELEASED, default 50).

# PURE (no database): names -> partition.  wired = names of non-special nets that have a wire; selected, stale = names; returns
# {selected <selected + stale> frozen <wired - selected - stale>}; a name is never in both, order is kept.
proc ot_fz_partition {wired selected stale} {
  set sel [dict create]
  foreach n [concat $selected $stale] { dict set sel $n 1 }
  set frozen {}
  foreach n $wired { if {![dict exists $sel $n]} { lappend frozen $n } }
  return [dict create selected [dict keys $sel] frozen $frozen]
}

# PURE: types = one wire-type name per path-start op, ops = decoded op list of ot_clk_wire_ops (every path-start carries FIXED).
# Returns ops with the k-th path-start's FIXED replaced by the k-th type; errors when the counts differ.
proc ot_fz_subst_types {ops types} {
  set out {}; set k 0
  foreach a $ops {
    if {[lindex $a 0] in {newPath newPathExt newPathShort newPathVirtualWire}} {
      if {$k >= [llength $types]} { error "OT_FZ FAIL: more path ops than recorded wire types" }
      set i [lsearch -exact -start 1 $a FIXED]
      if {$i < 0} { error "OT_FZ FAIL: path op without a FIXED type: $a" }
      lset a $i [lindex $types $k]
      incr k
    }
    lappend out $a
  }
  if {$k != [llength $types]} { error "OT_FZ FAIL: $k path ops but [llength $types] recorded wire types" }
  return $out
}

proc ot_fz_typename {bits} {
  switch -- $bits { 0 {return NONE} 32 {return COVER} 64 {return FIXED} 96 {return ROUTED} 128 {return NOSHIELD} default {error "OT_FZ FAIL: unknown wire type bits $bits"} }
}

# one pass over a net's wire: {raw types iterm_ids}; raw = "opcode:data" per op (type bits included), types = type names of the path-start ops
proc ot_fz_scan {net} {
  set w [$net getWire]
  set raw {}; set types {}; set its {}
  set n [$w length]
  for {set i 0} {$i < $n} {incr i} {
    set op [$w getOpcode $i]; set d [$w getData $i]
    lappend raw "$op:$d"
    set c [expr {$op & 0x1F}]
    # raw PATH / SHORT / JUNCTION / VWIRE (13) carry the wire type; raw 3 is the RULE op (same set as ot_clk_wire_types)
    if {$c in {0 1 2 13}} { lappend types [ot_fz_typename [expr {$op & 0xE0}]] }
    if {$c == 9} { lappend its $d }
  }
  return [list $raw $types $its]
}
proc ot_fz_crc {raw} { return [zlib crc32 [join $raw " "]] }

# freeze.  selected: dict name -> dbNet (rippable nets).  Returns the stale net names (the caller adds them to its selected set and
# rips them).  Fills ::fz_crc0 (raw crc of the input wire), ::fz_crcF (raw crc after the FIXED encode), ::fz_types, ::fz_ops, ::fz_tok.
proc ot_fz_freeze {selected} {
  set blk [ord::get_db_block]
  foreach a {fz_crc0 fz_crcF fz_types fz_ops fz_tok fz_nowire} { array unset ::$a }
  set stale {}; set nfixed 0; set nalready 0; set nwire 0
  foreach n [$blk getNets] {
    if {[$n isSpecial]} continue
    set nm [$n getName]
    if {[dict exists $selected $nm]} continue
    set w [$n getWire]
    if {$w eq "NULL" || $w eq ""} { set ::fz_nowire($nm) 1; continue }
    lassign [ot_fz_scan $n] raw types its
    set have [dict create]
    foreach it [$n getITerms] { dict set have [$it getId] 1 }
    set gone 0
    foreach id $its { if {![dict exists $have $id]} { set gone 1; break } }
    if {$gone} { lappend stale $nm; continue }
    incr nwire
    set ::fz_crc0($nm) [ot_fz_crc $raw]
    set ::fz_types($nm) $types
    set ::fz_ops($nm) [ot_clk_wire_ops $n]
    set ::fz_tok($nm) [ot_clk_wire_tokens $n]
    if {![llength $types] || [lsearch -exact -not $types FIXED] < 0} {
      incr nalready
      set ::fz_crcF($nm) $::fz_crc0($nm)
    } else {
      ot_clk_encode_wire $n $::fz_ops($nm) $::fz_tok($nm)
      incr nfixed
      set ::fz_crcF($nm) [ot_fz_crc [lindex [ot_fz_scan $n] 0]]
    }
  }
  puts "OT_FZ freeze: wired unrelated nets $nwire (re-encoded FIXED $nfixed, already FIXED $nalready), stale nets (pin moved off, ripped) [llength $stale], wireless unrelated nets [array size ::fz_nowire]"
  return $stale
}

# after global_route: frozen nets whose wire GRT destroyed or changed are restored (default) or released
proc ot_fz_after_grt {out} {
  set blk [ord::get_db_block]
  set policy [expr {[info exists ::env(OT_HEI_FZ_DIRTY)] ? $::env(OT_HEI_FZ_DIRTY) : "restore"}]
  set cap [expr {[info exists ::env(OT_HEI_FZ_MAX_RELEASED)] ? $::env(OT_HEI_FZ_MAX_RELEASED) : 50}]
  if {$policy ni {restore release}} { error "OT_FZ FAIL: OT_HEI_FZ_DIRTY=$policy (restore|release)" }
  set dirty {}
  foreach nm [array names ::fz_crcF] {
    set n [$blk findNet $nm]
    if {$n eq "NULL" || $n eq ""} { lappend dirty $nm; continue }
    set w [$n getWire]
    if {$w eq "NULL" || $w eq "" || [ot_fz_crc [lindex [ot_fz_scan $n] 0]] ne $::fz_crcF($nm)} { lappend dirty $nm }
  }
  set released {}
  foreach nm $dirty {
    if {$policy eq "restore"} {
      set n [$blk findNet $nm]
      if {$n eq "NULL" || $n eq ""} { error "OT_FZ FAIL: frozen net $nm vanished" }
      ot_clk_encode_wire $n $::fz_ops($nm) $::fz_tok($nm)
      if {[ot_fz_crc [lindex [ot_fz_scan $n] 0]] ne $::fz_crcF($nm)} { error "OT_FZ FAIL: restored wire of $nm differs from its frozen wire" }
    } else {
      lappend released $nm
      foreach a {fz_crc0 fz_crcF fz_types} { unset -nocomplain ::${a}($nm) }   ;# exact key: array unset would take a net name as a glob
    }
  }
  if {[llength $released] > $cap} { error "OT_FZ FAIL: [llength $released] frozen nets released to the router (cap $cap): [lrange $released 0 19]" }
  puts "OT_FZ after global_route: [llength $dirty] frozen nets were dirtied by GRT ($policy): [lrange $dirty 0 19]"
  set fh [open $out/fz_released.txt w]; foreach nm $released { puts $fh $nm }; close $fh
  array unset ::fz_ops; array unset ::fz_tok
  set fh [open $out/fz_state.tsv w]
  foreach nm [lsort [array names ::fz_crc0]] { puts $fh "$nm\t$::fz_crc0($nm)\t$::fz_crcF($nm)\t$::fz_types($nm)" }
  foreach nm [lsort [array names ::fz_nowire]] { puts $fh "$nm\tNOWIRE" }
  close $fh
}

# resume (detail route restarted from hei_grt.odb): the state of the first run
proc ot_fz_load_state {file} {
  foreach a {fz_crc0 fz_crcF fz_types fz_nowire} { array unset ::$a }
  set fh [open $file r]
  foreach ln [split [string trim [read $fh]] "\n"] {
    set f [split $ln "\t"]
    if {[lindex $f 1] eq "NOWIRE"} { set ::fz_nowire([lindex $f 0]) 1; continue }
    lassign $f nm c0 cF ty
    set ::fz_crc0($nm) $c0; set ::fz_crcF($nm) $cF; set ::fz_types($nm) $ty
  }
  close $fh
}

# after detailed_route: every frozen net must still carry its frozen wire; give back the original wire types; census.
proc ot_fz_thaw {} {
  set blk [ord::get_db_block]
  set moved {}; set thawed 0; set bad {}
  foreach nm [lsort [array names ::fz_crc0]] {
    set n [$blk findNet $nm]
    if {$n eq "NULL" || $n eq "" || [$n getWire] eq "NULL" || [$n getWire] eq ""} { lappend moved $nm; continue }
    lassign [ot_fz_scan $n] raw types its
    if {[ot_fz_crc $raw] ne $::fz_crcF($nm)} { lappend moved $nm; continue }
    set want $::fz_types($nm)
    if {[llength $want] && [lsearch -exact -not $want FIXED] >= 0} {
      set ops [ot_fz_subst_types [ot_clk_wire_ops $n] $want]
      set wt {}
      foreach t $want { lappend wt [dict get {NONE 0 COVER 32 FIXED 64 ROUTED 96 NOSHIELD 128} $t] }
      # same ASCII order as ot_clk_wire_types returns (an integer sort would fail every net that mixes NOSHIELD=128 with another type)
      ot_clk_encode_wire $n $ops [ot_clk_wire_tokens $n] [lsort -unique $wt]
      incr thawed
    }
    if {[ot_fz_crc [lindex [ot_fz_scan $n] 0]] ne $::fz_crc0($nm)} { lappend bad $nm }
  }
  set gained {}
  foreach nm [array names ::fz_nowire] {
    set n [$blk findNet $nm]
    if {$n ne "NULL" && $n ne "" && [$n getWire] ne "NULL" && [$n getWire] ne ""} { lappend gained $nm }
  }
  if {[llength $moved]} { error "OT_FZ FAIL: [llength $moved] frozen nets were changed or lost by detailed_route: [lrange $moved 0 19]" }
  if {[llength $bad]} { error "OT_FZ FAIL: [llength $bad] thawed nets do not carry their input wire byte for byte: [lrange $bad 0 19]" }
  if {[llength $gained]} { error "OT_FZ FAIL: [llength $gained] unrelated wireless nets gained a wire: [lrange $gained 0 19]" }
  puts "OT_FZ thaw OK: [array size ::fz_crc0] unrelated nets carry their input wire byte for byte (wire types given back on $thawed), [array size ::fz_nowire] unrelated wireless nets still wireless"
}
