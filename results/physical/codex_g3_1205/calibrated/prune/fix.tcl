source /out/load.tcl
set b [ord::get_db_block]
set db [ord::get_db]
set u [$b getDbUnitsPerMicron]
set map {}
foreach i [$b getInsts] {dict set map [string map {\\ ""} [$i getName]] $i}
proc srcpin {net} {
    foreach p [$net getITerms] {if {[[$p getMTerm] getIoType] eq "OUTPUT"} {return $p}}
    return NULL
}
proc report_bad {file} {
    report_checks -path_delay max -group_path_count 12000 -unique_paths_to_endpoint -slack_max -36 -fields {slew cap fanout input_pins} -digits 3 > $file
}
report_bad /out/fail.rpt
for {set pass 0} {$pass<8} {incr pass} {
    set f [open /out/fail.rpt]
    set cuts {}
    while {[gets $f l]>=0} {
        if {![regexp {^\s*([0-9.]+)\s+([0-9.]+)\s+[0-9.]+\s+[v\^]\s+(\S+)/(\S+) \((\S+)\)} $l -> slew delay instance term cell]} continue
        set nm [string map {\\ ""} $instance]
        if {![dict exists $map $nm]} continue
        set g [dict get $map $nm]
        set p [$g findITerm $term]
        if {$p eq "NULL" || [[$p getMTerm] getIoType] ne "INPUT" || $term in {CLK CK RESET RESETN SETN}} continue
        set old [$p getNet]
        if {$old eq "NULL" || [$old getSigType] ne "SIGNAL"} continue
        set q [srcpin $old]
        if {$q eq "NULL"} continue
        set buf [$q getInst]
        if {![string match BUFx* [[$buf getMaster] getName]]} continue
        set new [[$buf findITerm A] getNet]
        if {$new eq "NULL" || [$new getSigType] ne "SIGNAL"} continue
        set a [srcpin $new]
        if {$a eq "NULL" || [llength [$new getITerms]]>5} continue
        lassign [[$a getInst] getLocation] x y
        if {[[$g getMaster] isBlock]} {
            set bb [$p getBBox]; set px [expr {([$bb xMin]+[$bb xMax])/2}]; set py [expr {([$bb yMin]+[$bb yMax])/2}]
        } else {lassign [$g getLocation] px py}
        set dist [expr {double(abs($x-$px)+abs($y-$py))/$u}]
        if {$dist>75 || (![string match BUFx* [[$a getInst] getName]] && $dist>32 && ![regexp {^(BUF|INV)x} [[[$a getInst] getMaster] getName]])} continue
        dict set cuts $p [list $new $old $buf $g]
    }
    close $f
    set locks {}; set edits {}
    dict for {p action} $cuts {
        lassign $action new old buf g
        if {[dict exists $locks $buf] || [dict exists $locks $g]} continue
        $p connect $new
        dict set locks $buf 1; dict set locks $g 1; dict set edits $p $old
    }
    if {![dict size $edits]} break
    estimate_parasitics -placement
    set wn [sta::worst_slack -max]
    puts "PRUNE PASS $pass changes [dict size $edits] WNS $wn"
    if {$pass>0 && $wn < $prev-1.0} {
        dict for {p old} $edits {$p connect $old}
        estimate_parasitics -placement
        break
    }
    set prev $wn
    report_bad /out/fail.rpt
    if {$wn>=-42} break
}
check_placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_bad /out/fail.rpt
write_db /out/legal.odb
