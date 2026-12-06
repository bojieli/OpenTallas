proc cl19_xy {p} {
 global u
 set r [$p getBBox]
 return [list [expr {([$r xMin]+[$r xMax])/(2.0*$u)}] [expr {([$r yMin]+[$r yMax])/(2.0*$u)}]]
}
proc cl19_chain {sink} {
 set net [$sink getNet];set parity 0;set chain {};set seen {}
 while {$net ne "NULL" && ![$net isSpecial] && [$net getSigType] eq "SIGNAL" && ![$net isDoNotTouch] && ![llength [$net getBTerms]]} {
  if {[dict exists $seen $net]} {error "data loop"};dict set seen $net 1
  set outs {}
  foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend outs $t}}
  if {[llength $outs]!=1} break
  set p [lindex $outs 0];set i [$p getInst];set m [[$i getMaster] getName]
  if {![regexp {^(INV|BUF)x} $m] || [$i isDoNotTouch] || [$i getPlacementStatus] ne "PLACED" || [llength [$net getITerms]]!=2} {
   if {[llength $chain]<3} {return {}}
   return [list $sink $p $chain $parity]
  }
  if {[string match INV* $m]} {set parity [expr {!$parity}]}
  lappend chain [list $i $net]
  set net [[$i findITerm A] getNet]
 }
 return {}
}
proc cl19_branch_apply {} {
 global b db u
 set f [open /work/rects.tsv w]
 foreach i [$b getInsts] {
  if {![[$i getMaster] isBlock]} continue
  set r [$i getBBox]
  puts $f "[expr {[$r xMin]/double($u)-1.08}] [expr {[$r yMin]/double($u)-1.08}] [expr {[$r xMax]/double($u)+1.08}] [expr {[$r yMax]/double($u)+1.08}]"
 }
 close $f
 set candidates {}
 foreach pe [find_timing_paths -path_delay max -group_path_count 200 -endpoint_path_count 1 -slack_max -42 -unique_paths_to_endpoint] {
  set ep [get_full_name [$pe pin]]
  if {![regexp {u_red\.ic\[(248|260)\]|u_va/w16_data\[(282|356)\]} $ep]} continue
  set begun 0;set sp [get_full_name [get_property $pe startpoint]]
  foreach pt [get_property $pe points] {
   set pin [get_property $pt pin]
   if {[get_full_name $pin] eq $sp} {set begun 1}
   if {!$begun} continue
   set p [sta::sta_to_db_pin $pin]
   if {$p eq "NULL" || $p eq "" || ![$p isInputSignal]} continue
   set i [$p getInst];set m [[$i getMaster] getName]
   if {[regexp {^(INV|BUF)x} $m]} continue
   set chain [cl19_chain $p]
   if {[llength $chain]} {dict set candidates $p $chain}
  }
 }
 set f [open /work/branch_ends.tsv w];set index 0;set lookup {}
 dict for {dest data} $candidates {
  lassign $data sink driver chain parity
  dict set lookup [incr index] $data
  puts $f [join [list $index {*}[cl19_xy $driver] {*}[cl19_xy $sink] $parity [llength $chain]] "\t"]
 }
 close $f
 exec python3 /work/branchplan.py
 set f [open /work/branch_seats.tsv];set seats {}
 while {[gets $f line]>=0} {lassign [split $line "\t"] k idx x y;dict lappend seats $k [list $idx $x $y]}
 close $f
 dict for {k points} $seats {
  lassign [dict get $lookup $k] sink p chain parity
  set prev [$p getNet];set pg {};set tip [lindex [lindex $chain 0] 0]
  foreach t [$tip getITerms] {set mt [$t getMTerm];if {[$mt getSigType] in {POWER GROUND}} {dict set pg [$mt getName] [$t getNet]}}
  foreach pt $points {
   lassign $pt idx x y
   set kind BUFx12f_ASAP7_75t_SL
   if {$idx==1 && $parity} {set kind INVx6_ASAP7_75t_SL}
   set master [$db findMaster $kind];if {$master eq "NULL"} {error "missing $kind"}
   set i [odb::dbInst_create $b $master cl19_direct_${k}_$idx];set n [odb::dbNet_create $b cl19_direct_n_${k}_$idx];$n setSigType SIGNAL
   $i setLocation [expr {round($x*$u)}] [expr {round($y*$u)}];$i setPlacementStatus PLACED
   foreach t [$i getITerms] {set mt [$t getMTerm];if {[$mt getSigType] in {POWER GROUND}} {set g [dict get $pg [$mt getName]];if {$g eq "NULL"} {error "missing PG"};$t connect $g}}
   [$i findITerm A] connect $prev;[$i findITerm Y] connect $n;set prev $n
  }
  $sink disconnect;$sink connect $prev
  foreach row $chain {
   lassign $row dead net
   odb::dbInst_destroy $dead
   if {[llength [$net getITerms]] || [llength [$net getBTerms]]} {error "old net still has loads"}
   odb::dbNet_destroy $net
  }
  puts "CL19_BRANCH $k [[$p getInst] getName]/[[$p getMTerm] getName] -> [[$sink getInst] getName]/[[$sink getMTerm] getName] parity $parity old [llength $chain] new [llength $points]"
 }
 if {[dict size $seats]} {
  detailed_placement -use_diamond_legalizer -max_displacement {1500 1800}
  check_placement
 }
}
cl19_branch_apply
