read_db /base/6_final.odb
set block [ord::get_db_block]
set box [$block getDieArea]
set scale [expr {double([$block getDbUnitsPerMicron])}]
set bounds {}
foreach f {xMin yMin xMax yMax} {lappend bounds [expr {[$box $f] / $scale}]}
puts "CHECK_DIE $bounds"
drt::check_drc -box $bounds -output_file /out/drc.rpt
puts CHECK_COMPLETE
