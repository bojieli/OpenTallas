# Reproduce the y=1065.336 um landing supplied and locally box-checked by QC-NLCORE.
# Run from the CODEX-AN scratch root. Coordinates are database units.
read_db seed.odb
set block [ord::get_db_block]
set tech [[ord::get_db] getTech]
set net [$block findNet clknet_leaf_3_ck_de]
if {[$block getDbUnitsPerMicron] != 1000 || [llength [$net getITerms]] != 2} {error "unexpected seed geometry"}
set new [odb::dbWire_create $block]
set enc [odb::dbWireEncoder]
$enc begin $new
proc route {layer coordinates} {
  global enc tech
  $enc newPath [$tech findLayer $layer] FIXED
  foreach {x y} $coordinates {$enc addPoint $x $y}
}
route M3 {142533 1064925 142533 1064940}
route M4 {142524 1064940 142533 1064940}
route M5 {142524 1064940 142524 1065336}
route M6 {79260 1065336 142524 1065336}
foreach {layer x y via} {
 M1 142533 1064925 VIA12
 M2 142533 1064925 VIA23
 M3 142533 1064940 VIA34
 M4 142524 1064940 VIA45
 M5 142524 1065336 VIA56
 M5 79260 1065336 VIA56
} {
 route $layer [list $x $y]
 $enc addTechVia [$tech findVia $via]
}
route M2 {142533 1064925}
$enc addRect -23 -9 0 9
route M4 {142533 1064940}
$enc addRect 0 -12 55 12
$enc end
odb::dbWire_destroy [$net getWire]
$new attach $net
if {![design_is_routed -verbose]} {error "open replay"}
write_db c336/replay/6_final.odb
write_def c336/replay/6_final.def
