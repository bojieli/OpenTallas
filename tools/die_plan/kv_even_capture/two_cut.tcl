# Plan two rising-edge input ranks on the measured RCX distribution tree.
# The same stage may be shared only on the same source in the same 24 um bin.
set cuts {}
set cut_number {}
set originals {}
set inputs 0
set next_id 0
set stage_times {760.0 1140.0}
foreach port [$b getBTerms] {
    if {[$port getIoType] ne "INPUT" || [$port getName] in $clocks || [$port getSigType] in {POWER GROUND}} continue
    set bb [$port getBBox]
    set root [$port getNet]
    if {[llength [$root getBTerms]]!=1} {error "port alias at [$port getName]"}
    set todo [list [list $root [$bb xMin] [$bb yMin] 416.6 0]]
    set seen {}
    incr inputs
    while {[llength $todo]} {
        lassign [lindex $todo end] net x y start num
        set todo [lreplace $todo end end]
        if {[dict exists $seen $net]} {error "loop in [$port getName]"}
        dict set seen $net 1
        foreach p [$net getITerms] {
            if {[$p getIoType] ne "INPUT" || [$p getSigType] in {POWER GROUND}} continue
            set inst [$p getInst]
            lassign [$inst getLocation] tx ty
            if {[[$inst getMaster] isBlock]} {
                lassign [$p getAvgXY] ok tx ty
                if {!$ok} {error "missing macro pin floorplan"}
            }
            set terminal "[$inst getName]/[[$p getMTerm] getName]"
            set arrival [dict get $arrivals $terminal]
            set next [downstream $p]
            set last [expr {$next eq "" || [llength [$next getBTerms]]}]
            set ref $net
            set done $num
            set fraction 0.0
            while {$done<2} {
                set goal [lindex $stage_times $done]
                if {!$last && $arrival<$goal} break
                if {$arrival>=$goal} {
                    set portion [expr {min(0.95,max($fraction,($goal-$start)/max(1.,$arrival-$start)))}]
                } else {
                    set portion [expr {$fraction+(1.0-$fraction)/(3-$done)}]
                }
                lassign [legal [expr {$x+($tx-$x)*$portion}] [expr {$y+($ty-$y)*$portion}]] fx fy
                incr done
                set key [list $ref $done [expr {$fx/24000}] [expr {$fy/24000}]]
                if {![dict exists $cut_number $key]} {
                    dict set cut_number $key [incr next_id]
                    dict set cuts $key [list [list "" $fx $fy]]
                }
                set ref "rank:[dict get $cut_number $key]"
                set fraction $portion
            }
            if {$done>$num} {
                if {[dict exists $originals $p]} {error "repeated cut at $terminal"}
                dict set originals $p $net
                dict lappend cuts $key [list $p $fx $fy]
            }
            if {$last} {
                if {$done!=2} {error "incomplete ranks at $terminal"}
            } else {
                lappend todo [list $next $tx $ty $arrival $done]
            }
        }
    }
}
puts "TWO_RANK RCX threshold_ps=$stage_times input_ports=$inputs register_groups=$next_id"
