set blk [ord::get_db_block]
foreach row {
  {net410961 wire410998 1067040 139050 1067040}
  {net410961 wire410999 1067040 74250 1067040}
  {net410963 wire411000 1067040 128250 1068768}
  {net410963 wire411001 1067040 68580 1068768}
  {net410965 wire411002 1067040 148230 1067904}
  {net410965 wire411003 1067040 79110 1067904}
  {net410971 wire411008 1067040 137970 1069632}
  {net410971 wire411009 1067040 73980 1069632}
  {net410973 wire411010 1067040 162540 1070496}
  {net410973 wire411011 1067040 86130 1070496}
  {net410975 wire411012 1067040 158760 1071360}
  {net410975 wire411013 1067040 84510 1071360}
  {net410979 wire411016 1067040 173340 1072224}
  {net410979 wire411017 1067040 92070 1072224}
  {net410981 wire411018 1067040 149310 1073088}
  {net410981 wire411019 1067040 79650 1073088}
  {net410983 wire411020 1067040 136890 1073952}
  {net410983 wire411021 1067040 73710 1073952}
  {net410985 wire411022 1067040 183060 1067040}
  {net410985 wire411023 1067040 97470 1067040}
  {net410987 wire411024 1067040 163080 1067904}
  {net410987 wire411025 1067040 86940 1067904}
  {net410989 wire411026 1067040 171450 1068768}
  {net410989 wire411027 1067040 90990 1068768}
  {net410995 wire411032 1067040 142020 1069632}
  {net410995 wire411033 1067040 75870 1069632}
  {net410997 wire411034 1067040 167670 1070496}
  {net410997 wire411035 1067040 89370 1070496}
  {net410999 wire411036 1067040 179280 1071360}
  {net410999 wire411037 1067040 95310 1071360}
  {net411003 wire411040 1067040 146880 1072224}
  {net411003 wire411041 1067040 78030 1072224}
  {net411005 wire411042 1067040 162810 1073088}
  {net411005 wire411043 1067040 86400 1073088}
  {net411014 wire411051 1067040 175500 1073952}
  {net411014 wire411052 1067040 93420 1073952}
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
puts "CODEX_Y 36 clock buffer sites verified for 18 NDR nets"
