read_db /work/$::env(DB).odb
set block [ord::get_db_block]
set n 0
set h [dict create]
foreach inst [$block getInsts] {
 if {![string match padhb_* [$inst getName]]} continue
 incr n
 set out [$inst findITerm Y]
 if {$out eq "NULL"} {foreach t [$inst getITerms] {if {[$t getIoType] eq "OUTPUT"} {set out $t}}}
 foreach t [[$out getNet] getITerms] {
  if {[$t getIoType] ne "INPUT" || [string match padhb_* [[$t getInst] getName]]} continue
  set i $inst
  set depth 0
  while {[string match padhb_* [$i getName]]} {
   incr depth
   set next ""
   foreach s [$i getITerms] {if {[$s getIoType] eq "INPUT"} {foreach u [[$s getNet] getITerms] {if {[$u getIoType] eq "OUTPUT"} {set next [$u getInst]}}}}
   if {$next eq ""} break
   set i $next
  }
  puts "CHAIN $depth [[$t getInst] getName] [[$t getMTerm] getName]"
  dict incr h $depth
 }
}
puts "TOTAL [llength [$block getInsts]] ADDED $n DEPTH $h"
