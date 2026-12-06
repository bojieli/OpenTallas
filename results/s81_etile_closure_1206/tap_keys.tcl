read_db /physical.odb
set blk [ord::get_db_block]
proc source_taps {net seen} {
  set key [$net getName]
  if {$key in $seen} {return {}}
  lappend seen $key
  set roots {}
  foreach term [$net getBTerms] {
    if {[regexp {^clk(_[ct][0-9]+)?$} [$term getName]]} {lappend roots [$term getName]}
  }
  if {[llength $roots]} {return [lsort -unique $roots]}
  foreach it [$net getITerms] {
    if {![$it isOutputSignal]} continue
    set inst [$it getInst]
    if {[[$inst getMaster] isBlock]} continue
    foreach pin [$inst getITerms] {
      if {[[$pin getMTerm] getIoType] ne "INPUT"} continue
      set upstream [$pin getNet]
      if {$upstream eq "NULL" || [$upstream getSigType] in {POWER GROUND}} continue
      lappend roots {*}[source_taps $upstream $seen]
    }
  }
  return [lsort -unique $roots]
}
set f [open /kit/core_taps.txt]
set o [open /out/tap_keys.tsv w]
puts $o "declared_tap\tinstance\tclock_pin\trouted_net\tphysical_source_tap"
set n 0
foreach row [split [read $f] "\n"] {
  if {$row eq "" || [string index $row 0] eq "#"} continue
  lassign $row tap inst pin
  set dbinst [$blk findInst $inst]
  if {$dbinst eq "NULL"} {error "Missing instance in tap row: $inst"}
  foreach it [$dbinst getITerms] {
    if {[[$it getMTerm] getSigType] ne "CLOCK"} continue
    set net [$it getNet]
    if {$net eq "NULL" || [$net getWire] eq "NULL"} {error "Unrouted clock pin on $inst"}
    set physical [source_taps $net {}]
    if {$physical ne [list $tap]} {error "$tap on $inst refers to physical sources $physical"}
    puts $o "$tap\t$inst\t[[$it getMTerm] getName]\t[$net getName]\t$physical"
    incr n
  }
}
close $f
close $o
if {$n != 12} {error "Expected 12 physical tap assignments, got $n"}
puts "ETILE_PHYSICAL_TAPS $n"
