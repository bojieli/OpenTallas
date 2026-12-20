# repair_gate.py restore (SIGN-QC-HEAD-R2, CLOSURE-DRC 12-19): restore the wire types a reroute froze.  The reroute re-encodes
# every clock-pattern net FIXED (ot_clk_fix_wire, so DRT cannot rip it) and writes the database without the in-session restore.
# Every net that is FIXED in the repaired db but ROUTED in the counted base (OT_TYPES: name<TAB>types, from repair_gate_types.tcl on the
# base) is re-encoded ROUTED with its opcode stream otherwise unchanged (same op list, only the newPath wire type), checked by point
# count.  A net FIXED in the base stays FIXED.  env: OT_IN, OT_OUT, OT_TYPES, OT_CLK_FREEZE_TCL (default /dp/clk_freeze.tcl).
# Prints OT_RESTORE restored N unchanged M failed K; OT_OUT is written only when K == 0.
source [expr {[info exists ::env(OT_CLK_FREEZE_TCL)] ? $::env(OT_CLK_FREEZE_TCL) : "/dp/clk_freeze.tcl"}]
read_db $::env(OT_IN)
set blk [ord::get_db_block]
set want [dict create]
set f [open $::env(OT_TYPES)]
while {[gets $f line] >= 0} { lassign [split $line "\t"] nm ty; dict set want $nm $ty }
close $f
set done 0; set same 0; set bad 0
foreach n [$blk getNets] {
  set nm [$n getName]
  if {![dict exists $want $nm]} continue
  if {[dict get $want $nm] ne {96}} continue
  set ty [ot_clk_wire_types $n]
  if {$ty ne {64}} { incr same; continue }
  set w [$n getWire]; set n0 [$w length]
  set ops {}
  foreach a [ot_clk_wire_ops $n] {
    if {[string match newPath* [lindex $a 0]]} { set j [lsearch -exact $a FIXED]; if {$j >= 0} { lset a $j ROUTED } }
    lappend ops $a
  }
  set nw [odb::dbWire_create $blk]
  set enc [odb::dbWireEncoder]; $enc begin $nw
  set props {}
  foreach a $ops { if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2] } else { $enc {*}$a } }
  $enc end
  foreach p $props { lassign $p j pr; $nw setProperty $j $pr }
  if {[$nw length] != $n0} { odb::dbWire_destroy $nw; incr bad; puts "OT_RESTORE FAIL $nm length"; continue }
  odb::dbWire_destroy $w; $nw attach $n
  if {[ot_clk_wire_types $n] ne {96}} { incr bad; puts "OT_RESTORE FAIL $nm types [ot_clk_wire_types $n]"; continue }
  incr done
}
puts "OT_RESTORE restored $done unchanged $same failed $bad"
if {$bad == 0} { write_db $::env(OT_OUT) }
