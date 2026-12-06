read_db /work/input.odb
set block [ord::get_db_block]
proc signal_pin {inst direction} {
    set pins {}
    foreach p [$inst getITerms] {
        if {[$p getSigType] ni {POWER GROUND} && [$p getIoType] eq $direction} {
            lappend pins $p
        }
    }
    if {[llength $pins] == 1} {return [lindex $pins 0]}
    error "expected a single $direction on [$inst getName]"
}
proc driver {net} {
    foreach p [$net getITerms] {
        if {[$p getIoType] eq "OUTPUT"} {return [$p getInst]}
    }
    return NULL
}
proc clock_root {net} {
    for {set level 0} {$level < 40} {incr level} {
        if {[llength [$net getBTerms]] == 1} {return [[lindex [$net getBTerms] 0] getName]}
        set buf [driver $net]
        if {$buf eq "NULL" || ![regexp {^(BUF|HB)} [[$buf getMaster] getName]]} {return ""}
        set net [[signal_pin $buf INPUT] getNet]
    }
    error "clock depth exceeded"
}
set donors {}
set arrivals {}
set profile [open /work/input-arrivals.tsv]
while {[gets $profile row] >= 0} {
    lassign [split $row "\t"] name arrival
    dict set arrivals $name $arrival
}
close $profile
set clkbuf [[ord::get_db] findMaster BUFx16f_ASAP7_75t_R]
set banknets {}
set banksizes {}
set nbank 0
set instances {}
set macros 0
foreach inst [$block getInsts] {
    set name [$inst getName]
    dict set instances [string map {\\ ""} $name] $inst
    set m [$inst getMaster]
    if {[$m isBlock]} {
        if {![regexp {kv3_head_eighth_(e[026])$} [$m getName] -> suffix] ||
            [[$m getLib] getName] ne "gate_$suffix"} {error "ungated macro $name"}
        incr macros
    }
    if {![string match clkbuf_leaf_* $name]} continue
    set net [[signal_pin $inst OUTPUT] getNet]
    set root [clock_root $net]
    if {$root ne ""} {
        set parent [[signal_pin $inst INPUT] getNet]
        set source [driver $parent]
        if {$source ne "NULL"} {dict set donors $root $parent [$source getLocation]}
    }
}
if {$macros != 4} {error "found $macros hard children"}
set moved 0
set copies 0
set loads {}
proc near_clock {branches x y} {
    set best Inf
    set result {}
    dict for {net loc} $branches {
        lassign $loc dx dy
        set dist [expr {abs($dx-$x)+abs($dy-$y)}]
        if {$dist<$best} {set best $dist; set result [list $net $dist]}
    }
    return $result
}
set report [open /work/moved.tsv w]
set f [open /work/baseline.tsv r]
while {[gets $f line] >= 0} {
    lassign [split $line "\t"] slack endpoint start
    if {$slack > 25 || ![string match a_bt_i* $start] || ![string match lkf_*/D $endpoint]} continue
    set inst [dict get $instances [string range $endpoint 0 end-2]]
    set d [$inst findITerm D]
    set q [$inst findITerm QN]
    set clk [$inst findITerm CLK]
    set oldclk [$clk getNet]
    set root [clock_root $oldclk]
    if {$root eq "" || ![dict exists $donors $root]} continue
    lassign [$inst getLocation] x y
    set net [$d getNet]
    set da [dict get $arrivals "[$inst getName]/D"]
    set chain {}
    set best {}
    set score Inf
    for {set n 0} {$n < 10} {incr n} {
        set buf [driver $net]
        if {$buf eq "NULL" || ![string match BUF* [[$buf getMaster] getName]]} break
        lassign [$buf getLocation] bx by
        lappend chain $buf
        set dist [expr {abs($x-$bx)+abs($y-$by)}]
        set before "[$buf getName]/[[[signal_pin $buf INPUT] getMTerm] getName]"
        if {![dict exists $arrivals $before]} break
        set saved [expr {$da-[dict get $arrivals $before]-30}]
        lassign [near_clock [dict get $donors $root] $bx $by] parent ckdist
        if {$ckdist<=160000 && $saved>40 && $dist<=340000} {
            # Prefer the nearest useful register cut with 45 ps predicted input margin.
            set missing [expr {max(0,45-$slack-$saved)}]
            set cost [expr {$dist+0.4*$ckdist+2500*$missing}]
            if {$cost<$score} {
                set score $cost
                set best [list $net $bx $by [lreverse [lrange $chain 0 end-1]] $parent]
            }
        }
        set net [[signal_pin $buf INPUT] getNet]
    }
    if {![llength $best]} continue
    lassign $best net bx by tail parent
    set key [list $parent [expr {$bx/32000}] [expr {$by/32000}]]
    if {![dict exists $banksizes $key] || [dict get $banksizes $key]>=10} {
        incr nbank
        set driver [odb::dbInst_create $block $clkbuf retclk_$nbank]
        $driver setPlacementStatus PLACED
        $driver setLocation $bx $by
        set newclk [odb::dbNet_create $block retclknet_$nbank]
        $newclk setSigType CLOCK
        [$driver findITerm A] connect $parent
        [$driver findITerm Y] connect $newclk
        dict set banknets $key $newclk
        dict set banksizes $key 0
    }
    dict incr banksizes $key
    set newclk [dict get $banknets $key]
    set out [$q getNet]
    incr moved
    $d connect $net
    $clk connect $newclk
    $inst setPlacementStatus PLACED
    $inst setLocation $bx $by
    # Recreate only the non-inverting buffer suffix on the registered side.
    # Existing branches of the original broadcast tree still carry unregistered data.
    set launch [odb::dbInst_create $block $clkbuf retlaunch_$moved]
    $launch setLocation $bx $by
    $launch setPlacementStatus PLACED
    set local [odb::dbNet_create $block retlaunchwire_$moved]
    $q connect $local
    [$launch findITerm A] connect $local
    set prev [$launch findITerm Y]
    foreach src $tail {
        incr copies
        set buf [odb::dbInst_create $block [$src getMaster] "retbuf_$copies"]
        $buf setLocation {*}[$src getLocation]
        $buf setPlacementStatus PLACED
        set mid [odb::dbNet_create $block "retwire_$copies"]
        $prev connect $mid
        [signal_pin $buf INPUT] connect $mid
        set prev [signal_pin $buf OUTPUT]
    }
    $prev connect $out
    puts $report "$endpoint\t$start\t$slack\t$x\t$y\t$bx\t$by\t$root\t[$newclk getName]\t[llength $tail]"
}
close $f
close $report
if {!$moved} {error "no registers moved"}
puts "RETIMED registers=$moved cloned_buffers=$copies new_clock_leaves=$nbank"
detailed_placement -max_displacement {200 60}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all capture
ot_pg_require_bound capture
write_db /work/cor.odb
