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

set endpoints {
  {u_bound.u_u_lep.u.g_rx[1].g_sa.g_true_sram.u_rx_mem.wdata[256]$_DFF_P_/D}
  {u_bound.u_d2_u_land_rd.r[0][491]$_DFF_P_/D}
}
proc find_pin {name} {
  set p [get_pins -quiet [list $name]]
  if {[llength $p] != 1} {set p [get_pins -quiet [string map [list {[} {\[} {]} {\]}] $name]]}
  if {[llength $p]!=1} {error "missing exact endpoint $name"}
  return $p
}
proc check_endpoint {pin} {
  set paths [find_timing_paths -path_delay min -to $pin -group_path_count 1 -sort_by_slack]
  if {![llength $paths]} {error "no hold path $pin"}
  return [get_property [lindex $paths 0] slack]
}
set changes {}
set num 0
foreach name $endpoints {
  incr num
  set pin [find_pin $name]
  set score [check_endpoint $pin]
  puts "HOLD_BASE $name $score"
  report_checks -path_delay min -to $pin -format full_clock_expanded -fields {cap slew fanout} -digits 2 > /out/hold.rpt
  set f [open /out/hold.rpt]; set lines [split [read $f] "\n"]; close $f
  file copy /out/hold.rpt /out/path_${num}.rpt
  set phase launch
  set launch {}; set data {}; set capture {}
  foreach line $lines {
    if {[string match {*data arrival time*} $line] && $phase ne "capture"} {set phase capture}
    if {![regexp { [\^v] (\S+)/(\S+) \((\w+_ASAP7_75t_(?:SL|L|R))\)} $line -> inst terminal master]} continue
    if {[string match DFF* $master]} {
      if {$phase eq "launch" && $terminal in {QN Q}} {set phase data}
      continue
    }
    lappend $phase [list $inst $master]
  }
  foreach pair [concat $data [lreverse $launch] [lreverse $capture]] {
    if {$score>=1} break
    lassign $pair inst old
    set suffixes [expr {$pair in $capture ? {L SL} : {L R}}]
    if {$pair in $capture && [string match *_SL $old]} continue
    if {$pair ni $capture && [string match *_R $old]} continue
    set i [[ord::get_db_block] findInst $inst]
    if {$i eq "NULL" || [[$i getMaster] getName] ne $old} continue
    set cell [get_cells -quiet [list $inst]]
    if {[llength $cell]!=1} continue
    foreach suffix $suffixes {
      regsub {_(SL|R|L)$} $old _$suffix target
      if {$target eq $old} continue
      set master [[ord::get_db] findMaster $target]
      if {$master eq "NULL" || [pin_geometry [$i getMaster]] ne [pin_geometry $master]} continue
      replace_cell $cell [lindex [get_lib_cells */$target] 0]
      set next [check_endpoint $pin]
      if {$next>$score+0.05} {
        lappend changes [list $inst $old $target]
        puts "HOLD_ACCEPT $inst $old $target $score $next"
        set score $next
        break
      }
      replace_cell $cell [lindex [get_lib_cells */$old] 0]
    }
  }
  puts "HOLD_FINAL $name $score"
}
foreach name $endpoints {puts "HOLD_CHECK $name [check_endpoint [find_pin $name]]"}
if {[llength $changes]} {
  set f [open /out/moves.list w]; foreach row $changes {puts $f $row}; close $f
  if {![design_is_routed]} {error "hold ECO is unrouted"}
  write_db /out/6_final.odb
}
