read_db /work/ret.odb
set b [ord::get_db_block]
set seen {}
set out [open /work/xmacro.tsv w]
foreach ff [$b getInsts] {
 if {![regexp {^lkf_.*(q_data_in|row_in)} [$ff getName]]} continue
 set it [$ff findITerm D]
 if {$it eq "NULL"} continue
 while {$it ne "NULL"} {
  set ld [$it getInst]
  set nm "[$ld getName]/[[$it getMTerm] getName]"
  if {[dict exists $seen $nm]} break
  dict set seen $nm 1
  set net [$it getNet]
  set drv {}
  foreach term [$net getITerms] {if {[$term isOutputSignal]} {lappend drv [$term getInst]}}
  if {[llength $drv]!=1} break
  set src [lindex $drv 0]
  lassign [$ld getLocation] x y
  lassign [$src getLocation] u v
  foreach by {17280 388800 656640 941760} {
   if {min($v,$y)<$by && max($v,$y)>$by+216000 && max($x,$u)>73440 && min($x,$u)<289440} {
    puts $out "[string map {\\ {}} $nm]\t[$net getName]\t$u $v\t$x $y\t$by"
   }
  }
  if {![regexp {^(BUF|INV|HB)} [[$src getMaster] getName]]} break
  set it [$src findITerm A]
 }
}
close $out
