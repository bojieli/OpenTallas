set b [ord::get_db_block]
set hb [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$hb eq "NULL"} {error "missing HB4"}
set f [open /work/signoff/ff/ep_ff.tsv]
gets $f
set k 0
while {[gets $f row] >= 0} {
    lassign [split $row "\t"] endpoint port kind ekind slack
    set bt [$b findBTerm $port]
    if {$bt eq "NULL"} {error "missing port $port"}
    set old [$bt getNet]
    set loads [$old getITerms]
    if {![llength $loads]} {error "no load $port"}
    foreach load $loads {if {![$load isInputSignal]} {error "unexpected driver $port"}}
    set near [[[lindex $loads 0] getInst] getBBox]
    set net $old
    for {set n 0} {$n < $stages} {incr n} {
        set i [odb::dbInst_create $b $hb cdx_hold_${k}_$n]
        $i setOrigin [$near xMin] [$near yMin]
        $i setPlacementStatus PLACED
        [$i findITerm A] connect $net
        set net [odb::dbNet_create $b cdx_hold_n_${k}_$n]
        [$i findITerm Y] connect $net
    }
    if {$stages} {
        foreach load $loads {$load disconnect; $load connect $net}
    }
    incr k
}
close $f
if {$k != 777} {error "expected 777 ports, processed $k"}
puts "INSERTED [expr {$k * $stages}]"
set_wire_rc -signal -layer M3
set_wire_rc -clock -layer M5
estimate_parasitics -placement
