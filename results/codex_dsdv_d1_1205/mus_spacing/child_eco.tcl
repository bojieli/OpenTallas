read_db /w/original.odb
set b [ord::get_db_block]
set pin [$b findBTerm ck_k]
set bp [lindex [$pin getBPins] 0]
set boxes [$bp getBoxes]
if {[llength $boxes] != 1} {error "unexpected CK geometry"}
set a [lindex $boxes 0]
set coords [list [$a xMin] [$a yMin] [$a xMax] [$a yMax]]
set layer [$a getTechLayer]
if {$coords ne {56148 0 56196 480} || [$layer getName] ne "M5"} {error "wrong source CK geometry: $coords"}
puts "ODB_METHODS [info commands odb::db*Pin_destroy] box [info commands odb::dbBox_destroy]"
odb::dbBox_destroy $a
odb::dbBox_create $bp $layer 56160 0 56184 480
puts "CENTERED_CK pin 56160 0 56184 480"
write_db /w/child_eco.odb
write_def /w/child_eco.def
puts "CHILD_ROUTED [design_is_routed]"
