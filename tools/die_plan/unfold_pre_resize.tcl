# S81-SERDES-R3 12-03 PRE_RESIZE: unfold stranded buffer chains kept by timing-driven global placement
# (GPL_KEEP_OVERFLOW: repair buffers inserted mid-placement stay behind when their sink moves).  A single-sink
# BUF/HB chain whose routed length exceeds the endpoint distance by > OT_UNFOLD_EXCESS_UM (300) is removed;
# the place repair_design that follows rebuffers the short net.  Zero cycles, no logic change.
if {[file exists [file join [file dirname [file normalize [info script]]] gp_noconverge_gate.tcl]]} {
  source [file join [file dirname [file normalize [info script]]] gp_noconverge_gate.tcl]
}
namespace eval ot_unfold {
  proc isbuf {i} { return [regexp {^(BUF|HB)} [[$i getMaster] getName]] }
  proc xy {i} { set b [$i getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2000.0}] [expr {([$b yMin]+[$b yMax])/2000.0}]] }
  proc man {a c} { return [expr {abs([lindex $a 0]-[lindex $c 0])+abs([lindex $a 1]-[lindex $c 1])}] }
  proc terms {i dir} { set o {}; foreach t [$i getITerms] { if {[$t getSigType] ni {POWER GROUND} && [$t getIoType] eq $dir} { lappend o $t } }; return $o }
  proc sinks {n} { set o {}; foreach t [$n getITerms] { if {[$t getIoType] eq "INPUT"} { lappend o $t } }; return $o }
  proc drv {n} { foreach t [$n getITerms] { if {[$t getIoType] eq "OUTPUT"} { return [$t getInst] } }; return NULL }
  proc run {lim} {
    set doomed {}; set chains 0
    foreach i [[ord::get_db_block] getInsts] {
      if {![isbuf $i]} continue
      set in [terms $i INPUT]
      if {[llength $in] != 1} continue
      set n [[lindex $in 0] getNet]
      if {$n eq "NULL"} continue
      set p [drv $n]
      if {$p eq "NULL"} continue
      if {[isbuf $p] && [llength [sinks $n]] == 1} continue
      set chain [list $i]; set cur $i; set end NULL
      while {1} {
        set o [[lindex [terms $cur OUTPUT] 0] getNet]
        if {$o eq "NULL" || [llength [$o getBTerms]]} break
        set s [sinks $o]
        if {[llength $s] != 1} break
        set next [[lindex $s 0] getInst]
        if {![isbuf $next]} { set end $next; break }
        lappend chain $next; set cur $next
      }
      if {$end eq "NULL" || [llength $chain] < 3} continue
      set prev [xy $p]; set L 0.0
      foreach c [concat $chain [list $end]] { set q [xy $c]; set L [expr {$L + [man $prev $q]}]; set prev $q }
      set D [man [xy $p] [xy $end]]
      if {$L - $D <= $lim} continue
      set fixed 0
      foreach c $chain { if {[$c isDoNotTouch] || [$c isFixed]} { set fixed 1 } }
      if {$fixed} { puts "OT_UNFOLD skip (fixed/dont-touch) [$p getName] -> [$end getName]"; continue }
      puts [format "OT_UNFOLD chain %s -> %s buffers %d length %.0f direct %.0f um" [$p getName] [$end getName] [llength $chain] $L $D]
      incr chains
      foreach c $chain { lappend doomed [$c getName] }
    }
    if {[llength $doomed]} {
      set before [llength [[ord::get_db_block] getInsts]]
      set objs {}
      foreach name $doomed { lappend objs [sta::get_instance_error "instance" $name] }
      remove_buffers {*}$objs
      puts "OT_UNFOLD removed [expr {$before - [llength [[ord::get_db_block] getInsts]]}] of [llength $doomed] buffers"
    }
    puts "OT_UNFOLD chains $chains limit_um $lim"
  }
}
set ot_unfold_lim 300
if {[info exists ::env(OT_UNFOLD_EXCESS_UM)]} { set ot_unfold_lim $::env(OT_UNFOLD_EXCESS_UM) }
ot_unfold::run $ot_unfold_lim
