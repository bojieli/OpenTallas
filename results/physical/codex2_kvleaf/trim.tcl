read_db /base/placed.odb
set b [ord::get_db_block]
set keep [$b findInst sinklat_mc140_1_2]
set next [$b findInst sinklat_mc140_1_7]
set net [[$keep findITerm Y] getNet]
set pin [$next findITerm A]
$pin disconnect
$pin connect $net
for {set j 3} {$j <= 6} {incr j} {
 set i [$b findInst sinklat_mc140_1_$j]
 set output [[$i findITerm Y] getNet]
 odb::dbInst_destroy $i
 if {$j > 3} {odb::dbNet_destroy $prev}
 set prev $output
}
odb::dbNet_destroy $prev
check_placement -verbose
write_db /out/trim.odb
puts TRIM_PASS
