# Run once per fresh OpenROAD process so the second pass re-estimates the actual
# first pass placement. Restrict pads to real input ITerms.
foreach lib $::env(BC) {read_liberty $lib}
set base [lindex [glob /work/run/results/asap7/*/base] 0]
read_db "$base/$::env(INPUT)"
read_sdc "$base/4_cts.sdc"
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
set ranked [find_timing_paths -path_delay min -to [all_registers -data_pins] -group_path_count 100000 -endpoint_path_count 1 -slack_max $goal]
# Freeze STA's endpoint/timing information before changing physical connectivity.
set plan [dict create]
foreach path $ranked {
    set timing_pin [$path pin]
    set pin [sta::sta_to_db_pin $timing_pin]
    if {$pin eq "NULL" || [$pin getIoType] ne "INPUT"} continue
    set delay [expr {$goal - [sta::time_sta_ui [$path slack]]}]
    set num [expr {int(ceil($delay/$::env(DIVISOR)))}]
    if {$num < 1} continue
    dict set plan $pin $num
}
set index 0
dict for {pin count} $plan {
    set net [$pin getNet]
    set xy [$pin getAvgXY]
    lassign [lrange $xy end-1 end] x y
    for {set j 0} {$j < $count} {incr j} {
        incr index
        set name "west_hold_$::env(PASS)_$index"
        set ins [odb::dbInst_create $block $master $name]
        $ins setLocation $x $y
        $ins setPlacementStatus PLACED
        set next [odb::dbNet_create $block "${name}_q"]
        [$ins findITerm $data_in] connect $net
        [$ins findITerm $data_out] connect $next
        set net $next
    }
    $pin disconnect
    $pin connect $net
}
puts "WEST_PAD pass=$::env(PASS) endpoints=[dict size $plan] added_buffers=$index"
if {$index} {
    set_placement_padding -global -left 0 -right 0
    detailed_placement -max_displacement 100
    check_placement -verbose
}
write_db "$base/$::env(OUTPUT)"
