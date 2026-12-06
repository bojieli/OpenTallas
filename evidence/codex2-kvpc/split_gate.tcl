read_db /seed/4_cts.odb
set b [ord::get_db_block]
set db [ord::get_db]
set units [$b getDbUnitsPerMicron]
source /scripts/geometry_procs.tcl
set gate [$b findInst {u_bound.u_lrg_slg_8/_0_}]
set added {}
set obstacles {}
foreach i [$b getInsts] {
    if {[[$i getMaster] getType] eq "BLOCK"} {
        set box [$i getBBox]
        lappend obstacles [list [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
    }
}
# For each operand follow only non-inverting combinational repeaters.
# A tap in this tree can drive the same AND input without changing its value.
proc candidates {sink} {
    set net [$sink getNet]
    while {1} {
        set pin [driver $net]
        set cell [$pin getInst]
        if {![string match BUFx* [[$cell getMaster] getName]]} break
        set net [[$cell findITerm A] getNet]
    }
    set queue [list [list $pin 0.0]]
    set seen {}
    set result {}
    while {[llength $queue]} {
        lassign [lindex $queue end] out delay
        set queue [lreplace $queue end end]
        set wire [$out getNet]
        if {[dict exists $seen [$wire getId]]} continue
        dict set seen [$wire getId] 1
        lassign [center $out] x y
        set load [llength [$wire getITerms]]
        lappend result [list $wire $x $y [expr {$delay + min(40,2*$load)}]]
        foreach input [$wire getITerms] {
            set inst [$input getInst]
            if {[[$input getMTerm] getName] ne "A" || ![string match BUFx* [[$inst getMaster] getName]]} continue
            lassign [center $input] ix iy
            set len [expr {0.001*(abs($ix-$x)+abs($iy-$y))}]
            lappend queue [list [$inst findITerm Y] [expr {$delay+14+0.18*$len+0.0015*$len*$len+min(50,$load)}]]
        }
    }
    return $result
}
proc placeable {x y} {
    global obstacles
    foreach box $obstacles {
        lassign $box xl yl xh yh
        if {$x>$xl-3000 && $x<$xh+3000 && $y>$yl-3000 && $y<$yh+3000} {return 0}
    }
    return 1
}
proc legal_path {sx sy tx ty} {
    set dx [expr {$tx-$sx}]
    set dy [expr {$ty-$sy}]
    set length [expr {abs($dx)+abs($dy)}]
    set count [expr {max(1,int(ceil($length/70000.0)))}]
    set best 1e99
    # Half-way detours are useful when a direct line intersects a hard core.
    foreach mode {straight xy yx} {
        set coords {}
        set penalty 0
        for {set k 1} {$k<$count} {incr k} {
            set offset [expr {double($k)*$length/$count}]
            if {$mode eq "xy"} {
                set x [expr {$sx+min($offset,abs($dx))*($dx>=0?1:-1)}]
                set y [expr {$sy+max(0,$offset-abs($dx))*($dy>=0?1:-1)}]
            } elseif {$mode eq "yx"} {
                set y [expr {$sy+min($offset,abs($dy))*($dy>=0?1:-1)}]
                set x [expr {$sx+max(0,$offset-abs($dy))*($dx>=0?1:-1)}]
            } else {
                set x [expr {$sx+double($k)*$dx/$count}]
                set y [expr {$sy+double($k)*$dy/$count}]
            }
            if {![placeable $x $y]} {incr penalty 120}
            lappend coords [list [expr {int($x)}] [expr {int($y)}]]
        }
        if {$penalty<$best} {set best $penalty; set chosen $coords}
    }
    return [list $best $chosen]
}
proc new_cell {master name x y} {
    global b added
    set inst [odb::dbInst_create $b $master $name]
    $inst setLocation $x $y
    $inst setPlacementStatus PLACED
    dict set added [$inst getId] 1
    return $inst
}
proc feed {candidates cell pin_name prefix} {
    global b db
    lassign [center [$cell findITerm $pin_name]] tx ty
    set best 1e99
    foreach entry $candidates {
        lassign $entry wire x y delay
        lassign [legal_path $x $y $tx $ty] penalty coords
        set length [expr {0.001*(abs($x-$tx)+abs($y-$ty))}]
        set score [expr {$delay+0.59*$length+$penalty}]
        if {$score<$best} {
            set best $score
            set selected $wire
            set repeaters $coords
        }
    }
    puts "feed $prefix $pin_name donor [$selected getName] projected_cost $best repeaters [llength $repeaters]"
    set n 0
    foreach loc $repeaters {
        lassign $loc x y
        set name ${prefix}_${pin_name}_[incr n]
        set i [new_cell [$db findMaster BUFx12f_ASAP7_75t_SL] $name $x $y]
        set next [odb::dbNet_create $b ${name}_Y]
        [$i findITerm A] connect $selected
        [$i findITerm Y] connect $next
        set selected $next
    }
    [$cell findITerm $pin_name] connect $selected
}
set groups {}
foreach i [$b getInsts] {
    if {![string match {u_bound.u_lrg_slg_8/q*rtap_clk*} [$i getName]]} continue
    set d [$i findITerm D]
    set net [$d getNet]
    while {1} {
        set pin [driver $net]
        set predecessor [$pin getInst]
        if {![string match BUFx* [[$predecessor getMaster] getName]]} break
        set net [[$predecessor findITerm A] getNet]
    }
    if {![string match AND2x* [[$predecessor getMaster] getName]] || [[$pin getMTerm] getName] ne "Y"} {
        puts "preserved [$i getName] upstream [$predecessor getName] [[$predecessor getMaster] getName]"
        continue
    }
    lassign [center $d] x y
    if {$y<690000 && $x<850000} continue
    set group [list [$predecessor getName] [expr {round($x/80000.)}] [expr {round($y/80000.)}]]
    dict lappend groups $group $d
}
set idx 0
dict for {group sinks} $groups {
    set gate [$b findInst [lindex $group 0]]
    set ca [candidates [$gate findITerm A]]
    set cb [candidates [$gate findITerm B]]
    set xs 0; set ys 0
    foreach d $sinks {lassign [center $d] x y; incr xs $x; incr ys $y}
    set x [expr {$xs/[llength $sinks]}]
    set y [expr {$ys/[llength $sinks]}]
    set prefix kvpc_split_[incr idx]
    set inst [new_cell [$gate getMaster] $prefix $x $y]
    feed $ca $inst A $prefix
    feed $cb $inst B $prefix
    set out [odb::dbNet_create $b ${prefix}_Y]
    [$inst findITerm Y] connect $out
    foreach d $sinks {$d connect $out}
    puts "cluster $prefix $x $y [llength $sinks] sinks"
}
if {!$idx} {error "no distant SLG reset clone"}
if {[info exists ::env(KVPC_PORT)] && $::env(KVPC_PORT) eq "1"} {
    foreach term [$b getBTerms] {
        if {[string map {\\ {}} [$term getName]] ne {ri_kvpc0_f_rst_n[0]}} continue
        set original [$term getNet]
        set loads [$original getITerms]
        if {[llength [$original getBTerms]] != 1 || [llength $loads] < 2 || [$term getIoType] ne "INPUT"} {
            error "unexpected reset-port fanout"
        }
        set shape [lindex [[lindex [$term getBPins] 0] getBoxes] 0]
        set x [expr {([$shape xMin]+[$shape xMax])/2}]
        set y [expr {([$shape yMin]+[$shape yMax])/2}]
        set head [new_cell [$db findMaster BUFx12f_ASAP7_75t_SL] kvpc_reset_port $x $y]
        set branch [odb::dbNet_create $b kvpc_reset_port_Y]
        foreach load $loads {
            if {[[$load getMTerm] getIoType] ne "INPUT"} {error "unexpected reset-port driver"}
            $load connect $branch
        }
        [$head findITerm A] connect $original
        [$head findITerm Y] connect $branch
        puts "isolated [$term getName] original_sinks [llength $loads]"
    }
}
set fixed {}
foreach inst [$b getInsts] {
    if {![info exists ::env(KVPC_RELEGALIZE)] && [$inst getPlacementStatus] eq "PLACED" && ![dict exists $added [$inst getId]]} {
        $inst setPlacementStatus FIRM
        lappend fixed $inst
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach inst $fixed {$inst setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all kvpc_split
ot_pg_require_bound kvpc_split
write_db /out/split.odb
