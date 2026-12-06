set f [open /eco/tt.libs]; set libs [read $f]; close $f
foreach lib $libs {read_liberty $lib}
read_db /eco/prefill.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
read_spef /work/final.spef
set b [ord::get_db_block]
set f [open /eco/plan.tsv]; set rows [split [string trim [read $f]] "\n"]; close $f
foreach row $rows {
 lassign [split $row "\t"] ep n
 set p [get_pins -quiet $ep]
 if {[llength $p]!=1} {error "Missing $ep"}
 set it [sta::sta_to_db_pin $p]; set net [$it getNet]
 if {[$net getSigType] ne "SIGNAL" || [llength [$net getBTerms]]} {error "unexpected port or net type $ep"}
 puts "ORIGINAL_NET $ep [$net getName] iterms=[llength [$net getITerms]]"
 set pe [lindex [find_timing_paths -to $p -path_delay max] 0]
 if {$pe eq ""} {error "Missing TT endpoint $ep"}
 set margin [get_property $pe slack]
 puts "LOCAL_TT_SETUP $ep slack_ps=$margin planned=$n"
 if {$margin-132.8*$n < -42} {error "Insufficient TT budget"}
}
set ::env(OT_PRD_HOLD_PLAN) /eco/plan.tsv
set ::env(RESULTS_DIR) /eco
source /eco/insert_cells.tcl
check_placement
write_db /eco/inserted.odb
puts COLREP_INSERT_COMPLETE
