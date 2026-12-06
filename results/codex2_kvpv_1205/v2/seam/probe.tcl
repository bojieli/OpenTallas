source /out/patch.tcl
set ff_blk [ord::get_db_block];set ff_dbu [[ord::get_db_tech] getDbUnitsPerMicron]
set bb [$ff_blk getCoreArea]
set ff_x0 [$bb xMin];set ff_y0 [$bb yMin];set ff_x1 [$bb xMax];set ff_y1 [$bb yMax]
set rs [$ff_blk getRows];set ff_sw [[[lindex $rs 0] getSite] getWidth];set ff_orient {}
foreach r $rs {dict set ff_orient [lindex [$r getOrigin] 1] [$r getOrient]}
set is_fh [open /out/applied.tsv w];set is_n 0
source /out/banks.tcl
close $is_fh
if {$is_n != 4032} {error "Applied $is_n vs 4032"}
puts "V2_APPLIED $is_n exact physical register banks"
write_db /out/placed.odb
detailed_placement -use_diamond_legalizer
check_placement -verbose
write_db /out/legal.odb
puts "V2_LEGAL $is_n real existing registers"
