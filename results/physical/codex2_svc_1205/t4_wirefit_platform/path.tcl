set root /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach group {AO INVBUF OA SIMPLE SEQ} {
  if {$group eq "SEQ" && $vt ne "RVT"} continue
  set d [expr {$group in {INVBUF SEQ} ? "/work/nomcap" : $root}]
  read_liberty [lindex [glob $d/asap7sc7p5t_${group}_${vt}_TT*.lib*] 0]
 }
}
foreach l [glob /work/macros/*_tt.lib] {read_liberty $l}
read_db $::env(ECO_DB)
read_sdc [lindex [glob /work/run/results/asap7/*/base/2_floorplan.sdc] 0]
set blk [ord::get_db_block]
check_placement
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
proc dump_sites {} {
 global blk
 set fp [open /arm/sites.tsv w]
 foreach row [$blk getRows] {
   lassign [$row getOrigin] x y
   puts $fp "R $x $y [$row getSpacing] [$row getSiteCount] [[$row getSite] getHeight] [$row getOrient]"
 }
 foreach i [$blk getInsts] {
   set b [$i getBBox]
   puts $fp "F [$b xMin] [$b yMin] [$b xMax] [$b yMax]"
 }
 foreach a [$blk getBlockages] {
   if {[$a isSoft]} continue
   set b [$a getBBox]; puts $fp "F [$b xMin] [$b yMin] [$b xMax] [$b yMax]"
 }
 close $fp
}
proc dump_paths {tag} {
 global blk
 set f [open /arm/paths.$tag.tsv w]
 set nn 0
 set worstsx 1e8
 foreach p [find_timing_paths -path_delay max -slack_max 0 -group_path_count 5000 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
   set ep [get_full_name [$p pin]]
   set slack [sta::time_sta_ui [$p slack]]
   set sp [get_full_name [get_property $p startpoint]]
   if {[string match *fstart_in* $sp] || [string match *cland_origin* $sp] || [string match *u_rrl_* $sp] || [string match */RESETN $ep]} continue
   set worstsx [expr {min($worstsx,$slack)}]
   puts $f "P\t$nn\t$slack"
   incr nn
   foreach pt [get_property $p points] {
      set sta_pin [get_property $pt pin]
      set pin [get_full_name $sta_pin]
      set split [string last / $pin]
      if {$split<0} continue
      set name [string range $pin 0 $split-1]
      set i [$blk findInst $name]
      if {$i eq "NULL"} {set i [$blk findInst [string map [list "\[" "\\\[" "\]" "\\\]"] $name]]}
      if {$i eq "NULL"} continue
      set term [$i findITerm [string range $pin $split+1 end]]
      if {$term eq "NULL"} continue
      lassign [$term getAvgXY] ok x y
      if {!$ok} continue
      set m [$i getMaster]
      set movable 0
      if {[$i getPlacementStatus] eq "PLACED" && [regexp {^(BUF|INV|HB)} [$m getName]] && [$term isOutputSignal]} {
        set net [$term getNet]
        if {$net ne "NULL" && [llength [$net getITerms]]==2 && ![llength [$net getBTerms]]} {set movable 1}
      }
      puts $f [join [list N [$i getName] [$m getName] $x $y [$m getWidth] [$m getHeight] $movable [$term isOutputSignal]] "\t"]
   }
 }
 close $f
 puts "WIRE_TIMING $tag wns=[sta::worst_slack -max] tns=[sta::total_negative_slack -max] sx_wns=$worstsx sx_paths=$nn"
}
estimate_parasitics -placement
dump_paths before
dump_sites
puts [exec python3 /arm/fit.py]
set f [open /arm/moves.tsv r]; set n 0
while {[gets $f ln]>=0} {
 lassign [split $ln "\t"] name x y orient
 set i [$blk findInst $name]; if {$i eq "NULL"} {error "missing $name"}
 $i setOrient $orient; $i setLocation $x $y
 incr n
}
close $f
check_placement
estimate_parasitics -placement
dump_paths after
source /work/setRC_rcx.tcl
estimate_parasitics -placement
dump_paths kit
puts "WIRE_MOVES $n"
write_db /arm/fit.odb
