proc cl19_refresh_guides {} {
 set b [ord::get_db_block];set count 0
 foreach {name pin nn} {
  place196643 Y net196642 place196643 A net196643 place196644 Y net196643
  place196645 A net196645 wire332246 Y net332244 wire443398 Y net443396 wire450058 Y net450056
 } {
  set i [$b findInst $name];set net [$b findNet $nn];set t [$i findITerm $pin]
  if {$net eq "NULL" || $t eq "NULL" || [$t getNet] ne $net || [$net isSpecial]} {error "missing-guide mapping changed: $name/$pin on $nn"}
  $t disconnect;$t connect $net
  if {[$t getNet] ne $net} {error "failed to restore $name/$pin"}
  incr count
 }
 puts "CL19_GUIDES registered $count pins across 6 original nets for incremental route"
}
