# Keep each original output net and BTerm intact; move its driver and local
# fanout together to an internal net, so only the off-tile path gains delay.
foreach lib $::env(BC) {read_liberty $lib}
set base [lindex [glob /work/run/results/asap7/*/base] 0]
read_db "$base/$::env(INPUT)"
read_sdc /work/constraint.sdc
source /work/vclk_ff.sdc
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
estimate_parasitics -placement
set block [ord::get_db_block]
set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$master eq "NULL"} {error "missing hold buffer"}
foreach t [$master getMTerms] {
    if {[$t getSigType] ne "SIGNAL"} continue
    if {[$t getIoType] eq "INPUT"} {set data_in [$t getName]} else {set data_out [$t getName]}
}
set goal 12
set ranked [find_timing_paths -to [all_outputs] -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max $goal]
set plan [dict create]
foreach path $ranked {
    set name [get_full_name [$path pin]]
    set net [[$block findBTerm $name] getNet]
    if {[dict exists $plan $net]} {error "multiple failing output pins on net [$net getName]"}
    set count [expr {int(ceil(($goal-[sta::time_sta_ui [$path slack]])/$::env(DIVISOR)))}]
    if {$count>0} {dict set plan $net [list $name $count]}
}
set index 0
dict for {net values} $plan {
    lassign $values name count
    set bt [$block findBTerm $name]
    if {[llength [$net getBTerms]] != 1} {error "multi-BTerm output $name"}
    set old_pins [$net getITerms]
    if {![llength $old_pins]} {error "undriven output $name"}
    set pins [$bt getBPins]
    set box [lindex [[lindex $pins 0] getBoxes] 0]
    set x [expr {([$box xMin]+[$box xMax])/2}]
    set y [expr {([$box yMin]+[$box yMax])/2}]
    set inner [odb::dbNet_create $block "west_out_$::env(PASS)_${index}_pre"]
    foreach pin $old_pins {
        $pin disconnect
        $pin connect $inner
    }
    for {set j 0} {$j<$count} {incr j} {
        incr index
        set prefix "west_out_$::env(PASS)_$index"
        set ins [odb::dbInst_create $block $master $prefix]
        $ins setLocation $x $y
        $ins setPlacementStatus PLACED
        if {$j+1==$count} {set next $net} else {set next [odb::dbNet_create $block "${prefix}_q"]}
        [$ins findITerm $data_in] connect $inner
        [$ins findITerm $data_out] connect $next
        set inner $next
    }
}
puts "WEST_OUTPUT_PAD pass=$::env(PASS) endpoints=[dict size $plan] added_buffers=$index"
if {$index} {
    set_placement_padding -global -left 0 -right 0
    detailed_placement -max_displacement 100
    check_placement -verbose
}
write_db "$base/$::env(OUTPUT)"
