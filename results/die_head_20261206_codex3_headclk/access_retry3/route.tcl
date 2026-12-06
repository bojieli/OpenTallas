read_db /source.odb
set b [ord::get_db_block]
set tech [ord::get_db_tech]
set preserve [dict create]
foreach it [$b getInsts] {
  if {![string match ck_* [$it getName]]} { continue }
  foreach pin [$it getITerms] {
    set net [$pin getNet]
    if {$net ne "NULL"} { dict set preserve [$net getName] 1 }
  }
}
foreach p [$b getBTerms] {
  if {[$p getName] eq "root" || [string match t_* [$p getName]]} {
    dict set preserve [[$p getNet] getName] 1
  }
}
puts "CLOCK_FIXTURE [dict size $preserve] preserved clock nets with macro geometry"
foreach n [$b getNets] {
  if {![dict exists $preserve [$n getName]]} { odb::dbNet_destroy $n }
}
set base /work/clock/make_tracks.tcl
set f [open $base r]
set text [read $f]
close $f
foreach lay {M1 M2 M3} {
  set layer [$tech findLayer $lay]
  set grid [$b findTrackGrid $layer]
  if {$grid ne "NULL"} { odb::dbTrackGrid_destroy $grid }
  set cmds {}
  foreach line [split $text "\n"] {
    if {[string match "make_tracks $lay *" $line]} { lappend cmds $line }
  }
  if {![llength $cmds]} { error "missing native track definition for $lay in $base" }
  foreach command $cmds { puts "NATIVE_TRACKS $command"; eval $command }
}
set_routing_layers -signal M2-M9 -clock M2-M9
detailed_route     -output_drc /out/combo_drc.rpt -output_maze /out/combo_maze.log
if {![design_is_routed]} { error "clock fixture has unrouted nets" }
write_db /out/combo_drt.odb
puts OT_DETAIL_ROUTE_COMPLETE
