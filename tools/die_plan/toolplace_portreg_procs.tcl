# TOOLPLACE-PORTREG-1129 (FABLE-RC-S81 / COORD 11-29: with OT_TOOLPLACE the unseat released the ft / bout / cland pin registers, S81 t12
# opposite-face pins 32 -> 155, TT setup at GRT -121 ps on port paths).  A pin register = a flop whose D or Q/QN net carries a block port,
# directly or through at most `depth` buffer-like cells (one signal input, one signal output: BUF / INV / hold and delay cells).
# -> the port's dbBTerm, or "" when the instance is not a pin register.
proc ff_tp_buflike {j} {
  set ni 0; set no 0; set out ""
  foreach jt [$j getITerms] {
    if {[[$jt getMTerm] getSigType] ne "SIGNAL"} continue
    if {[$jt isOutputSignal]} { incr no; set out $jt } elseif {[$jt isInputSignal]} { incr ni }
  }
  return [expr {$ni == 1 && $no == 1 ? $out : ""}]
}
proc ff_tp_net_port {net from depth} {
  set bts [$net getBTerms]
  if {[llength $bts]} { return [lindex $bts 0] }
  if {$depth <= 0 || [llength [$net getITerms]] > 16} { return "" }
  foreach it [$net getITerms] {
    set j [$it getInst]
    if {$j eq $from} continue
    set o [ff_tp_buflike $j]
    if {$o eq ""} continue
    if {$o eq $it} {                                     # j drives this net: walk back to its input
      foreach jt [$j getITerms] {
        if {[$jt isInputSignal] && [[$jt getMTerm] getSigType] eq "SIGNAL"} { set n2 [$jt getNet] }
      }
    } else {
      set n2 [$o getNet]
    }
    if {![info exists n2] || $n2 eq "NULL" || $n2 eq "" || $n2 eq $net} { unset -nocomplain n2; continue }
    set b [ff_tp_net_port $n2 $j [expr {$depth - 1}]]
    unset n2
    if {$b ne ""} { return $b }
  }
  return ""
}
proc ff_tp_port_of {i {depth 3}} {
  foreach it [$i getITerms] {
    if {[lsearch -exact {D Q QN} [[$it getMTerm] getName]] < 0} continue
    set net [$it getNet]
    if {$net eq "NULL" || $net eq ""} continue
    set b [ff_tp_net_port $net $i $depth]
    if {$b ne ""} { return $b }
  }
  return ""
}
