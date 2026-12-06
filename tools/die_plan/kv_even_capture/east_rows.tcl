# Extend or shrink the two row fragments beside a shifted macro.
# Keep the existing row orientations and the original endcap clearance.
proc kv_shift_macro_row_edges {block box delta margin} {
    set lx [$box xMin]
    set rx [$box xMax]
    set lo [expr {[$box yMin] - $margin}]
    set hi [expr {[$box yMax] + $margin}]
    set left 0
    set right 0
    set shortened_rows {}
    foreach row [$block getRows] {
        set bb [$row getBBox]
        if {[$bb yMin] >= $hi || [$bb yMax] <= $lo} continue
        set left_edge [expr {[$bb xMax] <= $lx && $lx - [$bb xMax] <= $margin}]
        set right_edge [expr {[$bb xMin] >= $rx && [$bb xMin] - $rx <= $margin}]
        if {!$left_edge && !$right_edge} continue
        set site [$row getSite]
        set spacing [$row getSpacing]
        if {$spacing != [$site getWidth] || $delta % $spacing != 0} {
            error "macro translation is off the row site lattice"
        }
        set change [expr {$delta / $spacing}]
        set count [$row getSiteCount]
        set dir [$row getDirection]
        set orient [$row getOrient]
        set name [$row getName]
        lassign [$row getOrigin] x y
        if {$left_edge} {
            incr count -$change
            incr left
            dict set shortened_rows $name [list $x [expr {[$bb xMax] - $delta}]]
        } else {
            incr x -$delta
            incr count $change
            incr right
        }
        if {$count <= 0} {error "macro translation eliminates row fragment $name"}
        odb::dbRow_destroy $row
        odb::dbRow_create $block $name $site $x $y $orient $dir $count $spacing
    }
    if {$left < 800 || $right < 800 || $left != $right} {
        error "unexpected east-channel row fragments left=$left right=$right"
    }
    set caps 0
    set taps 0
    foreach inst [$block getInsts] {
        if {![regexp {^TAP_TAPCELL_(.+)_[0-9]+$} [$inst getName] -> row_name]} continue
        if {![dict exists $shortened_rows $row_name]} continue
        lassign [dict get $shortened_rows $row_name] row_left row_right
        set bb [$inst getBBox]
        if {[$bb xMax] <= $row_right} continue
        if {[$bb xMin] - $delta < $row_left || [$bb xMax] - $delta > $row_right} {
            error "cannot re-site tap [$inst getName] inside shifted row $row_name"
        }
        set status [$inst getPlacementStatus]
        lassign [$inst getLocation] x y
        $inst setPlacementStatus PLACED
        $inst setLocation [expr {$x - $delta}] $y
        $inst setPlacementStatus $status
        incr taps
    }
    foreach inst [$block getInsts] {
        set name [$inst getName]
        if {![string match PHY_EDGE_ROW_* $name]} continue
        set bb [$inst getBBox]
        if {[$bb yMin] >= $hi || [$bb yMax] <= $lo} continue
        set left_cap [expr {[string match *_Right_* $name] &&
            [$bb xMax] <= $lx && $lx - [$bb xMax] <= $margin}]
        set right_cap [expr {[string match *_Left_* $name] &&
            [$bb xMin] >= $rx && [$bb xMin] - $rx <= $margin}]
        if {!$left_cap && !$right_cap} continue
        set status [$inst getPlacementStatus]
        lassign [$inst getLocation] x y
        $inst setPlacementStatus PLACED
        $inst setLocation [expr {$x - $delta}] $y
        $inst setPlacementStatus $status
        incr caps
    }
    if {$caps != $left + $right} {error "expected one endcap per moved row boundary, saw $caps"}
    puts "EA_CHANNEL_ROWS left=$left right=$right moved_endcaps=$caps moved_taps=$taps"
}
