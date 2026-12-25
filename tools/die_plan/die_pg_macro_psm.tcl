# die_pg_macro_psm: DIAGNOSTIC (not a sign-off check; that is pg_connectivity.py).  PSM connectivity of the die grid and the
# block supply pins only: the standard-cell supply ITerms are disconnected IN MEMORY and nothing is written.  Separates
# "block pins / grid" findings from "die-level cells that sit on block rails".
#   PSM_ODB=die_pg.odb PSM_OUT=dir openroad -no_init -exit die_pg_macro_psm.tcl      rc=0 per net = all shapes connected
read_db $::env(PSM_ODB)
set b [ord::get_db_block]
set n 0
foreach i [$b getInsts] {
  if {[[$i getMaster] isBlock]} continue
  set dt [$i isDoNotTouch]; if {$dt} {$i setDoNotTouch 0}
  foreach it [$i getITerms] { set st [[$it getMTerm] getSigType]; if {$st eq "POWER" || $st eq "GROUND"} { $it disconnect; incr n } }
  if {$dt} {$i setDoNotTouch 1}
}
puts "MPSM std supply iterms disconnected in memory: $n"
foreach net {VDD VSS} {
  set rc [catch {check_power_grid -net $net -error_file $::env(PSM_OUT)/macro_psm_$net.err} msg]
  puts "MPSM net=$net rc=$rc msg=[string map {"\n" " | "} $msg]"
}
puts MPSM_DONE
