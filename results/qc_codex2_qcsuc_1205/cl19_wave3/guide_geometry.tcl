proc cl19_record_guide_geometry {} {
 set f [open /work/guide_geometry.tsv w];set b [ord::get_db_block];set u [$b getDbUnitsPerMicron]
 foreach nn {net196642 net196643 net196645 net332244 net443396 net450056} {
  set n [$b findNet $nn];if {$n eq "NULL"} continue
  set guides {}
  if {![catch {$n getGuides} gl]} {
   foreach g $gl {
    if {![catch {$g getBox} box] && ![catch {$box xMin} x]} {lappend guides [list $x [$box yMin] [$box xMax] [$box yMax]]}
   }
  }
  set pts {}
  foreach t [$n getITerms] {
   set q [$t getBBox]
   lappend pts [list [[$t getInst] getName] [[$t getMTerm] getName] [expr {([$q xMin]+[$q xMax])/(2.0*$u)}] [expr {([$q yMin]+[$q yMax])/(2.0*$u)}]]
  }
  puts $f [join [list $nn [llength $guides] $pts [lrange $guides 0 2]] "\t"]
 }
 close $f
}
cl19_record_guide_geometry
