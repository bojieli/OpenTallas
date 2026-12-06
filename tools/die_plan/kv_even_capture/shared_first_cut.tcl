# First register shared at each input port. Place the second register on
# each branch around its routed delay midpoint, or before an early endpoint.
proc kv_port_landing {port slot} {
    global b unit
    set box [$port getBBox]
    set die [$b getDieArea]
    set x [expr {([$box xMin] + [$box xMax]) / 2}]
    set y [expr {([$box yMin] + [$box yMax]) / 2}]
    set distance [list [expr {$x - [$die xMin]}] [expr {[$die xMax] - $x}] \
                      [expr {$y - [$die yMin]}] [expr {[$die yMax] - $y}]]
    set closest [lindex [lsort -integer $distance] 0]
    set inset [expr {(8 + 4 * ($slot % 6)) * $unit}]
    switch [lsearch -exact $distance $closest] {
        0 {incr x $inset}
        1 {incr x -$inset}
        2 {incr y $inset}
        3 {incr y -$inset}
    }
    return [legal $x $y]
}

set cuts {}
set cut_number {}
set originals {}
set inputs 0
set next_id 0
set goal 950.0
foreach port [$b getBTerms] {
    if {[$port getIoType] ne "INPUT" || [$port getName] in $clocks || [$port getSigType] in {POWER GROUND}} continue
    set root [$port getNet]
    if {$root eq "NULL" || [llength [$root getBTerms]] != 1} {error "unexpected input binding at [$port getName]"}
    set box [$port getBBox]
    lassign [kv_port_landing $port $inputs] fx fy
    set first_key [list $root 1]
    set first_id [incr next_id]
    dict set cuts $first_key [list [list "" $fx $fy]]
    dict set cut_number $first_key $first_id
    set todo [list [list $root [$box xMin] [$box yMin] 416.6]]
    set seen {}
    incr inputs
    while {[llength $todo]} {
        lassign [lindex $todo end] net x y start
        set todo [lreplace $todo end end]
        if {[dict exists $seen $net]} {error "loop in input tree [$port getName]"}
        dict set seen $net 1
        foreach p [$net getITerms] {
            if {[$p getIoType] ne "INPUT" || [$p getSigType] in {POWER GROUND}} continue
            set inst [$p getInst]
            lassign [$inst getLocation] tx ty
            if {[[$inst getMaster] isBlock]} {
                lassign [$p getAvgXY] ok tx ty
                if {!$ok} {error "missing macro pin coordinate"}
            }
            set terminal "[$inst getName]/[[$p getMTerm] getName]"
            set arrival [dict get $arrivals $terminal]
            set next [downstream $p]
            set last [expr {$next eq "" || [llength [$next getBTerms]]}]
            if {!$last && $arrival < $goal} {
                lappend todo [list $next $tx $ty $arrival]
                if {$net ne $root} continue
                set key $first_key
            } else {
                set fraction [expr {$arrival < $goal ? 0.60
                    : min(0.95, max(0.05, ($goal - $start) / max(1.0, $arrival - $start)))}]
                lassign [legal [expr {$x + ($tx - $x) * $fraction}] \
                               [expr {$y + ($ty - $y) * $fraction}]] sx sy
                set source [expr {$net eq $root ? "rank:$first_id" : $net}]
                set key [list $source 2 [expr {$sx / (24 * $unit)}] [expr {$sy / (24 * $unit)}]]
                if {![dict exists $cut_number $key]} {
                    dict set cut_number $key [incr next_id]
                    dict set cuts $key [list [list "" $sx $sy]]
                }
            }
            if {[dict exists $originals $p]} {error "multiple cuts at $terminal"}
            dict set originals $p $net
            dict lappend cuts $key [list $p]
        }
    }
}
puts "SHARED_INPUT_RANK first=$inputs second=[expr {$next_id - $inputs}] total=$next_id rcx_goal_ps=$goal"
