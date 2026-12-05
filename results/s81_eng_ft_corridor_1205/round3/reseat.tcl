read_db starting.odb
set block [ord::get_db_block]
source reposition.tcl
detailed_placement -use_diamond_legalizer -max_displacement {1443 1227}
check_placement -verbose
write_db input.odb
