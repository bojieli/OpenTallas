read_db /seed/4_cts.odb
set b [ord::get_db_block]
set f [open /seed/pairs.tsv];set lines [split [string trim [read $f]] \n];close $f
set n 0
foreach line $lines {
    lassign [split $line \t] name next
    set i [$b findInst $name];set j [$b findInst $next]
    if {$i eq "NULL" || $j eq "NULL"} continue
    set m [[$i getMaster] getName]
    set m2 [[$j getMaster] getName]
    if {![string match BUFx* $m] || ![string match BUFx* $m2] || [$i getPlacementStatus] ne "PLACED"} continue
    set old [[$i findITerm Y] getNet]
    set sink [$j findITerm A]
    if {[$old getId]!=[[$sink getNet] getId] || [llength [$old getITerms]]!=2 || [llength [$old getBTerms]] || [$old getSigType] ne "SIGNAL"} continue
    set prior [[$i findITerm A] getNet]
    if {[$prior getSigType] ne "SIGNAL"} {error "unexpected net type"}
    $sink connect $prior
    odb::dbInst_destroy $i; odb::dbNet_destroy $old
    puts "PRUNED $name before $next"
    incr n
}
if {!$n} {error "no dedicated buffer pairs"}
puts "PRUNED_COUNT $n"
check_placement
source /work/pg_connect.tcl
ot_pg_require_bound kvpc_prune
write_db /out/split.odb
