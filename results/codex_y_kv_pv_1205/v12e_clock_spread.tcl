set blk [ord::get_db_block]
foreach row {
  {net440177 wire440212 1067040 147420 1067040}
  {net440177 wire440213 1067040 78570 1067040}
  {net440179 wire440214 1067040 128790 1068768}
  {net440179 wire440215 1067040 68850 1068768}
  {net440181 wire440216 1067040 153090 1071360}
  {net440181 wire440217 1067040 81540 1071360}
  {net440183 wire440218 1067040 129060 1069632}
  {net440183 wire440219 1067040 69120 1069632}
  {net440189 wire440224 1067040 144180 1067904}
  {net440189 wire440225 1067040 76950 1067904}
  {net440191 wire440226 1067040 157680 1070496}
  {net440191 wire440227 1067040 83970 1070496}
  {net440193 wire440228 1067040 133650 1073952}
  {net440193 wire440229 1067040 71280 1073952}
  {net440197 wire440232 1067040 149040 1072224}
  {net440197 wire440233 1067040 79110 1072224}
  {net440199 wire440234 1067040 137700 1073088}
  {net440199 wire440235 1067040 73170 1073088}
  {net440201 wire440236 1067040 153630 1067040}
  {net440201 wire440237 1067040 81810 1067040}
  {net440203 wire440238 1067040 170910 1069632}
  {net440203 wire440239 1067040 90990 1069632}
  {net440211 wire440246 1067040 142020 1067904}
  {net440211 wire440247 1067040 75870 1067904}
  {net440213 wire440248 1067040 157950 1068768}
  {net440213 wire440249 1067040 84240 1068768}
  {net440215 wire440250 1067040 180900 1070496}
  {net440215 wire440251 1067040 96120 1070496}
  {net440219 wire440254 1067040 194940 1071360}
  {net440219 wire440255 1067040 103680 1071360}
  {net440221 wire440256 1067040 144990 1072224}
  {net440221 wire440257 1067040 77490 1072224}
  {net440223 wire440258 1067040 162270 1073088}
  {net440223 wire440259 1067040 86400 1073088}
} {
  lassign $row netname instname x y nx
  set inst [$blk findInst $instname]
  if {$inst eq "NULL"} {error "Missing $instname"}
  if {[$inst getPlacementStatus] ne "PLACED"} {error "Unexpected placement status on $instname"}
  set net [$blk findNet $netname]
  if {$net eq "NULL" || [$net getNonDefaultRule] eq "NULL" || [$net getSigType] ne "CLOCK"} {error "Unexpected clock $netname"}
  set connected 0
  foreach it [$net getITerms] {if {[[$it getInst] getName] eq $instname} {set connected 1}}
  if {!$connected} {error "$instname no longer on $netname"}
  set xy [$inst getLocation]
  if {$xy ne [list $x $y] && $xy ne [list $nx $y]} {error "$instname moved before ECO to $xy"}
  $inst setLocation $nx $y
}
check_placement -verbose
puts "CODEX_Y 34 clock buffer sites verified for 17 NDR nets"
