proc pin_geometry {master} {
  set shapes {}
  foreach term [$master getMTerms] {
    set rects {}
    foreach pin [$term getMPins] {
      foreach box [$pin getGeometry] {
        lappend rects [list [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
      }
    }
    lappend shapes [list [$term getName] [$term getIoType] [$term getSigType] [lsort $rects]]
  }
  return [list [$master getWidth] [$master getHeight] [lsort $shapes]]
}
proc metric {} {
  return [list [so_ps [sta::worst_slack_cmd max]] [so_ps [sta::total_negative_slack_cmd max]]]
}
proc geometry {m} {
  set name [$m getName]
  if {![info exists ::geo($name)]} {set ::geo($name) [pin_geometry $m]}
  return $::geo($name)
}
proc exchange {name master} {
  set i [[ord::get_db_block] findInst $name]
  set cell [get_cells -quiet [string map [list {[} {\[} {]} {\]}] $name]]
  set lib [get_lib_cells -quiet */$master]
  if {[llength $cell]!=1 || [llength $lib]!=1} {return 0}
  replace_cell $cell [lindex $lib 0]
  return [expr {[[$i getMaster] getName] eq $master}]
}
proc options {} {
  report_checks -path_delay max -sort_by_slack -group_path_count 24 -endpoint_path_count 1 -format full_clock_expanded -digits 2 -fields {cap slew fanout} > /out/current.rpt
  set f [open /out/current.rpt]; set lines [split [read $f] "\n"]; close $f
  set opts {}; set launch {}; set capture {}; set section none
  foreach line $lines {
    if {[string match {Startpoint:*} $line]} {set section launch; set launch {}; set capture {}; continue}
    if {[string match {*data arrival time*} $line] && $section eq "launch"} {set section capture; continue}
    if {[regexp {([-+0-9.]+) +slack \(} $line -> sl]} {
      if {$sl < -40} {
        foreach pair [lreverse $launch] {dict set opts $pair 1}
        foreach pair [lreverse $capture] {dict set opts $pair 1}
      }
      set section none
      continue
    }
    if {![regexp { [\^v] (\S+)/\S+ \((\w+_ASAP7_75t_(?:SL|L|R))\)} $line -> name m]} continue
    if {[string match DFF* $m]} continue
    if {$section eq "launch" && [regsub {_(L|R)$} $m _SL target]} {lappend launch [list $name $target]}
    if {$section eq "capture" && [regsub {_(SL|L)$} $m _R target]} {lappend capture [list $name $target]}
  }
  return [dict keys $opts]
}
set best [metric]
puts "START_TT $best"
if {abs([lindex $best 0]+98.79)>0.2} {error "control does not match signed frame"}
set changes 0
while {[lindex $best 0] < -40.0} {
  set advanced 0
  set options [options]
  puts "OPTIONS [llength $options] baseline $best"
  foreach pair $options {
    lassign $pair name target
    set inst [[ord::get_db_block] findInst $name]
    set new [[ord::get_db] findMaster $target]
    if {$inst eq "NULL" || $new eq "NULL"} continue
    set prev [$inst getMaster]; set old [$prev getName]
    if {$target eq $old || [geometry $prev] ne [geometry $new]} continue
    if {![exchange $name $target]} continue
    set score [metric]
    lassign $best ws tns; lassign $score nws ntns
    if {$nws > $ws+0.04 || ($nws == $ws && $ntns > $tns+0.1)} {
      incr changes; set advanced 1; set best $score
      puts "ACCEPT $changes $name $old $target score $score"
      if {$nws>=-40} break
    } else {
      if {![exchange $name $old]} {error "could not restore $name"}
    }
  }
  if {!$advanced} break
}
puts "FINAL_TT [metric] changes $changes routed [design_is_routed]"
if {$changes} {write_db /out/candidate.odb; write_def /out/candidate.def}
