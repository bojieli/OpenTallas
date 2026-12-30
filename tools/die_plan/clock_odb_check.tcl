# Standalone form of clock_input_check.tcl on a finished database (UNCLOCKED 12-30), read only, nothing is written back.
#   OT_CIC_ODB=<db> openroad -no_init -exit clock_odb_check.tcl
# Prints OT_CLOCK_ODB REAL PASS|FAIL, then the planted control: one buffer that feeds a register clock is disconnected in
# memory and the check must turn red (OT_CLOCK_ODB CONTROL RED).  OT_CLOCK_ODB VERDICT PASS needs a green real run AND a red control.
set cic [file join [file dirname [file normalize [info script]]] clock_input_check.tcl]
read_db $::env(OT_CIC_ODB)
set blk [ord::get_db_block]
set ::ot_cic_tag real
set real [expr {[catch {source $cic} emsg] ? "FAIL" : "PASS"}]
puts "OT_CLOCK_ODB REAL $real [expr {$real eq "FAIL" ? $emsg : ""}]"
# where the dead trunk buffers sit, and which other instance shares the site (the rck_star collision signature)
set dead {}; set at {}
foreach i [$blk getInsts] {
  if {[[$i getMaster] isFiller] || [[$i getMaster] isEndCap] || [[$i getMaster] isBlock]} continue
  set xy [$i getLocation]
  dict lappend at [join $xy ,] [$i getName]
  if {[regexp {^(BUF|INV|HB|CKINVDC)} [[$i getMaster] getName]]} {
    foreach it [$i getITerms] { if {[$it isInputSignal] && [$it getNet] eq "NULL"} { lappend dead $i } }
  }
}
foreach i $dead { puts "OT_CLOCK_ODB DEAD [$i getName] at [$i getLocation] shares_site_with [lsearch -all -inline -not -exact [dict get $at [join [$i getLocation] ,]] [$i getName]]" }
# planted control: an input of a buffer that feeds a register clock; a block without one (registers on the port, macros only,
# no register at all) is planted on a register clock pin, else a macro clock pin, else any cell input, so that it can still be judged
set victim ""; set regpin ""; set macpin ""; set anypin ""
foreach i [$blk getInsts] {
  set m [$i getMaster]
  if {[$m isFiller] || [$m isEndCap]} continue
  foreach it [$i getITerms] {
    if {![$it isInputSignal] || [$it getNet] eq "NULL"} continue
    if {[$m isBlock]} { if {$macpin eq "" && [::ot_cic::is_macro_clock $m [$it getMTerm]]} { set macpin $it }; continue }
    if {$anypin eq ""} { set anypin $it }
    if {![::ot_cic::is_reg $m] || [[$it getMTerm] getSigType] ne "CLOCK"} continue
    if {$regpin eq ""} { set regpin $it }
    set o [[$it getNet] getFirstOutput]
    if {$o eq "NULL" || ![regexp {^(BUF|INV|HB|CKINVDC)} [[[$o getInst] getMaster] getName]]} continue
    foreach a [[$o getInst] getITerms] { if {[$a isInputSignal] && [$a getNet] ne "NULL"} { set victim $a } }
  }
  if {$victim ne ""} break
}
foreach p [list $regpin $macpin $anypin] { if {$victim eq ""} { set victim $p } }
if {$victim eq ""} { puts "OT_CLOCK_ODB CONTROL NONE: no connected cell or macro clock input"; puts "OT_CLOCK_ODB VERDICT ERROR"; exit 2 }
puts "OT_CLOCK_ODB PLANT disconnect [[$victim getInst] getName]/[[$victim getMTerm] getName]"
[$victim getNet] setDoNotTouch 0; [$victim getInst] setDoNotTouch 0   ;# in memory only, nothing is written back
$victim disconnect
set ::ot_cic_tag control
set red [expr {[catch {source $cic}] ? "RED" : "GREEN"}]
puts "OT_CLOCK_ODB CONTROL $red"
puts "OT_CLOCK_ODB VERDICT [expr {$red ne "RED" ? "ERROR" : $real}]"
exit
