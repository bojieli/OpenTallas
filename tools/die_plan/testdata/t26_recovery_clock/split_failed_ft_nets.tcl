# All five nets failed detailed routing in the stock alternative-guide run.
# Targets are in micrometres, outside the reported worker boxes.
set reroutes {
  {{ft2_i[86]} 60.0 42.0}
  {net241618 57.0 202.0}
  {u_bound.u_ft_ft1_o_4/net130779 72.0 225.0}
  {u_bound.u_ft_ft1_o_0/net228898 74.0 1161.0}
  {u_bound.u_ft_ft0_o_4/net229234 88.0 172.0}
}
set master [[ord::get_db] findMaster BUFx4f_ASAP7_75t_R]
if {$master eq "NULL"} {error "Missing noninverting BUFx4f master"}
set parts {}
set f [open /out/ft_repeaters.tsv w]
set index 0
foreach row $reroutes {
  lassign $row name x_um y_um
  set old [$block findNet $name]
  if {$old eq "NULL"} {set old [$block findNet [string map [list {[} {\[} {]} {\]}] $name]]}
  if {$old eq "NULL" || [$old getSigType] ne "SIGNAL"} {error "Expected data net: $name"}
  set sinks {}
  set drivers {}
  foreach t [$old getITerms] {
    set dir [[$t getMTerm] getIoType]
    if {$dir eq "INPUT"} {lappend sinks $t}
    if {$dir eq "OUTPUT"} {lappend drivers $t}
  }
  foreach t [$old getBTerms] {
    if {[$t getIoType] eq "INPUT"} {lappend drivers $t}
  }
  if {[llength $sinks]!=1 || [llength $drivers]!=1} {error "Unexpected connection count on $name"}
  set sink [lindex $sinks 0]
  set buffer [odb::dbInst_create $block $master h2_ft_repeater_$index]
  set net [odb::dbNet_create $block h2_ft_branch_$index]
  $buffer setLocation [expr {round($x_um*$dbu)}] [expr {round($y_um*$dbu)}]
  $buffer setPlacementStatus PLACED
  $sink disconnect
  $sink connect $net
  [$buffer findITerm A] connect $old
  [$buffer findITerm Y] connect $net
  lappend parts [list $name $old $net $sink $buffer]
  puts $f [join [list $name [$buffer getName] [[$sink getInst] getName] [[$sink getMTerm] getName] $x_um $y_um] "\t"]
  incr index
}
close $f
puts "H2_FT_REPEATERS $index"
