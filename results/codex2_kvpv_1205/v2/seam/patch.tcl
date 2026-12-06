read_db /seed/4_cts.odb
set b [ord::get_db_block];set f [open /out/delta.tsv];set n 0
while {[gets $f l]>=0} {
  lassign [split $l "\t"] nm layer old new y
  set p [$b findBTerm $nm]; set pins [$p getBPins]
  if {[llength $pins] != 1} {error "$nm multiple BPins"}
  set pin [lindex $pins 0];set boxes [$pin getBoxes];if {[llength $boxes]!=1} {error "$nm box count"}
  set box [lindex $boxes 0];if {[$box xMin]+[$box xMax] != 2*$old || [$box yMin]+[$box yMax]!=2*$y || [[$box getTechLayer] getName] ne $layer} {error "$nm seed mismatch"}
  set size [list [expr {([$box xMax]-[$box xMin])/1000.0}] [expr {([$box yMax]-[$box yMin])/1000.0}]]
  odb::dbBPin_destroy $pin
  place_pin -pin_name $nm -layer $layer -location [list [expr {$new/1000.0}] [expr {$y/1000.0}]] -pin_size $size
  incr n
}
puts "V2_PHYSICAL_ADJUST $n"
