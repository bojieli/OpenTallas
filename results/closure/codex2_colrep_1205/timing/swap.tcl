set f [open /eco/ff.libs]; set libs [read $f]; close $f
foreach lib $libs {read_liberty $lib}
read_db /work/parent.odb
read_sdc /work/constraint.sdc
read_sdc /work/core_taps_ff.sdc
set_propagated_clock [all_clocks]
read_spef /work/final.spef
proc shape {m} {
 set data [list [$m getWidth] [$m getHeight]]
 set boxes {}
 foreach mt [$m getMTerms] {
  foreach mp [$mt getMPins] {
   foreach b [$mp getGeometry] {
    lappend boxes [list [$mt getName] [[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]]
   }
  }
 }
 return [list $data [lsort $boxes]]
}
set changes [dict create]
proc swap {name target} {
 set blk [ord::get_db_block]; set i [$blk findInst $name]
 if {$i eq "NULL"} {error "missing instance $name"}
 set src [$i getMaster]; set dst [[ord::get_db] findMaster $target]
 if {$dst eq "NULL" || [shape $src] ne [shape $dst]} {error "non-identical pin geometry $name $target"}
 set prior [$src getName]
 if {$prior ne $target} {replace_cell [get_cells -quiet $name] [lindex [get_lib_cells */$target] 0]}
 return $prior
}
set f [open /eco/vt.log]
foreach ln [split [read $f] "\n"] {
 if {[string match "DATA_VT *" $ln]} {
  lassign $ln _ name old new
  if {[swap $name $new] ne $old} {error "wrong starting master $name"}
  dict set changes $name $new
 }
}
close $f
set ep {u_bound.u_d7_6_Y_r19_s1/q$_DFF_P_/D}
set capture [string range $ep 0 end-2]
proc slack {endpin} {
 set path [lindex [find_timing_paths -path_delay min -to [get_pins $endpin]] 0]
 return [get_property $path slack]
}
set options [list]
set blk [ord::get_db_block]
set seen [dict create]
set path [lindex [find_timing_paths -path_delay min -to [get_pins $ep]] 0]
foreach pt [get_property $path points] {
 set pin [get_property $pt pin]; if {[$pin is_top_level_port]} continue
 set it [sta::sta_to_db_pin $pin]; set i [$it getInst]; set name [$i getName]
 if {[dict exists $seen $name]} continue
 dict set seen $name 1
 set orig [$i getMaster]; set m [$orig getName]
 if {[string match BUF* $m] || [string match HB* $m]} {set patterns {BUF* HB*}} elseif {[string match INV* $m]} {set patterns {INV*}} elseif {[string match DFFHQN* $m]} {set patterns {DFFHQN*}} else {continue}
 set choices {}
 foreach l [[ord::get_db] getLibs] {
  foreach other [$l getMasters] {
   set cand [$other getName]
   if {$cand eq $m} continue
   if {![string match [lindex $patterns 0] $cand] && ([llength $patterns]<2 || ![string match [lindex $patterns 1] $cand])} continue
   if {[shape $orig] ne [shape $other]} continue
   if {![llength [get_lib_cells -quiet */$cand]]} continue
   lappend choices $cand
  }
 }
 puts "IDENTICAL_PIN_CHOICES $name $m [lsort -unique $choices]"
 lappend options [list $name $m [lsort -unique $choices]]
}
# A single additional choice measured per instance. Keep the slowest measured data arrival / most relaxed capture hold.
foreach opt $options {
 lassign $opt name m choices
 set best [slack $ep]; set pick $m
 foreach cand $choices {
  swap $name $cand
  set score [slack $ep]
  puts "TRIAL_DATA $name $cand $score"
  if {$score>$best+0.001} {set best $score; set pick $cand}
 }
 swap $name $pick
 if {$pick ne $m} {dict set changes $name $pick}
 puts "PICK_DATA $name $pick $best"
}
if {[slack $ep]<0} {
 # Only the last two inverting-free cells of the recorded destination clock branch are considered.
 foreach name [list max_length103134 u_bound.u_d7_6_Y_r19_s1/wire103133] {
  set i [$blk findInst $name]; set src [$i getMaster]; set m [$src getName]
  set best [slack $ep]; set pick $m
  foreach alt [list _SL _L _R] {
   set cand [regsub {_(SL|L|R)$} $m $alt]
   swap $name $cand
   set score [slack $ep]
   puts "TRIAL_CAPTURE_CLOCK $name $cand $score"
   if {$score>$best+0.001} {set best $score; set pick $cand}
  }
  swap $name $pick
  if {$pick ne $m} {dict set changes $name $pick}
  puts "PICK_CAPTURE_CLOCK $name $pick $best"
  if {$best>=2} break
 }
}
read_spef /work/final.spef
set log [open /eco/swap_final.tsv w]
dict for {name pick} $changes {puts $log "$name\t$pick"}
close $log
foreach row [split [string trim [read [open /eco/plan.tsv]]] "\n"] {
 set pin [lindex [split $row "\t"] 0]
 puts "FINAL_PIN $pin [slack $pin]"
}
set fd [open /eco/swap_negative.tsv w]
foreach scope {all reg} {
 set opts {}
 if {$scope eq "reg"} {set opts [list -from [all_registers -clock_pins]]}
 foreach pe [find_timing_paths {*}$opts -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
  set s [get_property $pe startpoint]; set e [get_property $pe endpoint]
  if {[$e is_top_level_port] || [$s is_top_level_port]} continue
  puts $fd "$scope\t[get_full_name $e]\t[get_property $pe slack]"
 }
}
close $fd
if {[file size /eco/swap_negative.tsv]==0} {write_db /eco/swap.odb}
puts COLREP_SWAP_COMPLETE
