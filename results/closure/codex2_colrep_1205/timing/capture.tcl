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
set theclock [list max_length103134 clkbuf_leaf_27_clk_t50 clkbuf_2_2__f_clk_t50 clkbuf_0_clk_t50]
foreach name $theclock {
 set i [[ord::get_db_block] findInst $name]
 if {$i eq "NULL"} {error "capture clock name missing"}
 set old [[$i getMaster] getName]
 set target [regsub {_(SL|L|R)$} $old _SL]
 set before [slack $ep]
 swap $name $target
 set now [slack $ep]
 puts "CAPTURE_ECO $name $old $target $before $now"
 if {$now>$before} {dict set changes $name $target} else {swap $name $old}
 if {[slack $ep]>=4.0} break
}
read_spef /work/final.spef
set log [open /eco/capture_final.tsv w]
dict for {name pick} $changes {puts $log "$name\t$pick"}
close $log
foreach row [split [string trim [read [open /eco/plan.tsv]]] "\n"] {
 set pin [lindex [split $row "\t"] 0]
 puts "FINAL_PIN $pin [slack $pin]"
}
set fd [open /eco/capture_negative.tsv w]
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
if {[file size /eco/capture_negative.tsv]==0} {write_db /eco/capture.odb}
puts COLREP_CAPTURE_COMPLETE
