set f [open /work/tt_setup_repair.tcl]; set script [read $f]; close $f
set entry [string first {# r268 (FABLE-FIX-HEAD-TYPES} $script]
eval [string range $script 0 [expr {$entry-1}]]
source /work/loop_strip.tcl
set blk [ord::get_db_block]; set dbu [expr {double([$blk getDbUnitsPerMicron])}]
set f [open /work/rects.tsv w]
foreach i [$blk getInsts] {
 if {![[$i getMaster] isBlock]} continue
 set b [$i getBBox]
 puts $f "[expr {[$b xMin]/$dbu-1.08}] [expr {[$b yMin]/$dbu-1.08}] [expr {[$b xMax]/$dbu+1.08}] [expr {[$b yMax]/$dbu+1.08}]"
}
close $f
set f [open /work/chains.tsv w]
foreach pe [find_timing_paths -path_delay max -group_path_count 500 -endpoint_path_count 1 -slack_max 0 -unique_paths_to_endpoint] {
 set anchor {};set cells {};set active 0;set prev {}
 set sp [get_full_name [get_property $pe startpoint]]
 foreach pin [lreverse [[$pe path] pins]] {
  if {[get_full_name $pin] eq $sp} {set active 1}
  if {!$active} continue
  set raw [ls_point $blk $dbu $pin]
  if {[llength $raw]<4} continue
  lassign $raw x y rep nm term
  if {$nm eq $prev} continue
  set prev $nm
  set i [ls_inst $blk $nm]
  set movable 0
  if {$i ne "NULL" && ![[$i getMaster] isBlock] && [$i getPlacementStatus] eq "PLACED" && ![$i isDoNotTouch] && [regexp {^(BUF|INV)x} [[$i getMaster] getName]]} {
   set movable 1
   foreach it [$i getITerms] {
    if {![$it isOutputSignal]} continue
    set net [$it getNet]
    if {$net eq "NULL" || [$net isDoNotTouch] || [$net getSigType] ne "SIGNAL" || [llength [$net getITerms]]!=2 || [llength [$net getBTerms]]} {set movable 0}
   }
  }
  if {$movable && [llength $anchor]} {lappend cells $nm $x $y; continue}
  if {[llength $anchor] && [llength $cells]} {puts $f [join [concat $anchor $x $y $cells] "\t"]}
  set cells {}; set anchor [list $x $y]
 }
}
close $f
exec python3 /work/lineplan.py
set f [open /work/seats.tsv]; set nm 0
while {[gets $f row]>=0} {
 lassign [split $row "\t"] n x y
 set i [ls_inst $blk $n];set m [$i getMaster]
 $i setLocation [expr {round($x*$dbu-[$m getWidth]/2.0)}] [expr {round($y*$dbu-[$m getHeight]/2.0)}]
 incr nm
}
close $f
if {$nm == 0} {error "no movable buffer chains"}
puts "CL19_MOVE unbranched unary cells $nm"
detailed_placement -use_diamond_legalizer -max_displacement {1500 1800}
check_placement
ot_tt_est
ot_tt_wns channel
write_db /work/channel_drive.odb
