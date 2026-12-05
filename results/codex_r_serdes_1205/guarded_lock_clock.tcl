source /out/libs.tcl
read_db /out/native_guides.odb
read_sdc /work/signoff/tt/sdcdir/golden.sdc
set_propagated_clock [all_clocks]
source /scripts/clk_freeze.tcl
set clock_nets [ot_clk_dbnets]
set locked 0
set fixed 0
set wireless 0
set tokens [open /out/preserved_clock_nets.tsv w]
foreach net $clock_nets {
    if {[$net getWire] eq "NULL"} {incr wireless; continue}
    if {[ot_clk_wire_types $net] eq {64}} {incr fixed; continue}
    set name [$net getName]
    set count [[$net getWire] length]
    if {[ot_clk_fix_wire $net] != 1} {error "clock wire freeze failed on $name"}
    puts $tokens "$name\t$count"
    unset ::ot_clk_ops($name) ::ot_clk_tok($name)
    incr locked
}
close $tokens
puts "CODEX_R_CLK nets [llength $clock_nets] already_fixed $fixed newly_frozen $locked wireless $wireless"
if {$locked>0} {write_db /out/clock_locked.odb}
