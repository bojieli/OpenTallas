read_db /r/base.odb

# OT_GUIDE_SNAP (option ii): guides of non-selected nets are cleared around detailed_route and restored exactly before write_db
proc ot_gsnap {net} {
  set out {}
  foreach g [$net getGuides] {
    set r [$g getBox]; set vl [$g getViaLayer]
    lappend out [list [[$g getLayer] getName] [expr {$vl eq "NULL" || $vl eq "" ? "-" : [$vl getName]}] [$r xMin] [$r yMin] [$r xMax] [$r yMax] [$g isCongested] [$g isJumper] [$g isConnectedToTerm]]
  }
  return $out
}
proc ot_grestore {net snap} {
  set tech [ord::get_db_tech]
  $net clearGuides
  foreach s [lreverse $snap] {
    lassign $s L VL x0 y0 x1 y1 cg jp ct
    set vl [expr {$VL eq "-" ? "NULL" : [$tech findLayer $VL]}]
    set g [odb::dbGuide_create $net [$tech findLayer $L] $vl [odb::new_Rect $x0 $y0 $x1 $y1] $cg]
    if {$jp} { $g setIsJumper 1 }
    if {$ct} { $g setIsConnectedToTerm 1 }
  }
}
set blk [ord::get_db_block]
set snap [dict create]
foreach n [$blk getNets] { set sn [ot_gsnap $n]; if {[llength $sn]} { dict set snap [$n getName] $sn } }
set nclr 0; dict for {nm sn} $snap { [$blk findNet $nm] clearGuides; incr nclr }
set left 0; foreach n [$blk getNets] { incr left [llength [$n getGuides]] }
set bad 0; dict for {nm sn} $snap { set n [$blk findNet $nm]; ot_grestore $n $sn; if {[ot_gsnap $n] ne $sn} { incr bad } }
puts "DRYRUN nets_with_guides [dict size $snap] cleared $nclr guides_left_after_clear $left restore_mismatches $bad"
write_db /o/dry.odb
puts "DRYRUN written"
