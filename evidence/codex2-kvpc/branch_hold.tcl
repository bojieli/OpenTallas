read_db /seed/4_cts.odb
source /scripts/geometry_procs.tcl
set b [ord::get_db_block]
set moves 0
foreach {output launch bit} {sdo sdi_q 26 sfo sfi_q 14} {
    set stem {u_bound.u_hsl3.}
    set sinki [$b findInst [format {%s%s\[%d\]$_DFF_PN0_} $stem $output $bit]]
    set srci [$b findInst [format {%s%s\[%d\]$_DFF_P_} $stem $launch $bit]]
    set sink [$sinki findITerm D]
    set pad {}
    foreach t [[$sink getNet] getITerms] {if {[[$t getMTerm] getIoType] eq "OUTPUT"} {set pad [$t getInst]}}
    if {![string match kvpc_internal_hold_* [$pad getName]]} {error "expected hold pad"}
    set src [[$srci findITerm QN] getNet]
    set after [[$pad findITerm Y] getNet]
    set before [[$pad findITerm A] getNet]
    set loads {}
    foreach t [$src getITerms] {
        if {[[$t getMTerm] getIoType] eq "INPUT"} {lappend loads $t}
    }
    puts "MOVE $output $bit [$src getName] loads [llength $loads] before [$before getName]"
    if {[llength $loads]!=1 || [llength [$src getBTerms]] || [llength [$after getITerms]]!=2} {error "expected dedicated hold path"}
    set fast [lindex $loads 0]
    puts "MOVE fast [[$fast getInst] getName]/[[$fast getMTerm] getName]"
    $sink connect $before
    [$pad findITerm A] connect $src
    $fast connect $after
    lassign [center $fast] x y
    $pad setLocation $x $y
    dict set movable [$pad getId] 1
    incr moves
}
set fixed {}
foreach inst [$b getInsts] {
    if {[$inst getPlacementStatus] eq "PLACED" && ![dict exists $movable [$inst getId]]} {$inst setPlacementStatus FIRM;lappend fixed $inst}
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach inst $fixed {$inst setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_require_bound kvpc_branch_hold
write_db /out/split.odb
