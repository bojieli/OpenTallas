read_db /seed.odb
set block [ord::get_db_block]
set buf [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
set rails [list [$block findNet VDD] [$block findNet VSS]]
set placed 0
proc create_delay {idx j loc src dest} {
 global block buf rails placed
 set inst [odb::dbInst_create $block $buf codex_residual_hold_${idx}_${j}]
 if {$inst eq "NULL"} {error "ECO name conflict"}
 [$inst findITerm A] connect $src
 [$inst findITerm Y] connect $dest
 foreach s {VDD VSS} n $rails {[$inst findITerm $s] connect $n}
 lassign $loc x y
 $inst setLocation [expr {$x+$j*540}] $y
 $inst setPlacementStatus PLACED
 incr placed
}
proc by_name {klass name} {
 global block
 set x [$block $klass $name]
 if {$x eq "NULL"} {set x [$block $klass [string map [list {[} {\[} {]} {\]}] $name]]}
 if {$x eq "NULL"} {error "unknown $klass $name"}
 return $x
}
set f [open /ends]
set idx 0;set outs 0;set macro_count 0
while {[gets $f line]>=0} {
 lassign [split $line "\t"] start end slack
 if {[string match *u_u_e13*view* $end]} {error "wing endpoint $end"}
 set cut [string last / $end]
 set n [expr {int(ceil((14.-$slack)/36.))}]
 if {$cut<0} {
  set bt [by_name findBTerm $end];set original [$bt getNet]
  if {[$bt getIoType] ne "OUTPUT" || [llength [$original getBTerms]]!=1} {error "unexpected external load $end"}
  set pins [$original getITerms];set driver ""
  foreach pin $pins {if {[[$pin getMTerm] getIoType] eq "OUTPUT"} {set driver [$pin getInst]}}
  if {$driver eq ""} {error "cannot find driver for $end"}
  set loc [$driver getLocation]
  set upstream [odb::dbNet_create $block codex_residual_net_${idx}_in]
  foreach pin $pins {$pin disconnect; $pin connect $upstream}
  incr outs
 } else {
  set owner [by_name findInst [string range $end 0 $cut-1]]
  set p [string range $end $cut+1 end]
  set pin [$owner findITerm $p]
  if {$pin eq "NULL"} {set pin [$owner findITerm [string map [list {[} {\[} {]} {\]}] $p]]}
  if {$pin eq "NULL" || [[$pin getMTerm] getIoType] ne "INPUT"} {error "input lookup $end"}
  set upstream [$pin getNet]
  if {$upstream eq "NULL" || [$upstream getSigType] eq "CLOCK"} {error "not a timed data net $end"}
  if {[[$owner getMaster] isBlock]} {
   incr macro_count
   set pb [$pin getBBox];set bb [$owner getBBox]
   set x [expr {([$pb xMin]+[$pb xMax])/2}];set y [expr {([$pb yMin]+[$pb yMax])/2}]
   set edges [list [list [expr {abs($x-[$bb xMin])}] [expr {[$bb xMin]-1500}] $y] [list [expr {abs($x-[$bb xMax])}] [expr {[$bb xMax]+540}] $y] [list [expr {abs($y-[$bb yMin])}] $x [expr {[$bb yMin]-810}]] [list [expr {abs($y-[$bb yMax])}] $x [expr {[$bb yMax]+540}]]]
   set loc [lrange [lindex [lsort -integer -index 0 $edges] 0] 1 2]
  } else {set loc [$owner getLocation]}
  set original [odb::dbNet_create $block codex_residual_net_${idx}_out]
  $pin disconnect; $pin connect $original
 }
 for {set j 0} {$j<$n} {incr j} {
  if {$j==$n-1} {set dest $original} else {set dest [odb::dbNet_create $block codex_residual_net_${idx}_$j]}
  create_delay $idx $j $loc $upstream $dest
  set upstream $dest
 }
 incr idx
}
close $f
puts "CODEX_TARGETED_ECO ends=$idx cells=$placed ports=$outs other_macro_ends=$macro_count"
detailed_placement
check_placement -verbose
write_db /out/legal.odb
puts CODEX_TARGETED_LEGAL
