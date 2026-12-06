set fd [open /scripts/split_gate.tcl]; set full [read $fd]; close $fd
set stop [string first "set groups {}" $full]
if {$stop<0} {error "missing geometry helpers"}
eval [string range $full 0 [expr {$stop-1}]]
proc origin {sink} {
    set wire [$sink getNet]
    while {1} {
        set p [driver $wire]
        set cell [$p getInst]
        if {![string match BUFx* [[$cell getMaster] getName]]} {return $p}
        set wire [[$cell findITerm A] getNet]
    }
}
set combine [$b findInst _293225_]
set old [$b findInst _293224_]
set sink {}
foreach pin [$combine getITerms] {
    if {[[$pin getMTerm] getIoType] ne "INPUT"} continue
    if {[catch {set donor [[origin $pin] getInst]}]} continue
    if {[$donor getId] == [$old getId]} {set sink $pin; break}
}
if {$sink eq ""} {error "left OR is outside the expected parent"}
puts "FAULT entering [$combine getName] through [[$sink getMTerm] getName]"
if {[$old getName] ne "_293224_" || ![string match OR4x* [[$old getMaster] getName]]} {error "different left fault group"}
lassign [center $sink] sx sy
set best 1e99
foreach inst [$b getInsts] {
    if {![string match DFF* [[$inst getMaster] getName]]} continue
    set pin [$inst findITerm CLK]
    if {$pin eq "NULL" || [$pin getNet] eq "NULL" || ![regexp {^clknet_.*_clk_t[0-9]+(_regs)?$} [[$pin getNet] getName]]} continue
    lassign [center $pin] x y
    set d [expr {abs($sx-$x)+abs($sy-$y)}]
    if {$d<$best} {set best $d; set leaf [$pin getNet]; set lx $x; set ly $y}
}
if {$best>30000} {error "missing local core leaf"}
set net $leaf
while {![llength [$net getBTerms]]} {
    set head [[driver $net] getInst]
    if {![string match BUFx* [[$head getMaster] getName]]} {error "unexpected core clock phase"}
    set net [[$head findITerm A] getNet]
}
set tap [[lindex [$net getBTerms] 0] getName]
if {![regexp {^clk_t[0-9]+$} $tap]} {error "not a core clock tap"}
set reduce [new_cell [$old getMaster] kvpc_fault_reduce $lx $ly]
foreach k {A B C D} {
    set p [origin [$old findITerm $k]]
    set from [$p getInst]
    if {![string match DFFHQNx* [[$from getMaster] getName]] || [[$p getMTerm] getName] ne "QN"} {
        error "unqualified register for fault input $k: [$from getName]"
    }
    set copy [new_cell [$from getMaster] kvpc_fault_ff_$k $lx $ly]
    [$copy findITerm CLK] connect $leaf
    feed [candidates [$from findITerm D]] $copy D kvpc_fault_$k
    set q [odb::dbNet_create $b kvpc_fault_${k}_Q]
    [$copy findITerm QN] connect $q
    [$reduce findITerm $k] connect $q
    puts "FAULT_COPY $k [$from getName] => [$copy getName] [[$from getMaster] getName] tap $tap"
}
set out [odb::dbNet_create $b kvpc_fault_group]
[$reduce findITerm Y] connect $out
$sink connect $out
set off [string first "set fixed {}" $full]
eval [string range $full $off end]
