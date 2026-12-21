proc report_logic {name} {
 set fp [open "$name.logic" w]
 foreach inst [$::b getInsts] {
  set nm [$inst getName]
  if {[string match FILLER_* $nm]} continue
  set pins {}
  foreach t [$inst getITerms] {
   set net [$t getNet]
   if {$net eq "NULL"} continue
   lappend pins "[[$t getMTerm] getName]=[$net getName]"
  }
  puts $fp [join [list $nm [[$inst getMaster] getName] {*}[lsort $pins]] "\t"]
 }
 close $fp
 puts "LOGIC $name"
}
