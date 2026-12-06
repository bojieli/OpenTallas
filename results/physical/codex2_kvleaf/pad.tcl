read_db /base/trim.odb
set block [ord::get_db_block]
set sink [$block findInst {u_bound.u_ft_ft1_o_3/eq$_DFF_PN0_}]
set d [$sink findITerm D]
set old [$d getNet]
set master [[ord::get_db] findMaster BUFx4_ASAP7_75t_R]
set inst [odb::dbInst_create $block $master kvleaf_ft3_d_pad]
$inst setLocation {*}[$sink getLocation]
$inst setPlacementStatus PLACED
set new [odb::dbNet_create $block kvleaf_ft3_d_padded]
$d disconnect
$d connect $new
[$inst findITerm A] connect $old
[$inst findITerm Y] connect $new
global_connect
foreach t [$inst getITerms] {if {[$t getNet] eq "NULL"} {error "unbound [[$t getMTerm] getName]"}}
detailed_placement -incremental -use_diamond_legalizer -max_displacement {100 100}
check_placement -verbose
write_db /out/padded.odb
puts PAD_PASS
