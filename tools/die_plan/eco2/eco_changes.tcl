# TOOL-ECO 2026-11-29: ECO change list for LEC guidance (TOOL-LECGUIDE) and for the incremental route.
# ot_eco_snapshot -> dict {inst {name {master x y orient}} net {name sig}}; ot_eco_changes ref -> change dict;
# ot_eco_write_changes file changes: one JSON object per line, schema opentallas.eco_change.v1:
#   {"kind":"resize","inst":I,"from":M0,"to":M1}            same function, other drive (LEC: same key point)
#   {"kind":"vt_swap","inst":I,"from":M0,"to":M1}           same cell, other VT, same place (no net dirtied)
#   {"kind":"insert_buffer","inst":I,"master":M,"in_net":N,"out_net":N2}   buffer / hold cell (LEC: transparent)
#   {"kind":"remove_buffer","inst":I,"master":M}
#   {"kind":"move","inst":I}                                legalisation only
#   {"kind":"net_dirty","net":N}                            net whose connectivity or pins changed (route these)
# Only buffers, inverters-in-pairs are never created by these moves: sizing / VT swap / buffering / hold cells; any other
# inserted master is reported as kind "insert_other" and makes ot_eco_lec_safe return 0 (the caller stops).
proc ot_eco_net_sig {n} {
  set l {}
  foreach t [$n getITerms] { lappend l "[[$t getInst] getName]/[[$t getMTerm] getName]" }
  foreach t [$n getBTerms] { lappend l "port:[$t getName]" }
  return [lsort $l]
}
proc ot_eco_snapshot {} {
  set b [ord::get_db_block]
  set ik [dict create]; set nk [dict create]
  foreach i [$b getInsts] {
    lassign [$i getLocation] x y
    dict set ik [$i getName] [list [[$i getMaster] getName] $x $y [$i getOrient]]
  }
  foreach n [$b getNets] {
    if {[$n getSigType] in {POWER GROUND}} continue
    dict set nk [$n getName] [ot_eco_net_sig $n]
  }
  return [dict create inst $ik net $nk]
}
proc ot_eco_is_buffer_master {m} {
  # ASAP7 buffers and hold cells (BUFx*, HB1xp67..HB4xp67) and their VT variants
  return [regexp {^(BUFx|HB[0-9]x)} $m]
}
# VT swap: the same cell in another threshold flavour (ASAP7 _R / _L / _SL share footprint and pin geometry), so the
# routed wires stay valid: no net is dirtied by it
proc ot_eco_vt_swap {from to} {
  set a [regsub {_ASAP7_75t_(R|L|SL)$} $from {}]; set b [regsub {_ASAP7_75t_(R|L|SL)$} $to {}]
  return [expr {$from ne $to && $a eq $b && $a ne $from && $b ne $to}]
}
proc ot_eco_changes {ref} {
  set b [ord::get_db_block]
  set ri [dict get $ref inst]; set rn [dict get $ref net]
  set out {}; set dirty [dict create]; set seen [dict create]
  foreach i [$b getInsts] {
    set k [$i getName]; dict set seen $k 1
    set m [[$i getMaster] getName]
    lassign [$i getLocation] x y
    set cur [list $m $x $y [$i getOrient]]
    if {![dict exists $ri $k]} {
      set inn ""; set outn ""
      foreach t [$i getITerms] {
        set n [$t getNet]
        if {$n eq "NULL" || $n eq ""} continue
        if {[$n getSigType] in {POWER GROUND}} continue
        dict set dirty [$n getName] 1
        if {[$t isInputSignal]} { set inn [$n getName] } elseif {[$t isOutputSignal]} { set outn [$n getName] }
      }
      set kind [expr {[ot_eco_is_buffer_master $m] ? "insert_buffer" : "insert_other"}]
      lappend out [dict create kind $kind inst $k master $m in_net $inn out_net $outn]
      continue
    }
    set old [dict get $ri $k]
    if {$old eq $cur} continue
    if {[lindex $old 0] ne $m && [lrange $old 1 end] eq [lrange $cur 1 end] && [ot_eco_vt_swap [lindex $old 0] $m]} {
      lappend out [dict create kind vt_swap inst $k from [lindex $old 0] to $m]
      continue
    }
    if {[lindex $old 0] ne $m} {
      lappend out [dict create kind resize inst $k from [lindex $old 0] to $m]
    } else {
      lappend out [dict create kind move inst $k]
    }
    foreach t [$i getITerms] {
      set n [$t getNet]
      if {$n ne "NULL" && $n ne "" && [$n getSigType] ni {POWER GROUND}} { dict set dirty [$n getName] 1 }
    }
  }
  dict for {k v} $ri {
    if {![dict exists $seen $k]} {
      set kind [expr {[ot_eco_is_buffer_master [lindex $v 0]] ? "remove_buffer" : "remove_other"}]
      lappend out [dict create kind $kind inst $k master [lindex $v 0]]
    }
  }
  foreach n [$b getNets] {
    if {[$n getSigType] in {POWER GROUND}} continue
    set k [$n getName]
    if {![dict exists $rn $k] || [dict get $rn $k] ne [ot_eco_net_sig $n]} { dict set dirty $k 1 }
  }
  foreach k [lsort [dict keys $dirty]] { lappend out [dict create kind net_dirty net $k] }
  return $out
}
proc ot_eco_json_str {s} {
  return "\"[string map {\\ \\\\ \" \\\" \n \\n \t \\t} $s]\""
}
proc ot_eco_write_changes {f changes {meta {}}} {
  set fh [open $f w]
  if {[dict size $meta]} {
    set parts [list "\"schema\":\"opentallas.eco_change.v1\"" "\"kind\":\"header\""]
    dict for {k v} $meta { lappend parts "[ot_eco_json_str $k]:[ot_eco_json_str $v]" }
    puts $fh "{[join $parts ,]}"
  }
  foreach c $changes {
    set parts {}
    dict for {k v} $c { lappend parts "[ot_eco_json_str $k]:[ot_eco_json_str $v]" }
    puts $fh "{[join $parts ,]}"
  }
  close $fh
}
# counts by kind; ot_eco_lec_safe: 1 when every change is a resize / buffer insert or removal / move / dirty net
proc ot_eco_count {changes} {
  set c [dict create]
  foreach x $changes { dict incr c [dict get $x kind] }
  return $c
}
proc ot_eco_lec_safe {changes} {
  foreach x $changes { if {[dict get $x kind] in {insert_other remove_other}} { return 0 } }
  return 1
}
proc ot_eco_dirty_nets {changes} {
  set l {}
  foreach x $changes { if {[dict get $x kind] eq "net_dirty"} { lappend l [dict get $x net] } }
  return $l
}
