source /work/face_flops_release.tcl
proc z_emit_rect {f tag b} {
    puts $f "$tag [$b xMin] [$b yMin] [$b xMax] [$b yMax]"
}
proc z_preseat {} {
    set b [ord::get_db_block]
    set f [open /work/seat.in w]
    foreach r [$b getRows] {
        lassign [$r getOrigin] x y
        set s [$r getSite]
        puts $f "R $x $y [$r getSpacing] [$r getSiteCount] [$s getHeight] [$r getOrient]"
    }
    foreach a [$b getBlockages] {
        if {![catch {$a isSoft} soft] && $soft} continue
        z_emit_rect $f F [$a getBBox]
    }
    set objs {}
    foreach i [$b getInsts] {
        set m [$i getMaster]
        if {[$m isBlock] || [$i getPlacementStatus] in {FIRM LOCKED COVER}} {
            z_emit_rect $f F [$i getBBox]
            continue
        }
        lassign [$i getLocation] x y
        puts $f "C $x $y [$m getWidth] [$m getHeight]"
        lappend objs $i
    }
    close $f
    puts "PRESEAT collected [llength $objs] movable instances"
    puts [exec /work/seat /work/seat.in /work/seat.out]
    set f [open /work/seat.out r]
    set n 0
    while {[gets $f line] >= 0} {
        lassign $line id x y orient
        set i [lindex $objs $id]
        $i setOrient $orient
        $i setLocation $x $y
        $i setPlacementStatus PLACED
        incr n
    }
    close $f
    puts "PRESEAT applied $n positions"
}
z_preseat
