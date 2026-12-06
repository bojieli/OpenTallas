# Reuse the split trial's DB geometry, legalizer and connectivity helpers.
set fd [open /scripts/split_gate.tcl]
set full [read $fd]; close $fd
set stop [string first "set groups {}" $full]
if {$stop<0} {error "missing split geometry helpers"}
eval [string range $full 0 [expr {$stop-1}]]
set launch [$b findInst {u_bound.u_lpad_i_host_hbm_rst_n.q\[0\]$_DFF_P_}]
set initial_inv [$b findInst {_221474_}]
set original_wire [[$initial_inv findITerm Y] getNet]
# Confirm the inverter senses the original launch flop through positive buffers.
proc root_driver {wire} {
    while {1} {
        set pin [driver $wire]
        set instance [$pin getInst]
        if {![string match BUFx* [[$instance getMaster] getName]]} {return $pin}
        set wire [[$instance findITerm A] getNet]
    }
}
set qpin [root_driver [[$initial_inv findITerm A] getNet]]
if {[$qpin getId] != [[$launch findITerm QN] getId]} {error "unexpected launch polarity"}
set ax 978000
set ay 980000
set best 1e99
foreach inst [$b getInsts] {
    if {![string match DFF* [[$inst getMaster] getName]]} continue
    set ck [$inst findITerm CLK]
    if {$ck eq "NULL" || [$ck getNet] eq "NULL"} continue
    set cn [[$ck getNet] getName]
    if {![regexp {^clknet_.*_clk_t[0-9]+(_regs)?$} $cn]} continue
    lassign [center $ck] xx yy
    set d [expr {abs($ax-$xx)+abs($ay-$yy)}]
    if {$d<$best} {set best $d; set target $inst; set x $xx; set y $yy}
}
if {$best>35000} {error "no local core leaf for clone"}
set clk [[$target findITerm CLK] getNet]
set root [driver $clk]
# Trace this CTS tree to its external core tap, checking the phase.
set port_wire $clk
while {![llength [$port_wire getBTerms]]} {
    set c [[driver $port_wire] getInst]
    if {![string match BUFx* [[$c getMaster] getName]]} {error "non-buffer in core tree"}
    set port_wire [[$c findITerm A] getNet]
}
set bt [lindex [$port_wire getBTerms] 0]
if {![regexp {^clk_t[0-9]+$} [$bt getName]]} {error "not a core clock tap: [$bt getName]"}
set copy [new_cell [$launch getMaster] kvpc_landing_copy $x $y]
[$copy findITerm CLK] connect $clk
set upstream [candidates [$launch findITerm D]]
feed $upstream $copy D kvpc_landing
set inv [new_cell [$initial_inv getMaster] kvpc_landing_inv [expr {$x+600}] $y]
set qnet [odb::dbNet_create $b kvpc_landing_QN]
[$copy findITerm QN] connect $qnet
[$inv findITerm A] connect $qnet
set ynet [odb::dbNet_create $b kvpc_landing_Y]
[$inv findITerm Y] connect $ynet
set gates {}
foreach i [$b getInsts] {
    if {![string match {u_bound.u_lrg_slg_8/q*} [$i getName]] || ![string match DFF* [[$i getMaster] getName]]} continue
    set g [[root_driver [[$i findITerm D] getNet]] getInst]
    if {![string match AND2x* [[$g getMaster] getName]]} {error "unexpected SLG function"}
    dict set gates [$g getId] $g
}
set n 0
dict for {id g} $gates {
    foreach k {A B} {
        set source [root_driver [[$g findITerm $k] getNet]]
        if {[$source getId] != [[$initial_inv findITerm Y] getId]} continue
        # Feed a physical copy of DFF.QN -> INV.Y with the old Boolean polarity.
        set taps [list [list $ynet $x $y 0.0]]
        feed $taps $g $k kvpc_landing_sink_[incr n]
    }
}
if {$n != [dict size $gates]} {error "incomplete SLG reset copy: $n for [dict size $gates] gates"}
puts "LANDING exact master [[$copy getMaster] getName] tap [$bt getName] local_leaf [$clk getName] new_ff_xy $x,$y AND_inputs $n"
set start [string first "set fixed {}" $full]
if {$start<0} {error "missing legalization"}
eval [string range $full $start end]
