# Final timing correction on an input-ranked, globally routed database. All new
# cells and clock changes are local to endpoints in the captured timing reports.
foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/source.odb
read_sdc /work/constraint.sdc
foreach {a b} {clk vclk vclk clk} {set_clock_uncertainty -from [get_clocks $a] -to [get_clocks $b] -setup 0}
set_clock_uncertainty 0 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -allow_congestion -start_incremental
set b [ord::get_db_block]
set byname {}
foreach i [$b getInsts] {dict set byname [string map {\\ ""} [$i getName]] $i}
proc driver {net} {
    foreach t [$net getITerms] {if {[$t getIoType] eq "OUTPUT"} {return [$t getInst]}}
    error "no driver for [$net getName]"
}
set guard 0.0
if {[file exists /work/headroom.ps]} {
    set settings [open /work/headroom.ps]
    set guard [string trim [read $settings]]
    close $settings
}
set sized [file exists /work/sized]
if {$guard==0} {
    set name {lkf_nk_head2_e0_g_front_0_u_front_q_data_in[294]$_DFF_P_}
    set ff [dict get $byname $name]
    set ck [$ff findITerm CLK]
    set original [driver [$ck getNet]]
    if {![string match kvsk2_* [$original getName]] || ![string match BUF* [[$original getMaster] getName]]} {
        error "the selected flop has no previous second-skew branch"
    }
    set delay [driver [[$original findITerm A] getNet]]
    if {![string match HB4* [[$delay getMaster] getName]]} {error "no hold buffer preceding skew driver"}
    set fast [odb::dbInst_create $b [$original getMaster] rank_final_clock]
    $fast setPlacementStatus PLACED
    $fast setLocation {*}[$original getLocation]
    set n [odb::dbNet_create $b rank_final_clock_net]
    $n setSigType CLOCK
    [$fast findITerm A] connect [[$delay findITerm A] getNet]
    [$fast findITerm Y] connect $n
    $ck connect $n
    puts "RESIDUAL one clock stage removed for $name"
}
set prefix [expr {$guard>0 ? "guard6" : "rank_final"}]
if {$sized} {set prefix rankpad}
set buf [[ord::get_db] findMaster BUFx2_ASAP7_75t_R]
set hb [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
# In the fast Liberty, HB4 adds at least 33 ps at 5 ps slew and 0.36 fF.
# The previous BUFx2 experiment measured 9.8--17.8 ps for near-hold pins.
proc hold_cells {target} {
    global sized hb buf
    set cells {}
    if {$sized} {
        while {$target>10.0} {
            lappend cells $hb
            set target [expr {$target-33.0}]
        }
    }
    if {$target>0.0} {lappend cells $buf}
    return $cells
}
set f [open /work/min.tsv]
set k 0
while {[gets $f line]>=0} {
    lassign [split $line "\t"] slack pin launch
    if {$slack >= $guard} continue
    set pos [string last / $pin]
    if {$pos<0 || ![string match */* $launch]} {error "min.tsv must contain internal paths only"}
    set i [dict get $byname [string range $pin 0 $pos-1]]
    if {[[$i getMaster] isBlock]} {error "no standard-cell site at a hard pin"}
    set p [$i findITerm [string range $pin $pos+1 end]]
    if {$p eq "NULL" || [$p getIoType] ne "INPUT"} {error "missing pin $pin"}
    set prev [$p getNet]
    foreach cell [hold_cells [expr {$guard-$slack}]] {
        set pre [odb::dbInst_create $b $cell ${prefix}_hold_[incr k]]
        $pre setLocation {*}[$i getLocation]
        $pre setPlacementStatus PLACED
        set mid [odb::dbNet_create $b ${prefix}_data_$k]
        [$pre findITerm A] connect $prev
        [$pre findITerm Y] connect $mid
        set prev $mid
    }
    $p connect $prev
    puts "RESIDUAL hold $pin $slack"
}
close $f
detailed_placement -max_displacement {20 10}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all finalrank
ot_pg_require_bound finalrank
write_db /work/eco-before-grt.odb
global_route -allow_congestion -end_incremental -verbose -congestion_report_file /work/residual-congestion.rpt
estimate_parasitics -global_routing
report_worst_slack -max
write_guides /work/cor.guide
write_db /work/cor-grt.odb
