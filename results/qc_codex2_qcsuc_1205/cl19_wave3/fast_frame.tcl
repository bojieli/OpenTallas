set tmp [open /work/postcts_gate.tcl];set stock [read $tmp];close $tmp
set cut [string first {set per [get_property [get_clocks clk] period]} $stock]
if {$cut<0} {error "missing frame"}
eval [string range $stock 0 [expr {$cut-1}]]
if {$ot_pg_mode ne "global_routing" || abs([get_property [get_clocks clk] period]-833)>0.01} {error "wrong route or clock"}
