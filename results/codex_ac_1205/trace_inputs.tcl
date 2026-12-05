read_db /work/$::env(DB).odb
set block [ord::get_db_block]
array set memo {}
proc original_net {net} {
 global memo
 if {$net eq "NULL"} {return "-"}
 set name [$net getName]
 if {![string match ac_* $name]} {return $name}
 if {[info exists memo($name)]} {return $memo($name)}
 set drv {}
 foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend drv [$t getInst]}}
 if {[llength $drv]!=1} {error "ambiguous driver on $name"}
 set cell [lindex $drv 0]
 if {![string match ac_* [$cell getName]]} {error "unexpected driver [$cell getName] on $name"}
 set master [[$cell getMaster] getName]
 switch -glob -- $master {
  DFFLQx4_* - DLLx2_* {set in D}
  BUFx* - HB4xp67_* {set in A}
  default {error "unchecked master $master on $name"}
 }
 set src [[$cell findITerm $in] getNet]
 set memo($name) [original_net $src]
 return $memo($name)
}
set f [open /work/trace-$::env(DB).tsv w]
foreach i [$block getInsts] {
 if {[string match ac_* [$i getName]]} continue
 foreach t [$i getITerms] {
  if {[$t getSigType] in {POWER GROUND}} continue
  puts $f "[ $i getName]/[[$t getMTerm] getName]\t[original_net [$t getNet]]"
 }
}
foreach t [$block getBTerms] {puts $f "PORT/[$t getName]\t[original_net [$t getNet]]"}
close $f
