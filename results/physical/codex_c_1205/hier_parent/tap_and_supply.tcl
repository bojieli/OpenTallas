source /work/clock_taps.tcl
# The placed ECO and forwarded-clock buffers are younger than the PDN stage's first global_connect.
global_connect
set b [ord::get_db_block]
set n 0
foreach i [$b getInsts] {
    if {![string match "codex_ft6_reset_bit*" [$i getName]]} {continue}
    foreach t [$i getITerms] {
        if {[[$t getMTerm] getSigType] ni {POWER GROUND}} {continue}
        if {[$t getNet] eq "NULL"} {error "Unconnected ECO supply [$i getName]/[[$t getMTerm] getName]"}
        incr n
    }
}
puts "HIER_RESET_SUPPLY bound $n ECO supply terminals"
