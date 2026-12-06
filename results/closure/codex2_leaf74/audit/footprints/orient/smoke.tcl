read_lef /fixture/view.lef
read_def /fixture/orient.def.in
set b [ord::get_db_block]
set fh [open /out/pins.tsv w]
foreach i [$b getInsts] {
    set t [lindex [$i getITerms] 0]
    set box [$t getBBox]
    puts $fh "[$i getName] [$i getOrient] [$box xMin] [$box yMin] [$box xMax] [$box yMax]"
}
close $fh
