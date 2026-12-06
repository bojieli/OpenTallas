proc cl19_hold_budget {report} {
 set f [open /work/ff_direct.tsv];set wanted {}
 while {[gets $f line]>=0} {lassign [split $line "\t"] slack launch endpoint;dict set wanted $endpoint [list $slack $launch]}
 close $f
 set targets {};set byname {}
 foreach p [all_registers -data_pins] {
  set name [get_full_name $p]
  if {[dict exists $wanted $name]} {lappend targets $p;dict set byname $name $p}
 }
 if {[llength $targets]!=[dict size $wanted]} {error "cannot map [dict size $wanted] explicit timed capture pins; mapped [llength $targets]"}
 set tt {}
 foreach pe [find_timing_paths -path_delay max -to $targets -group_path_count 10000 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
  set name [get_full_name [$pe pin]];set slack [expr {[$pe slack]*1e12}]
  if {![dict exists $tt $name] || $slack<[dict get $tt $name]} {dict set tt $name $slack}
 }
 set f [open $report w];set budget {}
 dict for {name pair} $wanted {
  lassign $pair ff launch
  if {![dict exists $tt $name]} {error "missing maximum timing to $name"}
  set slack [dict get $tt $name]
  # 37 ps FF and 60 ps TT are the generated native kit's measured HB4 delay estimates.
  # Reserve 10 ps above the −42 ps threshold in the TT budget.
  set need [expr {int(ceil((8.0-$ff)/37.0))}]
  set allowed [expr {max(0,int(floor(($slack+32.0)/60.0)))}]
  set count [expr {min($need,$allowed)}]
  set p [dict get $byname $name];set d [sta::sta_to_db_pin $p]
  dict set budget $name [list $d $count]
  puts $f [join [list $name $ff $slack $need $allowed $count $launch] "\t"]
 }
 close $f
 return $budget
}
proc cl19_hold_apply {budget} {
 set db [ord::get_db];set b [ord::get_db_block];set u [$b getDbUnitsPerMicron]
 set m [$db findMaster HB4xp67_ASAP7_75t_R];if {$m eq "NULL"} {error "missing native hold cell"}
 set endpointIndex 0;set ncells 0;set nend 0
 dict for {name v} $budget {
  lassign $v sink count;incr endpointIndex
  if {!$count} continue
  set i [$sink getInst];set orig [$sink getNet]
  if {![[$i getMaster] isSequential] || [[$sink getMTerm] getName] ne "D" || $orig eq "NULL" || [$orig isSpecial] || [$orig getSigType] ne "SIGNAL" || [$orig isDoNotTouch]} {error "unsafe D-pin split $name"}
  set loads 0;foreach t [$orig getITerms] {if {[$t isOutputSignal]} {incr loads}}
  if {$loads!=1} {error "ambiguous upstream net $name"}
  set pg {}
  foreach t [$i getITerms] {set mt [$t getMTerm];if {[$mt getSigType] in {POWER GROUND}} {dict set pg [$mt getName] [$t getNet]}}
  lassign [$i getLocation] x y
  set prev $orig
  for {set k 0} {$k<$count} {incr k} {
   set h [odb::dbInst_create $b $m cl19_pad_${endpointIndex}_$k]
   set n [odb::dbNet_create $b cl19_pad_n_${endpointIndex}_$k];$n setSigType SIGNAL
   $h setOrient [$i getOrient];$h setLocation [expr {$x+($k+1)*[$m getWidth]}] $y;$h setPlacementStatus PLACED
   foreach t [$h getITerms] {set mt [$t getMTerm];if {[$mt getSigType] in {POWER GROUND}} {set g [dict get $pg [$mt getName]];if {$g eq "NULL"} {error "missing PG $name"};$t connect $g}}
   [$h findITerm A] connect $prev;[$h findITerm Y] connect $n;set prev $n;incr ncells
  }
  $sink disconnect;$sink connect $prev
  if {[$sink getNet] ne $prev} {error "failed capture split $name"}
  incr nend
 }
 puts "CL19_TARGET_HOLD $ncells noninverting endpoint buffers on $nend captures"
 detailed_placement -use_diamond_legalizer -max_displacement {1500 1800}
 check_placement
}
