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
    if {$root ne ""} {dict lappend donors $root [list $net {*}[$inst getLocation]]}
}
if {$macros != 4} {error "found $macros hard children"}
set moved 0
set copies 0
set loads {}
set report [open /work/moved.tsv w]
set f [open /work/baseline.tsv r]
while {[gets $f line] >= 0} {
    lassign [split $line "\t"] slack endpoint start
    if {$slack > 40 || ![string match a_bt_i* $start] || ![string match lkf_*/D $endpoint]} continue
    set inst [dict get $instances [string range $endpoint 0 end-2]]
    set d [$inst findITerm D]
    set q [$inst findITerm QN]
    set clk [$inst findITerm CLK]
    set oldclk [$clk getNet]
    set root [clock_root $oldclk]
    if {$root eq "" || ![dict exists $donors $root]} continue
    lassign [$inst getLocation] x y
    set net [$d getNet]
    set chain {}
    set best {}
    set score Inf
    for {set n 0} {$n < 10} {incr n} {
        set buf [driver $net]
        if {$buf eq "NULL" || ![string match BUF* [[$buf getMaster] getName]]} break
        lassign [$buf getLocation] bx by
        lappend chain $buf
        set dist [expr {abs($x-$bx)+abs($y-$by)}]
        set cost [expr {abs($dist-230000)}]
        if {$dist >= 90000 && $dist <= 350000 && $cost < $score} {
            set score $cost
            set best [list $net $bx $by [lreverse [lrange $chain 0 end-1]]]
        }
        set net [[signal_pin $buf INPUT] getNet]
    }
    if {![llength $best]} continue
    lassign $best net bx by tail
    set nearest Inf
    set newclk ""
    foreach donor [dict get $donors $root] {
        lassign $donor leaf dx dy
        if {![dict exists $loads $leaf]} {dict set loads $leaf [expr {[llength [$leaf getITerms]]-1}]}
        set used [dict get $loads $leaf]
        if {$used >= 16} continue
        set cost [expr {abs($bx-$dx)+abs($by-$dy)+3000*$used}]
        if {$cost < $nearest} {set nearest $cost; set newclk $leaf}
    }
    if {$newclk eq ""} continue
    dict incr loads $newclk
    set out [$q getNet]
    incr moved
    $d connect $net
    $clk connect $newclk
    $inst setPlacementStatus PLACED
    $inst setLocation $bx $by
    # Recreate only the non-inverting buffer suffix on the registered side.
    # Existing branches of the original broadcast tree still carry unregistered data.
    set prev $q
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
puts "RETIMED registers=$moved cloned_buffers=$copies"
detailed_placement -max_displacement {200 60}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all capture
ot_pg_require_bound capture
write_db /work/cor.odb
