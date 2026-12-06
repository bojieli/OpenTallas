read_db /seed/4_cts.odb
source /scripts/geometry_procs.tcl
set b [ord::get_db_block]
set m [[ord::get_db] findMaster BUFx12f_ASAP7_75t_SL]
proc terminal {path} {
    global b
    set pos [string last / $path]
    set name [string range $path 0 [expr {$pos-1}]]
    set i [$b findInst $name]
    if {$i eq "NULL"} {set i [$b findInst [string map [list "\[" "\\\[" "\]" "\\\]"] $name]]}
    if {$i eq "NULL"} {error "missing $name"}
    return [$i findITerm [string range $path [expr {$pos+1}] end]]
}
set fd [open /seed/wires.tsv];set lines [split [string trim [read $fd]] \n];close $fd
set moved {};set index 0
foreach line $lines {
    set cols [split $line \t]
    set src [terminal [lindex $cols 0]];set dst [terminal [lindex $cols 1]]
    if {[$src getNet] ne [$dst getNet] || [[$src getMTerm] getIoType] ne "OUTPUT" || [[$dst getMTerm] getIoType] ne "INPUT"} {error "wrong data arc $line"}
    set net [$src getNet]
    if {[$net getSigType] ne "SIGNAL" || [llength [$net getBTerms]] || [llength [$net getITerms]]>2} {puts "preserved branched [lindex $cols 1]";continue}
    foreach xy [lrange $cols 4 end] {
        lassign [split $xy ,] x y
        set name kvpc_wire_[incr index]
        set cell [odb::dbInst_create $b $m $name]
        set next [odb::dbNet_create $b ${name}_Y]
        $cell setLocation $x $y; $cell setPlacementStatus PLACED
        [$cell findITerm A] connect $net
        [$cell findITerm Y] connect $next
        set net $next
        dict set moved [$cell getId] 1
    }
    $dst connect $net
}
if {!$index} {error "no eligible long wires"}
puts "WIRES added $index repeaters"
set fixed {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $moved [$i getId]]} {
        $i setPlacementStatus FIRM; lappend fixed $i
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $fixed {$i setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all kvpc_wires
ot_pg_require_bound kvpc_wires
write_db /out/split.odb
