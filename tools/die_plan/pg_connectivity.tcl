# pg_connectivity (PG-AUDIT 2026-12-03): physical PG connectivity of one routed block DB, run by signoff.py on every
# block (tools/die_plan/pg_connectivity.py).  Six S81 column blocks were "signed" with both COL3 hard macros unpowered:
# their supply pins were bound to VDD/VSS (the corner-session census passed) but no via reached them from the block grid.
# Generic PG-connectivity audit of one routed block DB (design-agnostic).
#  PG_ODB : input .odb      PG_OUT : output directory
#  PG_NETS: optional comma list; PSM runs only on these nets (to run VDD and VSS as two parallel processes;
#           each such partial run ends FAIL ..._not_run_here: combine the two logs, a block passes only if both nets pass)
# Emits lines "PGCHK ..." on stdout and files in PG_OUT:
#  census.tsv (supply nets, macro supply ITerms), <net>.err (PSM unconnected nodes)
# Verdict line: "PGCHK VERDICT PASS|FAIL reasons..."
read_db $::env(PG_ODB)
set out $::env(PG_OUT)
set b [ord::get_db_block]
set u [$b getDbUnitsPerMicron]
set reasons {}
set f [open $out/census.tsv w]
# ---- supply nets
set supplies {}
foreach n [$b getNets] {
  set st [$n getSigType]
  if {$st ne "POWER" && $st ne "GROUND"} continue
  set nsh 0
  foreach sw [$n getSWires] {incr nsh [llength [$sw getWires]]}
  set nbt [llength [$n getBTerms]]
  set nit [llength [$n getITerms]]
  puts $f "NET\t[$n getName]\t$st\tspecial=[$n isSpecial]\tsshapes=$nsh\tbterms=$nbt\titerms=$nit"
  puts "PGCHK NET [$n getName] $st sshapes=$nsh bterms=$nbt iterms=$nit"
  lappend supplies $n
  if {$nit > 0 && $nsh == 0} {lappend reasons "net_[$n getName]_has_no_special_wires"}
}
if {[llength $supplies] == 0} {lappend reasons no_supply_nets}
# ---- ITerm census: every supply MTerm of every instance must be on a supply net
array set mt_cache {}
set nmacro 0; set nmacro_nopg 0; set open_macro 0; set open_std 0; set ninst 0
array set open_by_master {}
foreach i [$b getInsts] {
  incr ninst
  set m [$i getMaster]
  set mn [$m getName]
  if {![info exists mt_cache($mn)]} {
    set l {}
    foreach mt [$m getMTerms] {
      set st [$mt getSigType]
      if {$st eq "POWER" || $st eq "GROUND"} {lappend l [$mt getName]}
    }
    set mt_cache($mn) [list [$m isBlock] $l [$m getType]]
  }
  lassign $mt_cache($mn) isblk pgs mtype
  if {$isblk} {
    incr nmacro
    if {[llength $pgs] == 0} {
      incr nmacro_nopg
      puts $f "MACRO_NO_SUPPLY_PIN\t[$i getName]\t$mn"
    }
  }
  foreach p $pgs {
    set it [$i findITerm $p]
    set net [$it getNet]
    set bad 0
    if {$net eq "NULL"} {set bad 1} else {
      set st [$net getSigType]
      if {$st ne "POWER" && $st ne "GROUND"} {set bad 1}
    }
    if {$isblk} {
      set nn [expr {$net eq "NULL" ? "NULL" : [$net getName]}]
      puts $f "MACRO_ITERM\t[$i getName]\t$mn\t$p\t$nn\t[expr {$bad ? "OPEN" : "ok"}]"
    }
    if {$bad} {
      if {$isblk} {incr open_macro} else {incr open_std}
      if {![info exists open_by_master($mn)]} {set open_by_master($mn) 0}
      incr open_by_master($mn)
    }
  }
}
puts "PGCHK INSTS total=$ninst macros=$nmacro macros_without_supply_pin=$nmacro_nopg open_macro_supply_iterms=$open_macro open_stdcell_supply_iterms=$open_std"
foreach {k v} [array get open_by_master] {puts $f "OPEN_ITERMS_BY_MASTER\t$k\t$v"; puts "PGCHK OPEN_ITERMS master=$k n=$v"}
if {$open_macro > 0} {lappend reasons "open_macro_supply_iterms=$open_macro"}
if {$open_std > 0} {lappend reasons "open_stdcell_supply_iterms=$open_std"}
if {$nmacro_nopg > 0} {lappend reasons "macros_without_supply_pin=$nmacro_nopg"}
close $f
# ---- PSM connectivity per supply net (every pin shape node reachable; no floating grid piece)
foreach n $supplies {
  set name [$n getName]
  if {[info exists ::env(PG_NETS)] && $::env(PG_NETS) ne "" && [lsearch -exact [split $::env(PG_NETS) ,] $name] < 0} {
    puts "PGCHK PSM net=$name SKIPPED (not in PG_NETS=$::env(PG_NETS))"; lappend reasons "psm_${name}_not_run_here"; continue
  }
  if {[llength [$n getITerms]] == 0 && [llength [$n getSWires]] == 0} continue
  set args [list -net $name -error_file $out/psm_$name.err]
  set term "bterm"
  if {[llength [$n getBTerms]] == 0} {lappend args -dont_require_terminals; set term "noterm"}
  set rc [catch {check_power_grid {*}$args} msg]
  set msg [string map {"\n" " | "} $msg]
  puts "PGCHK PSM net=$name mode=$term rc=$rc msg=$msg"
  if {$rc != 0} {lappend reasons "psm_${name}_unconnected"}
  if {$term eq "noterm"} {lappend reasons "net_${name}_has_no_block_terminal"}
}
if {[llength $reasons] == 0} {puts "PGCHK VERDICT PASS"} else {puts "PGCHK VERDICT FAIL [join $reasons ,]"}
