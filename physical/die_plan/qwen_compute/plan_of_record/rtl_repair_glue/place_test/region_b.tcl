# region_b.tcl (QC-PIPE-RTL 12-24, test B): one inclusive fence per calendar group so its flops, its named gates and every combinational
# cell that drives ONLY that group (fan-out-free cone, 4 passes) are placed together.  Fence = the placed bbox of the 5338 db + margin.
# env OT_RB_DRY=1: report only (no region created).
uplevel #0 {
set rb_blk [ord::get_db_block]
set rb_dbu [$rb_blk getDbUnitsPerMicron]
set rb_pfx "u_bound.u_sys_face.u_ot_pr_core."
# name  prefix  x0 y0 x1 y1 (um)
set rb_groups {
  {cal_e u_cal_e.u_local. 370 975 530 1104}
  {cal_t u_cal_t.u_local. 380 580 510 715}
  {cal_l u_cal_l.u_local. 490 740 640 1020}
}
proc rb_is_seq {inst} { set m [[$inst getMaster] getName]; return [expr {[string first DFF $m]==0 || [string first DHL $m]==0 || [string first DLL $m]==0 || [[$inst getMaster] isBlock]}] }
foreach g $rb_groups {
  lassign $g gname gp x0 y0 x1 y1
  set full "$rb_pfx$gp"
  array unset inset
  foreach i [$rb_blk getInsts] { if {[string first $full [$i getName]]==0} { set inset([$i getName]) $i } }
  set n0 [array size inset]
  for {set pass 0} {$pass < 4} {incr pass} {
    set add {}
    foreach nm [array names inset] { set i $inset($nm)
      foreach it [$i getITerms] { if {![$it isInputSignal] || [$it getNet] eq "NULL"} continue
        set net [$it getNet]; if {[$net getSigType] ne "SIGNAL" || [$net getITermCount] > 40} continue
        foreach d [$net getITerms] { if {![$d isOutputSignal]} continue
          set di [$d getInst]; if {[info exists inset([$di getName])] || [rb_is_seq $di]} continue
          # every output of di must feed only members
          set ok 1
          foreach o [$di getITerms] { if {![$o isOutputSignal] || [$o getNet] eq "NULL"} continue
            if {[[$o getNet] getITermCount] > 200} { set ok 0; break }
            foreach s [[$o getNet] getITerms] { if {[$s isInputSignal] && ![info exists inset([[$s getInst] getName])]} { set ok 0; break } }
            if {!$ok} break }
          if {$ok} { lappend add $di } } } }
    if {![llength $add]} break
    foreach di $add { set inset([$di getName]) $di }
  }
  set area 0.0
  foreach nm [array names inset] { set b [$inset($nm) getBBox]; set area [expr {$area + double([$b getDX])*[$b getDY]/($rb_dbu*$rb_dbu)}] }
  set farea [expr {($x1-$x0)*($y1-$y0)}]
  puts [format "OT_RB group %s named %d members %d cell area %.0f um2 fence %.0f um2 (%.1f %%)" $gname $n0 [array size inset] $area $farea [expr {100.0*$area/$farea}]]
  if {[info exists ::env(OT_RB_DRY)] && $::env(OT_RB_DRY)} continue
  set r [odb::dbRegion_create $rb_blk "rb_$gname"]
  odb::dbBox_create $r [expr {int($x0*$rb_dbu)}] [expr {int($y0*$rb_dbu)}] [expr {int($x1*$rb_dbu)}] [expr {int($y1*$rb_dbu)}]
  set grp [odb::dbGroup_create $rb_blk "rbg_$gname"]
  $grp setType PHYSICAL_CLUSTER
  $r addGroup $grp
  foreach nm [array names inset] { $grp addInst $inset($nm) }
}
}
