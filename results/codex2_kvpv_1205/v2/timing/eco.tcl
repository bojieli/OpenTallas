set corner tt
set odb_file [lindex [glob /work/run/results/*/*/*/5_1_grt.odb] 0]
source /eco/common.tcl
set b [ord::get_db_block]
proc clock_signature {b out} {
 set f [open $out w]
 foreach n [$b getNets] {
  if {[$n getSigType] ne "CLOCK"} continue
  set lines {}
  foreach g [$n getGuides] {
   set bb [$g getBox]
   lappend lines [list [[$g getLayer] getName] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
  }
  foreach p [$n getITerms] {
   set i [$p getInst]
   lappend lines [list I [$i getName] [[$p getMTerm] getName] [$i getLocation] [[$i getMaster] getName]]
  }
  puts $f [list [$n getName] [lsort $lines]]
 }
 close $f
}
proc pathsources {b} {
 set f [open /eco/endpoints]; set out {}
 foreach ep [split [string trim [read $f]] \n] {
  set t [[$b findInst [file dirname $ep]] findITerm [file tail $ep]]
  for {set j 0} {$j<32} {incr j} {
   set d [[$t getNet] getFirstOutput]
   if {$d eq "NULL"} {error "no driver $ep"}
   set i [$d getInst]
   set m [[$i getMaster] getName]
   if {[string match "DLL*" $m]} {dict set out $ep [list [$i getName] [[$d getMTerm] getName]]; break}
   if {![regexp {^(BUF|INV|HB)} $m]} {error "unexpected cell $m $ep"}
   foreach p [$i getITerms] {if {[$p getIoType] eq "INPUT" && ![$p isSpecial]} {set t $p;break}}
  }
 }
 close $f
 return $out
}
set ref [pathsources $b]
if {[dict size $ref]!=37} {error "missing baseline path"}
clock_signature $b /eco/clock_before.tsv
set ::env(MIN_ROUTING_LAYER) M2
set ::env(MAX_ROUTING_LAYER) M8
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
global_route -start_incremental -allow_congestion
set f [open /eco/actions.tsv]
set changed {}
while {[gets $f line]>=0} {
 lassign [split $line \t] action name x y nx ny
 set i [$b findInst $name]
 if {$i eq "NULL" || [$i getLocation] ne [list $x $y] || [$i isDoNotTouch] || [$i getPlacementStatus] ne "PLACED" || ![string match "BUFx*" [[$i getMaster] getName]]} {error "unexpected buffer $name"}
 set a [$i findITerm A]; set z [$i findITerm Y]
 set in [$a getNet]; set out [$z getNet]
 if {$in eq "NULL" || $out eq "NULL" || [$in getSigType] ne "SIGNAL" || [$out getSigType] ne "SIGNAL" || [$out getITermCount]!=2 || [llength [$out getBTerms]]} {error "fanout or signal contract $name"}
 if {$action eq "move"} {
  $i setLocation $nx $ny
  dict set changed [$in getName] 1
  dict set changed [$out getName] 1
 } elseif {$action eq "drop"} {
  set sink {}
  foreach it [$out getITerms] {if {[$it getIoType] eq "INPUT"} {set sink $it}}
  if {$sink eq ""} {error "missing exclusive sink $name"}
  $sink disconnect
  $sink connect $in
  odb::dbInst_destroy $i
  if {[$out getITermCount]!=0} {error "net still loaded $name"}
  dict unset changed [$out getName]
  dict set changed [$in getName] 1
  odb::dbNet_destroy $out
 } else {error "bad action"}
}
close $f
if {[pathsources $b] ne $ref} {error "ECO rewired protected latch origins"}
check_placement -verbose
puts "KVPV_REPAIRED [dict size $changed] nets"
global_route -end_incremental -allow_congestion -verbose
ot_grt_pg_replay_end
if {![grt::have_routes]} {error "guide loss"}
set counts {}
foreach nn [dict keys $changed] {
 set n [$b findNet $nn]; if {$n eq "NULL"} continue
 lappend counts [llength [$n getGuides]]
}
puts "KVPV_CHANGED_GUIDE_COUNT [llength $counts] min=[lindex [lsort -integer $counts] 0]"
clock_signature $b /eco/clock_after.tsv
if {[catch {exec cmp -s /eco/clock_before.tsv /eco/clock_after.tsv}]} {error "clock signature mismatch"}
write_db /eco/5_1_grt.odb
write_guides /eco/route.guide
