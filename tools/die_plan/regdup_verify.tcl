# regdup_verify.tcl (TOOL-REGDUP): structural merge check of a regdup ODB (every clone = original master + same non-clock inputs)
read_db $::env(RD_ODB)
set blk [ord::get_db_block]
set bad 0; set n 0
foreach c [$blk getInsts] {
  set cn [$c getName]
  if {![regexp {^(.*)__rd[0-9]+$} $cn -> on]} continue
  set o [$blk findInst $on]
  if {$o eq "NULL"} { puts "RDV MISSING original $on"; incr bad; continue }
  incr n
  if {[[$c getMaster] getName] ne [[$o getMaster] getName]} { puts "RDV MASTER $cn"; incr bad }
  foreach it [$o getITerms] {
    if {![$it isInputSignal] || [$it isClocked]} continue
    set ci [$c findITerm [[$it getMTerm] getName]]
    set a [$it getNet]; set b [$ci getNet]
    set an [expr {$a eq "NULL" ? "" : [$a getName]}]; set bn [expr {$b eq "NULL" ? "" : [$b getName]}]
    if {$an ne $bn && ![string match "*__rd*" $bn]} { puts "RDV INPUT $cn [[$it getMTerm] getName] $an != $bn"; incr bad }
  }
}
puts "RDV clones $n mismatches $bad"
exit 0
