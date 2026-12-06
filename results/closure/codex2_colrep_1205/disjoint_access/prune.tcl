# After the 144 nm track move, the original M6 bridge collapses inside the
# remaining VIA56 upper enclosure and both VIA56 cuts coincide exactly.
proc prune_col3_bridge {} {
 set block [ord::get_db_block];set n [$block findNet net158294];set w [$n getWire]
 if {[ot_clk_wire_types $n] ne {96}} {error "unexpected COL3 net wire type"}
 set ops [ot_clk_wire_ops $n];set out {};set seen {}
 foreach {path point endpoint} $ops {
  if {[lindex $path 0] ne "newPath" || [string is integer -strict [lindex $path 1]] || [lindex $point 0] ne "addPoint"} {error "unsupported wire code on net158294"}
  set layer [[lindex $path 1] getName]
  if {$layer eq "M6" && $point eq {addPoint 467304 1090400} && $endpoint eq {addPoint 467448 1090400}} {lappend seen bridge;continue}
  if {$layer eq "M5" && $point eq {addPoint 467304 1090400} && [lindex $endpoint 0] eq "addTechVia" && [[lindex $endpoint 1] getName] eq "VIA56"} {lappend seen via;continue}
  lappend out $path $point $endpoint
 }
 if {[lsort $seen] ne {bridge via}} {error "missing original net158294 bridge/via $seen"}
 set nw [odb::dbWire_create $block];set enc [odb::dbWireEncoder];$enc begin $nw
 foreach op $out {
  if {[lindex $op 0] eq "newPath"} {lset op 2 ROUTED}
  $enc {*}$op
 }
 $enc end
 odb::dbWire_destroy $w;$nw attach $n
 if {[ot_clk_wire_ops $n] ne $out} {error "net158294 wire graph differs from precise 2-branch removal"}
 puts "PRUNED_COL3_BRIDGE"
}
