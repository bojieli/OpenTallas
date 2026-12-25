# Experimental starting positions only. Must still run detailed_placement and check_placement.
namespace eval ot_unstick {}
proc ot_unstick::spread {blk targets} {
  if {![dict size $targets]} return
  if {[llength [$blk getRegions]] || [llength [$blk getGroups]]} {
    error "OT_DPL_SPREAD does not support regions/groups"
  }
  set fd [file tempfile input]
  set out [file tempfile output]
  close $out
  try {
    foreach r [$blk getRows] {
      set s [$r getSite]
      if {[$s getClass] ne "CORE"} continue
      if {[$r getDirection] ne "HORIZONTAL" || [$r getSpacing] != [$s getWidth] || [$r getOrient] ni {R0 MX}} {
        error "OT_DPL_SPREAD requires dense horizontal R0/MX rows"
      }
      puts $fd "R [$r getOrigin] [$r getSiteCount] [$s getWidth] [$s getHeight] [$s getName]"
    }
    foreach bl [$blk getBlockages] {
      if {[$bl isSoft]} continue
      set b [$bl getBBox]
      puts $fd "B [$b xMin] [$b yMin] [$b xMax] [$b yMax]"
    }
    set movable {}
    foreach i [$blk getInsts] {
      set b [$i getBBox]
      set rect "[$b xMin] [$b yMin] [$b xMax] [$b yMax]"
      if {[dict exists $targets $i]} {
        set site [[$i getMaster] getSite]
        if {$site eq "NULL" || [$i getOrient] ni {R0 MX MY R180}} {
          error "OT_DPL_SPREAD unsupported master or orientation"
        }
        puts $fd "M $rect [$site getName]"
        lappend movable $i
      } else {
        puts $fd "B $rect"
      }
    }
    close $fd
    set helper [binary decode base64 {@PYTHON@}]
    puts [exec python3 -I -c $helper $input $output]
    set stream [open $output r]
    set coords [split [string trim [read $stream]] "\n"]
    close $stream
    if {[llength $coords] != [dict size $targets]} {error "OT_DPL_SPREAD incomplete"}
    foreach i $movable xy $coords { if {$xy ne "keep"} { $i setLocation {*}$xy } }
  } finally {
    catch {close $fd}
    file delete -force $input $output
  }
}
