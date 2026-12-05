foreach l $::env(LIBS) {read_liberty $l}
read_db $::env(RES)/$::env(STAGE).odb
read_sdc $::env(RES)/$::env(SDC).sdc
if {$::env(CORNER) eq "tt"} {write_abstract_lef -bloat_occupied_layers /out/$::env(MOD).lef}
source /work/setRC_rcx.tcl
estimate_parasitics -placement
if {[regexp {^[456]} $::env(STAGE)]} {set_propagated_clock [all_clocks]}
write_timing_model -library_name "$::env(MOD)_$::env(CORNER)" "/out/$::env(MOD)_$::env(CORNER).lib"
