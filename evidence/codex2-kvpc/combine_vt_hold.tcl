read_db /seed/4_cts.odb
source /scripts/geometry_procs.tcl
set b [ord::get_db_block]
set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$master eq "NULL"} {error "missing native hold buffer"}
set vt [open /seed/vt.tsv];set changes [split [string trim [read $vt]] \n]; close $vt
set ns 0
foreach line $changes {
    lassign [split $line \t] name before after
    set inst [$b findInst $name]
    if {$inst eq "NULL"} {puts "VT previously pruned $name";continue}
    set origin [$inst getMaster]
    set next [[ord::get_db] findMaster $after]
    if {[$origin getName] ne $before || $next eq "NULL" || [$origin getWidth]!=[$next getWidth] || [$origin getHeight]!=[$next getHeight]} {error "VT identity differs on $name"}
    if {![$inst swapMaster $next]} {error "VT swap failed on $name"}
    incr ns
}
puts "VERIFIED_VT applied $ns"
set new {}
set endpoints {}
set fd [open /seed/negative.tsv]; set lines [split [string trim [read $fd]] \n]; close $fd
foreach line $lines {
    lassign [split $line \t] slack launch to
    if {![dict exists $endpoints $to] || $slack<[dict get $endpoints $to]} {dict set endpoints $to $slack}
}
set ne 0
dict for {to slack} $endpoints {
    set cut [string last / $to]
    set name [string range $to 0 [expr {$cut-1}]]
    set pin [string range $to [expr {$cut+1}] end]
    set inst [$b findInst $name]
    if {$inst eq "NULL"} {set inst [$b findInst [string map [list "\[" "\\\[" "\]" "\\\]"] $name]]}
    if {$inst eq "NULL"} {error "missing FF endpoint $to"}
    set sink [$inst findITerm $pin]
    if {$sink eq "NULL" || [[$sink getMTerm] getIoType] ne "INPUT" || [[$sink getNet] getSigType] ne "SIGNAL"} {error "invalid FF endpoint $to"}
    lassign [center $sink] x y
    set wire [$sink getNet]
    set count [expr {int(ceil((9.0-$slack)/30.0))}]
    for {set j 0} {$j<$count} {incr j} {
        set nm kvpc_internal_hold_${ne}_$j
        set cell [odb::dbInst_create $b $master $nm]
        set net [odb::dbNet_create $b ${nm}_Y]
        [$cell findITerm A] connect $wire
        [$cell findITerm Y] connect $net
        $cell setLocation [expr {$x-600*($count-$j)}] $y
        $cell setPlacementStatus PLACED
        dict set new [$cell getId] 1
        set wire $net
    }
    $sink connect $wire
    incr ne
}
puts "HOLD padded $ne unique internal endpoints with [dict size $new] positive-delay cells"
set fixed {}
foreach inst [$b getInsts] {
    if {[$inst getPlacementStatus] eq "PLACED" && ![dict exists $new [$inst getId]]} {
        $inst setPlacementStatus FIRM
        lappend fixed $inst
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach inst $fixed {$inst setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all kvpc_hold
ot_pg_require_bound kvpc_hold
write_db /out/split.odb
