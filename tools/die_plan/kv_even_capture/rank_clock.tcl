# Build private clock subtrees for the added rank. The native data and macro
# clocks keep their original topology and see only one extra buffer per tap.
foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/rank.odb
read_sdc /work/constraint.sdc
source /work/setRC_rcx.tcl
set b [ord::get_db_block]
set bm [[ord::get_db] findMaster BUFx16f_ASAP7_75t_R]
set roots {}
set names {}
foreach tap {clk clk_t1 clk_t2 clk_t3} {
    set bt [$b findBTerm $tap]
    set box [$bt getBBox]
    set x [$box xMin]
    set y [$box yMin]
    set driver [odb::dbInst_create $b $bm rankroot_$tap]
    $driver setLocation $x $y
    $driver setPlacementStatus PLACED
    set net [odb::dbNet_create $b ranktree_$tap]
    $net setSigType CLOCK
    [$driver findITerm A] connect [$bt getNet]
    [$driver findITerm Y] connect $net
    lappend roots [list $net $x $y]
    lappend names [$net getName]
}
set moved 0
set obsolete {}
foreach inst [$b getInsts] {
    if {[string match ingress_clock_* [$inst getName]]} {lappend obsolete $inst; continue}
    if {![string match ingress_ff_* [$inst getName]]} continue
    lassign [$inst getLocation] x y
    set best Inf
    foreach root $roots {
        lassign $root net px py
        set dist [expr {abs($x-$px)+abs($y-$py)}]
        if {$dist<$best} {set chosen $net; set best $dist}
    }
    [$inst findITerm CLK] connect $chosen
    incr moved
}
if {$moved==0} {error "no input rank found"}
foreach old $obsolete {
    set n [[$old findITerm Y] getNet]
    if {[llength [$n getITerms]]!=1 || [llength [$n getBTerms]]} {error "a clock branch still has sinks"}
    odb::dbInst_destroy $old
    odb::dbNet_destroy $n
}
detailed_placement
clock_tree_synthesis -clk_nets $names -root_buf BUFx24_ASAP7_75t_R \
    -buf_list {BUFx12f_ASAP7_75t_R BUFx16f_ASAP7_75t_R BUFx24_ASAP7_75t_R} \
    -sink_clustering_enable -sink_clustering_size 16 -sink_clustering_max_diameter 65 \
    -obstruction_aware -dont_use_dummy_load
detailed_placement -max_displacement {200 60}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all rankclock
ot_pg_require_bound rankclock
set counts {}
foreach root $roots {
    set pending [list [lindex $root 0]]
    set seen {}
    set n 0
    while {[llength $pending]} {
        set net [lindex $pending end]
        set pending [lreplace $pending end end]
        if {[dict exists $seen $net]} {error "clock loop"}
        dict set seen $net 1
        foreach t [$net getITerms] {
            if {[$t getIoType] ne "INPUT"} continue
            set inst [$t getInst]
            if {[string match ingress_ff_* [$inst getName]]} {incr n; continue}
            if {![string match BUF* [[$inst getMaster] getName]]} {error "unexpected rank clock sink [$inst getName]"}
            lappend pending [[$inst findITerm Y] getNet]
        }
    }
    if {[dict size $seen]<2 || !$n} {error "native CTS did not build a rank tree"}
    lappend counts $n
}
if {[tcl::mathop::+ {*}$counts] != $moved} {error "lost rank clock sinks"}
puts "RANK_CLOCK flops=$moved sinks_per_tree=$counts"
write_db /work/cor.odb
