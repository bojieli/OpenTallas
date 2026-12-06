read_db /in/macro.odb
set blk [ord::get_db_block]
check_placement -verbose
set old {}
foreach name {VDD VSS} {
 set net [$blk findNet $name]
 if {$net eq "NULL"} {error "missing special net $name"}
 set wires [$net getSWires]
 if {![llength $wires]} {error "no previous grid found $name"}
 set boxes 0
 foreach sw $wires {incr boxes [llength [$sw getWires]]; odb::dbSWire_destroy $sw}
 foreach term [$net getBTerms] {foreach pin [$term getBPins] {odb::dbBPin_destroy $pin}}
 puts "PG_RIPUP net=$name boxes=$boxes"
}
# The 5,088 fixed M8 track obstructions declared by this exact config are already present.
# Require every skipped geometry to exist; any genuinely additional shape is inserted.
set present {}
foreach obs [$blk getObstructions] {
 set box [$obs getBBox]
 set layer [$box getTechLayer]
 dict set present [list $layer [$box xMin] [$box yMin] [$box xMax] [$box yMax]] $obs
}
rename odb::dbObstruction_create odb::dbObstruction_create_real
set duplicate 0
proc odb::dbObstruction_create {block layer x0 y0 x1 y1 args} {
 set key [list $layer $x0 $y0 $x1 $y1]
 if {[dict exists $::present $key]} {
  incr ::duplicate
  return [dict get $::present $key]
 }
 return [odb::dbObstruction_create_real $block $layer $x0 $y0 $x1 $y1 {*}$args]
}
source /work/pdn.tcl
rename odb::dbObstruction_create {}
rename odb::dbObstruction_create_real odb::dbObstruction_create
puts "PG_OBS reused=$duplicate"
pdngen
set ::env(BAND_UM) 80
set ::env(OUT) /out/pg_pin_check.tsv
set ::env(OT_PG_PIN_CHECK_WARN) 0
set ::pgpc_hook 1
source /work/pg_pin_check.tcl
set ::env(OT_PG_RAIL_CHECK_FAIL) 1
set ::env(OT_PG_RAIL_CHECK_JSON) /out/pg_rail_check.json
source /work/pg_rail_check.tcl
source /out/pg_macro_reach.tcl
ot_pg_macro_reach place /out
if {![file isfile /out/pg_macro_reach_place.json]} {error "missing macro-power verdict"}
puts [exec python3 -I -c {import json; d=json.load(open("/out/pg_macro_reach_place.json")); assert d["verdict"]=="PASS" and d["macros"]==27 and d["unconnected_pin_shapes"]==0; print(d["pin_shapes"], "macro power pin shapes connected")}]
check_placement -verbose
write_db /out/layout.odb
puts PG_REBUILT
