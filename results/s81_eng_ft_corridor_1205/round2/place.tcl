read_db input.odb
set block [ord::get_db_block]
source seed.tcl
set locked {}
foreach i [$block getInsts] {
    if {[string match DFF* [[$i getMaster] getName]] && [$i getPlacementStatus] eq "PLACED"} {
        $i setPlacementStatus FIRM
        lappend locked $i
    }
}
puts "Anchored [llength $locked] sequential cells"
global_placement -skip_initial_place -density 0.5 -overflow 0.2
foreach i $locked {$i setPlacementStatus PLACED}
detailed_placement -use_diamond_legalizer -max_displacement {1443 1227}
check_placement -verbose
write_db gp.odb
