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
proc pathsources {b} {
 set f [open /eco/endpoints]; set out {}
 foreach ep [split [string trim [read $f]] \n] {
  set t [[$b findInst [file dirname $ep]] findITerm [file tail $ep]]
  for {set j 0} {$j<32} {incr j} {
   set d [[$t getNet] getFirstOutput]
   if {$d eq "NULL"} {error "no driver $ep"}
   set i [$d getInst]
   set m [[$i getMaster] getName]
   if {[string match "DLL*" $m]} {dict set out $ep [list [$i getName] [[$d getMTerm] getName]]; break}
   if {![regexp {^(BUF|INV|HB)} $m]} {error "unexpected cell $m $ep"}
   foreach p [$i getITerms] {if {[$p getIoType] eq "INPUT" && ![$p isSpecial]} {set t $p;break}}
  }
 }
 close $f
 return $out
}
