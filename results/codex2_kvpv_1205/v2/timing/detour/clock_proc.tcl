proc clock_signature {b out} {
 set f [open $out w]
 foreach n [$b getNets] {
  if {[$n getSigType] ne "CLOCK"} continue
  set lines {}
  foreach g [$n getGuides] {
   set bb [$g getBox]
   lappend lines [list [[$g getLayer] getName] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
  }
  foreach p [$n getITerms] {
   set i [$p getInst]
   lappend lines [list I [$i getName] [[$p getMTerm] getName] [$i getLocation] [[$i getMaster] getName]]
  }
  puts $f [list [$n getName] [lsort $lines]]
 }
 close $f
}
