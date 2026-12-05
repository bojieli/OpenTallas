# Reorder the bits of one landing stage among its existing, equivalent sites.
# The cost is the sum of pin displacements to its external data terminals.
source /work/libs.tcl
read_db /work/4_cts.odb
set blk [ord::get_db_block]
proc cost {points dx dy} {
    set total 0
    foreach {x y} $points {
        incr total [expr {abs($x-$dx)+abs($y-$dy)}]
    }
    return $total
}
set groups {}
foreach i [$blk getInsts] {
    set n [$i getName]
    if {![string match {*u_lpad_leafdn_i0.r*} $n] || [string first {r\[0\]} $n]<0} continue
    set points {}
    foreach t [$i getITerms] {
        set net [$t getNet]
        if {$net eq "NULL" || [$net getSigType] ne "SIGNAL"} continue
        if {[[$t getMTerm] getName] ni {D Q QN}} continue
        lassign [$t getAvgXY] ok x y
        if {!$ok} continue
        foreach peer [$net getITerms] {
            if {[[$peer getInst] getId] == [$i getId]} continue
            lassign [$peer getAvgXY] valid xx yy
            if {$valid} {lappend points [expr {$xx-$x}] [expr {$yy-$y}]}
        }
        foreach bt [$net getBTerms] {
            lassign [$bt getFirstPinLocation] valid xx yy
            if {$valid} {lappend points [expr {$xx-$x}] [expr {$yy-$y}]}
        }
    }
    if {![llength $points]} continue
    set id [$i getId]
    set inst($id) $i
    set targets($id) $points
    set start($id) [$i getLocation]
    set loc($id) $start($id)
    dict lappend groups [list [[$i getMaster] getName] [$i getOrient] [$i getPlacementStatus]] $id
}
if {![array exists inst]} {error "no first-stage landing cells matched"}
set gain 0
set swaps 0
dict for {key ids} $groups {
    set ids [lsort -integer $ids]
    for {set pass 0} {$pass < 4} {incr pass} {
        set changed 0
        foreach a $ids {
            lassign $loc($a) ax ay
            lassign $start($a) sx sy
            set ac [cost $targets($a) [expr {$ax-$sx}] [expr {$ay-$sy}]]
            set best 0
            foreach b $ids {
                if {$a==$b} continue
                lassign $loc($b) bx by
                lassign $start($b) tx ty
                set save [expr {$ac+[cost $targets($b) [expr {$bx-$tx}] [expr {$by-$ty}]]-[cost $targets($a) [expr {$bx-$sx}] [expr {$by-$sy}]]-[cost $targets($b) [expr {$ax-$tx}] [expr {$ay-$ty}]]}]
                if {$save>$best} {set best $save; set partner $b}
            }
            if {$best>0} {
                set loc($a) $loc($partner)
                set loc($partner) [list $ax $ay]
                incr gain $best
                incr swaps
                incr changed
            }
        }
        if {!$changed} break
    }
}
set f [open /out/landing.tsv w]
set moved 0
foreach id [lsort -integer [array names inst]] {
    if {$loc($id) eq $start($id)} continue
    set i $inst($id)
    set status [$i getPlacementStatus]
    $i setPlacementStatus PLACED
    $i setLocation {*}$loc($id)
    $i setPlacementStatus $status
    puts $f [join [list [$i getName] {*}$start($id) {*}$loc($id)] "\t"]
    incr moved
}
close $f
puts "LANDING eligible=[array size inst] moved=$moved swaps=$swaps fixed_peer_L1_saving_dbu=$gain dbu_per_um=[$blk getDbUnitsPerMicron]"
check_placement
set ::env(MAX_ROUTING_LAYER) M8
set ::env(MIN_ROUTING_LAYER) M2
source /work/grt_layers.tcl
set ::env(OT_PG_TRACK_TRUTH) 1
set ::env(OT_PG_TRACK_TRUTH_WIDE_SPACING) 1
source /work/pg_track_truth.tcl
ot_pgtt_add
source /work/obs_gcell_cap.tcl
ot_obsgc_add
source /work/pg_pair_cap.tcl
ot_pgcap_add
global_route -congestion_report_file /out/congestion.rpt -congestion_iterations 10 -allow_congestion -verbose
write_db /out/landing_grt.odb
