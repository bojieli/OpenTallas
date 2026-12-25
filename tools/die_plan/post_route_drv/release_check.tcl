# S81-COL-STAGE2 12-22 (COORD): database check of the nets the second ECO route pass would release (OT_REL_ODB / OT_REL_LIST, one name per line).
# prints "RELCHK <net> OK" or "RELCHK <net> DROP <why>": a net stays released only if it is a SIGNAL net with no port and no sink on a
# clock / reset / set pin (CLK CLKN RESETN SETN RESET SET RN SN CK), directly or through one buffer / inverter / delay cell.
read_db $::env(OT_REL_ODB)
set blk [ord::get_db_block]
set fh [open $::env(OT_REL_LIST) r]; set names [split [string trim [read $fh]] \n]; close $fh
proc badpin {pn} { return [regexp -nocase {^(CLK|CLKN|RESETN|SETN|RESET|SET|RN|SN|CK)$} $pn] }
proc scan {net} {
  set bad {}
  foreach it [$net getITerms] {
    set mt [$it getMTerm]
    if {[$mt getIoType] ne "INPUT"} continue
    set pn [$mt getName]
    if {[$mt getSigType] eq "CLOCK" || [badpin $pn]} { lappend bad "[[$it getInst] getName]/$pn" }
  }
  return $bad
}
foreach nm $names {
  if {$nm eq ""} continue
  set net [$blk findNet $nm]
  if {$net eq "NULL"} { set net [$blk findNet [string map {[ \\[ ] \\]} $nm]] }
  if {$net eq "NULL"} { puts "RELCHK $nm DROP notfound"; continue }
  set why {}
  if {[$net getSigType] ne "SIGNAL"} { lappend why "sigtype=[$net getSigType]" }
  set b [scan $net]
  if {[llength $b]} { lappend why "direct:[lindex $b 0](+[expr {[llength $b]-1}])" }
  foreach it [$net getITerms] {
    set mt [$it getMTerm]
    if {[$mt getIoType] ne "INPUT"} continue
    set inst [$it getInst]; set mn [[$inst getMaster] getName]
    if {![regexp {BUF|INV|HB[0-9]|DLY} $mn]} continue
    foreach ot [$inst getITerms] {
      if {[[$ot getMTerm] getIoType] ne "OUTPUT"} continue
      set on [$ot getNet]; if {$on eq "NULL"} continue
      set b2 [scan $on]
      if {[llength $b2]} { lappend why "via1:[$inst getName]->[lindex $b2 0](+[expr {[llength $b2]-1}])" }
    }
  }
  if {[llength [$net getBTerms]]} { lappend why "port" }
  puts "RELCHK $nm [expr {[llength $why] ? "DROP" : "OK"}] [join $why ;]"
}
exit
