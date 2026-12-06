# Insert a synchronous input rank through unary trees; every original input sink
# receives its original value one clock later, including the seam feedthroughs.
set incremental [file exists /work/incremental-rank]
if {$incremental} {foreach lib $::env(LIBS) {read_liberty $lib}}
read_db /work/input.odb
set shared_first_rank [file exists /work/shared-first-rank]
if {$shared_first_rank} {source /work/pre_detail.tcl}
set gated_library_prefix [expr {$shared_first_rank ? "corr2_" : "gate_"}]
if {$incremental} {
    read_sdc /work/constraint.sdc
    set_clock_uncertainty 0 -setup [all_clocks]
    foreach {a b} {clk vclk vclk clk} {set_clock_uncertainty -from [get_clocks $a] -to [get_clocks $b] -setup 0}
    set_propagated_clock [get_clocks clk]
    source /work/setRC_rcx.tcl
    set_routing_layers -signal M2-M7 -clock M4-M7
    set_macro_extension 0
    set_global_routing_layer_adjustment M4-M7 0
    global_route -allow_congestion -start_incremental
}
set b [ord::get_db_block]
set unit [$b getDbUnitsPerMicron]
set dff [[ord::get_db] findMaster DFFHQNx1_ASAP7_75t_R]
set inv [[ord::get_db] findMaster INVx3_ASAP7_75t_R]
foreach m [list $dff $inv] {if {$m eq "NULL"} {error "missing sequential or inverter master"}}
set arrivals {}
set f [open /work/input-arrivals.tsv]
while {[gets $f line]>=0} {lassign [split $line "\t"] key at; dict set arrivals $key $at}
close $f
set upstream {}
set leaves {}
set hard {}
set macros 0
foreach inst [$b getInsts] {
    set master [$inst getMaster]
    if {[$master isBlock]} {
        if {![regexp {kv3_head_eighth_(e[026])$} [$master getName] -> s] ||
            [[$master getLib] getName] ne [format %s%s $gated_library_prefix $s]} {error "ungated child [$inst getName]"}
        lappend hard [$inst getBBox]
        incr macros
    }
    if {![string match clkbuf_leaf_* [$inst getName]]} continue
    set o [$inst findITerm Y]
    if {$o eq "NULL"} continue
    set net [$o getNet]
    if {$net eq "NULL"} continue
    # Source the new leaf from the existing leaf's input tree. Adding another
    # buffer after an endpoint leaf delays the new launch and loads its neighbours.
    set parent [[$inst findITerm A] getNet]
    if {$parent eq "NULL" || [dict exists $upstream $parent]} continue
    foreach source [$parent getITerms] {
        if {[$source getIoType] ne "OUTPUT"} continue
        lassign [[$source getInst] getLocation] x y
        lappend leaves [list $parent $x $y [expr {[llength [$parent getITerms]]-1}]]
        dict set upstream $parent 1
        break
    }
}
if {$macros != 4 || ![llength $leaves]} {error "unexpected macro or clock inventory"}
proc legal {x y} {
    global hard b unit
    set halo [expr {5*$unit}]
    set core [$b getCoreArea]
    set x [expr {int(max([$core xMin]+$unit,min([$core xMax]-$unit,$x)))}]
    set y [expr {int(max([$core yMin]+$unit,min([$core yMax]-$unit,$y)))}]
    foreach box $hard {
        set l [expr {[$box xMin]-$halo}]
        set r [expr {[$box xMax]+$halo}]
        set bot [expr {[$box yMin]-$halo}]
        set top [expr {[$box yMax]+$halo}]
        if {$x<$l || $x>$r || $y<$bot || $y>$top} continue
        set d [expr {min($x-$l,$r-$x,$y-$bot,$top-$y)}]
        if {$d==$x-$l} {set x $l} elseif {$d==$r-$x} {set x $r} elseif {$d==$y-$bot} {set y $bot} else {set y $top}
    }
    return [list $x $y]
}
proc downstream {p} {
    set i [$p getInst]
    if {![regexp {^(BUF|INV|HB)} [[$i getMaster] getName]]} {return ""}
    set o [$i findITerm Y]
    if {$o eq "NULL" || [$o getNet] eq "NULL"} {return ""}
    return [$o getNet]
}
set clocks {clk clk_t1 clk_t2 clk_t3 clk_c1 clk_c2 clk_c3 clk_c4}
set two [file exists /work/two-rank]
set unskew 0
foreach inst [$b getInsts] {
    if {$two || ![string match lkf_* [$inst getName]]} continue
    set clk [$inst findITerm CLK]
    if {$clk eq "NULL"} continue
    set net [$clk getNet]
    if {![string match kvsk2n_* [$net getName]]} continue
    while {[string match kvsk2n_* [$net getName]]} {
        set prev ""
        foreach t [$net getITerms] {
            if {[$t getIoType] eq "OUTPUT"} {set prev [[[$t getInst] findITerm A] getNet]; break}
        }
        if {$prev eq "" || $prev eq "NULL"} {error "broken skew branch"}
        set net $prev
    }
    $clk connect $net
    incr unskew
}
puts "INGRESS prior second-skew capture pins restored=$unskew"
if {$shared_first_rank} {
    if {!$two} {error "shared first rank requires two-rank mode"}
    source /work/shared_first_cut.tcl
} elseif {$two} {
    source /work/two_cut.tcl
} else {
set cuts {}
set originals {}
set inputs 0
foreach port [$b getBTerms] {
    if {[$port getIoType] ne "INPUT" || [$port getName] in $clocks || [$port getSigType] in {POWER GROUND}} continue
    set bb [$port getBBox]
    set px [$bb xMin]
    set py [$bb yMin]
    set root [$port getNet]
    if {[llength [$root getBTerms]] != 1} {error "input net aliases a port: [$port getName]"}
    # With a 250 ps virtual clock the bulk data bus starts at 416.6 ps.
    # The arrival table already includes the individual port delay of each bus.
    set todo [list [list $root $px $py 416.6]]
    set seen {}
    incr inputs
    while {[llength $todo]} {
        lassign [lindex $todo end] net x y cost
        set todo [lreplace $todo end end]
        if {[dict exists $seen $net]} {error "loop in input tree [$port getName]"}
        dict set seen $net 1
        foreach p [$net getITerms] {
            if {[$p getIoType] ne "INPUT" || [$p getSigType] in {POWER GROUND}} continue
            lassign [[$p getInst] getLocation] tx ty
            if {[[[$p getInst] getMaster] isBlock]} {lassign [$p getAvgXY] ok tx ty; if {!$ok} {error "missing hard pin location"}}
            set distance [expr {abs($tx-$x)+abs($ty-$y)}]
            set next [downstream $p]
            set key "[[$p getInst] getName]/[[$p getMTerm] getName]"
            set newcost [dict get $arrivals $key]
            if {$next ne "" && ![llength [$next getBTerms]] && $newcost<810.0} {
                lappend todo [list $next $tx $ty $newcost]
                continue
            }
            set portion [expr {min(0.90,max(0.05,(790.0-$cost)/max(1.,$newcost-$cost)))}]
            if {$next eq "" && $newcost<750} {set portion 0.15}
            lassign [legal [expr {$x+($tx-$x)*$portion}] [expr {$y+($ty-$y)*$portion}]] fx fy
            # A net may feed several nearby consumers. Share a new rank locally.
            set key [list $net [expr {$fx/24000}] [expr {$fy/24000}]]
            dict lappend cuts $key [list $p $fx $fy]
            if {[dict exists $originals $p]} {error "multiple boundary sources for [$p getName]"}
            dict set originals $p $net
        }
    }
}
}
set rank_outputs {}
set count 0
set extra {}
set branch_load {}
set branch_net {}
set branch_count 0
set clockbuf [[ord::get_db] findMaster BUFx16f_ASAP7_75t_R]
puts "INGRESS cuts=[dict size $cuts] terminals=[dict size $originals] existing_leaves=[llength $leaves]"
foreach key [dict keys $cuts] {
    lassign $key oldnet
    if {$two && [string match rank:* $oldnet]} {set oldnet [dict get $rank_outputs $oldnet]}
    set group [dict get $cuts $key]
    lassign [lindex $group 0] first fx fy
    set best Inf
    set clock ""
    foreach row $leaves {
        lassign $row leaf lx ly initial
        set added 0
        if {[dict exists $extra $leaf]} {set added [dict get $extra $leaf]}
        
        set score [expr {abs($lx-$fx)+abs($ly-$fy)+5000*$added+500*$initial}]
        if {$score<$best} {set best $score; set clock $leaf}
    }
    if {$clock eq ""} {error "clock leaf capacity exhausted"}
    set tile [list $clock [expr {$fx/60000}] [expr {$fy/60000}]]
    if {![dict exists $branch_load $tile] || [dict get $branch_load $tile]>=12} {
        incr branch_count
        set branch [odb::dbInst_create $b $clockbuf ingress_clock_$branch_count]
        $branch setPlacementStatus PLACED
        $branch setLocation $fx $fy
        set wire [odb::dbNet_create $b ingress_clock_net_$branch_count]
        $wire setSigType CLOCK
        [$branch findITerm A] connect $clock
        [$branch findITerm Y] connect $wire
        dict set branch_net $tile $wire
        dict set branch_load $tile 0
        dict incr extra $clock
    }
    set clock [dict get $branch_net $tile]
    dict incr branch_load $tile
    incr count
    set ff [odb::dbInst_create $b $dff ingress_ff_$count]
    set buf [odb::dbInst_create $b $inv ingress_pol_$count]
    foreach i [list $ff $buf] {$i setPlacementStatus PLACED; $i setLocation $fx $fy}
    set qn [odb::dbNet_create $b ingress_qn_$count]
    set q [odb::dbNet_create $b ingress_q_$count]
    [$ff findITerm CLK] connect $clock
    [$ff findITerm D] connect $oldnet
    [$ff findITerm QN] connect $qn
    [$buf findITerm A] connect $qn
    [$buf findITerm Y] connect $q
    if {$two} {dict set rank_outputs "rank:[dict get $cut_number $key]" $q}
    foreach item $group {
        lassign $item p
        if {$p eq ""} continue
        if {[$p getNet] ne [dict get $originals $p]} {error "inconsistent cut at [$p getName]"}
        $p connect $q
    }
}
puts "INGRESS inputs=$inputs register_groups=$count cut_pins=[dict size $originals] original_drivers=[dict size $extra] new_leaves=$branch_count"
detailed_placement -max_displacement {200 60}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all ingress
ot_pg_require_bound ingress
write_db /work/cor.odb

if {$incremental} {
    global_route -allow_congestion -end_incremental -verbose -congestion_report_file /work/incremental-congestion.rpt
    write_guides /work/cor.guide
    write_db /work/cor-grt.odb
}
