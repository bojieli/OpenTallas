# Read-only validation of proposed reset copies against the exact placed checkpoint.
# Source and single-load chain restrictions match relay_split and the reset-tree guard.
read_db $::env(OT_RESET_COPY_ODB)
set ::env(OT_GEOM_OUT) $::env(OT_RESET_COPY_GEOM)
source [file join [file dirname [info script]] .. autopilot geom_dump.tcl]
unset -nocomplain ::env(OT_RST_TREE)
source [file join [file dirname [info script]] rst_tree.tcl]

proc reset_copy_check {block name out} {
  set src [$block findInst $name]
  if {$src eq "NULL" || ![::ot_rst_tree::is_dff $src]} { return "missing DFF" }
  if {[regexp -nocase {sync|__rs[0-9]} $name]} { return "synchroniser or derived copy" }
  set why [::ot_rst_tree::guard $src]
  if {$why ne ""} { return $why }
  set nets [dict create]
  set outputs {}
  foreach it [$src getITerms] {
    set mt [$it getMTerm]
    if {[$mt getSigType] in {POWER GROUND}} { continue }
    set n [$it getNet]
    if {$n eq "NULL" || $n eq ""} { return "unconnected signal pin" }
    if {[$it isOutputSignal]} {
      lappend outputs $n
    } else {
      dict set nets [$mt getName] [$n getName]
    }
  }
  if {[llength $outputs] != 1 || ![dict exists $nets D] ||
      [dict exists $nets CLK] == [dict exists $nets CLKN]} {
    return "unsupported DFF signature"
  }
  set n [lindex $outputs 0]
  set parity 0
  set chain {}
  for {set depth 0} {$depth <= 4} {incr depth} {
    if {[llength [$n getBTerms]]} { return "reset chain reaches a top-level pin" }
    set loads {}
    set drivers 0
    foreach it [$n getITerms] {
      if {[$it isOutputSignal]} { incr drivers } else { lappend loads $it }
    }
    if {$drivers != 1} { return "reset chain lacks a unique driver" }
    if {[llength $loads] != 1 || $depth == 4} { break }
    set buffer [[lindex $loads 0] getInst]
    set master [::ot_rst_tree::mname $buffer]
    if {![regexp {^(BUF|INV|HB)} $master]} { break }
    if {[$buffer isFixed] || [::ot_rst_tree::dnt_inst $buffer] ||
        [::ot_rst_tree::dnt_net $n]} { return "fixed reset buffer or net" }
    set bpins {}
    foreach it [$buffer getITerms] {
      if {[[$it getMTerm] getSigType] in {POWER GROUND}} { continue }
      set bn [$it getNet]
      if {$bn eq "NULL" || $bn eq ""} { return "unconnected reset buffer pin" }
      if {[$it isOutputSignal]} { set next $bn } elseif {$bn ne $n} { return "compound reset buffer" }
      lappend bpins $it
    }
    if {[llength $bpins] != 2 || ![info exists next] || $next eq $n} {
      return "ambiguous reset buffer"
    }
    set n $next
    unset next
    set parity [expr {$parity ^ [string match INV* $master]}]
    lappend chain $master
  }
  if {[::ot_rst_tree::dnt_net $n]} { return "dont_touch reset leaf net" }
  foreach it $loads {
    set inst [$it getInst]
    set mt [$it getMTerm]
    set pin [$mt getName]
    if {$pin ni {RESETN SETN} || ![::ot_rst_tree::is_dff $inst] || $inst eq $src} {
      return "has a non-reset or feedback sink"
    }
  }
  lassign [::ot_rst_tree::back_through [$src findITerm D]] kind upstream
  if {$kind ne "dff" || $upstream eq "" || $upstream eq $src} {
    return "unsupported data source"
  }
  set dbu [$block getDbUnitsPerMicron]
  lassign [::ot_rst_tree::ctr $upstream] x y
  puts $out "A\t$name\t[::ot_rst_tree::mname $src]\t$parity\t[join $chain ,]\t[expr {$x/double($dbu)}]\t[expr {$y/double($dbu)}]"
  dict for {pin net} $nets { puts $out "I\t$name\t$pin\t$net" }
  foreach it $loads {
    puts $out "L\t$name\t[[$it getInst] getName]\t[[$it getMTerm] getName]"
  }
  return ""
}

set readback [open $::env(OT_RESET_COPY_READBACK) w]
puts $readback "B\t[[ord::get_db_block] getName]"
set names [open $::env(OT_RESET_COPY_NAMES) r]
while {[gets $names name] >= 0} {
  set why [reset_copy_check [ord::get_db_block] $name $readback]
  if {$why ne ""} { puts $readback "R\t$name\t$why" }
}
close $names
close $readback
