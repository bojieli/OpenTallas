set rd /work/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t3/base
read_db $rd/3_4_place_resized.odb
set b [ord::get_db_block]
puts "DBU [$b getDbUnitsPerMicron]"
set f [open /out/inst.tsv w]
foreach i [$b getInsts] {
 set bb [$i getBBox]
 puts $f [join [list [$i getName] [$i getPlacementStatus] [[$i getMaster] getType] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]] "\t"]
}
close $f
set f [open /out/rows.tsv w]
foreach row [$b getRows] {set bb [$row getBBox]; puts $f [join [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax] [[$row getSite] getWidth] [$row getOrient]] "\t"]}
close $f
set f [open /out/blockages.tsv w]; foreach r [$b getBlockages] { set box [$r getBBox]; puts $f [join [list [$box xMin] [$box yMin] [$box xMax] [$box yMax] [$r isSoft]] "\t"]}; close $f
