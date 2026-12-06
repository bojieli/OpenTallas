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
