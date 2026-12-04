read_db /w/3_place.odb
set blk [ord::get_db_block]
set D [expr {double([$blk getDbUnitsPerMicron])}]
set o [open /w/inst.tsv w]
foreach i [$blk getInsts] { set b [$i getBBox]; puts $o "[$i getName]\t[[$i getMaster] getName]\t[format %.2f [expr {([$b xMin]+[$b xMax])/2/$D}]]\t[format %.2f [expr {([$b yMin]+[$b yMax])/2/$D}]]" }
close $o
set o [open /w/net.tsv w]
foreach n [$blk getNets] {
  if {[$n getSigType] ne "SIGNAL"} continue
  set d {}; set l {}
  foreach t [$n getITerms] { set s "[[$t getInst] getName] [[$t getMTerm] getName]"; if {[$t isOutputSignal]} { lappend d $s } else { lappend l $s } }
  foreach t [$n getBTerms] { if {[$t getIoType] eq "INPUT"} { lappend d "PIN [$t getName]" } else { lappend l "PIN [$t getName]" } }
  if {[llength $l] > 3000} continue
  puts $o "[join $d {,}]\t[join $l {,}]"
}
close $o
set o [open /w/bterm.tsv w]
foreach t [$blk getBTerms] { set bb [$t getBBox]; puts $o "[$t getName]\t[expr {[$bb xMin]/$D}]\t[expr {[$bb yMin]/$D}]" }
close $o
puts DUMPDONE
exit
