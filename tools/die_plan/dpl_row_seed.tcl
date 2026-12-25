# Starting locations only. Preserve every group, placement status and fixed shape.
namespace eval ot_unstick {}
proc ot_unstick::rectangle {f tag b {suffix {}}} {
  puts $f "$tag [$b xMin] [$b yMin] [$b xMax] [$b yMax] $suffix"
}

proc ot_unstick::collect_rows {blk f {eligible {}}} {
  set regions [$blk getRegions]
  if {[llength $regions] > 1} {error "OT_DPL_ROW_SEED supports at most one fence"}
  set members {}
  set groups {}
  set fence {}
  foreach r $regions {
    set fence [$r getBoundaries]
    if {[llength $fence] != 1 || ![llength [$r getGroups]]} {
      error "OT_DPL_ROW_SEED requires one rectangular fenced group region"
    }
    foreach g [$r getGroups] {
      lappend groups [$g getName]
      foreach i [$g getInsts] {dict set members [$i getName] 1}
    }
  }
  set all {}
  foreach g [$blk getGroups] {lappend all [$g getName]}
  if {[lsort $groups] ne [lsort $all]} {error "OT_DPL_ROW_SEED unsupported non-region groups"}
  set site {}
  foreach r [$blk getRows] {
    set s [$r getSite]
    if {[$s getClass] ne "CORE"} continue
    if {$site eq {}} {
      set site [$s getName]
      puts $f "G [$s getWidth] [$s getHeight] [expr {400 * [$blk getDbUnitsPerMicron]}]"
      foreach rect $fence {rectangle $f F $rect}
    }
    if {[$s getName] ne $site || [$r getDirection] ne "HORIZONTAL" ||
        [$r getSpacing] != [$s getWidth] || [$r getOrient] ni {R0 MX}} {
      error "OT_DPL_ROW_SEED requires one dense horizontal CORE grid"
    }
    rectangle $f R [$r getBBox]
  }
  foreach b [$blk getBlockages] {
    if {![$b isSoft]} {rectangle $f B [$b getBBox]}
  }
  set movable {}
  foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] in {PLACED SUGGESTED} && ($eligible eq {} || [$eligible $i])} {
      set master [$i getMaster]
      set s [$master getSite]
      if {[$master isBlock] || $s eq "NULL" || [$s getName] ne $site || [$i getOrient] ni {R0 MX MY R180}} {
        error "OT_DPL_ROW_SEED unsupported movable [$i getName]"
      }
      lappend movable $i
    } else {
      rectangle $f B [$i getBBox]
    }
  }
  foreach i $movable {
    rectangle $f M [$i getBBox] [dict exists $members [$i getName]]
  }
  return $movable
}

proc ot_unstick::seed_rows {blk {eligible {}}} {
  set f [file tempfile input]
  set out [file tempfile output]
  close $out
  try {
    set movable [collect_rows $blk $f $eligible]
    close $f
    if {![llength $movable]} {return}
    set helper [binary decode base64 {@PYTHON@}]
    exec python3 -I -c $helper $input $output
    set f [open $output r]
    set positions [split [string trim [read $f]] "\n"]
    if {[llength $positions] != [llength $movable]} {error "OT_DPL_ROW_SEED incomplete result"}
    set count 0
    foreach i $movable p $positions {
      if {[$i getLocation] ne $p} {
        $i setLocation {*}$p
        incr count
      }
    }
    puts "OT_DPL_ROW_SEED moved $count of [llength $movable] movable cells before legalization"
  } finally {
    catch {close $f}
    file delete $input $output
  }
}

if {![info exists ::ot_unstick_cts_loading] &&
    (![info exists ::env(OT_DPL_UNSTICK)] || $::env(OT_DPL_UNSTICK) ne "0")} {
  ot_unstick::seed_rows [ord::get_db_block]
}
